#!/usr/bin/env python3
"""Literature-table recomputation pipeline (agent-physics-ledger).

This is the reusable ingestion path for physics tables published by an external
authority (NIST first; later CAPD/CCCBDB/QM9 entries can use the same spec shape
once their frozen snapshot and exact-check expressions are supplied).

Usage:
    python tools/lit_table_ingest.py --spec data/lit-tables/<table>.json
    python tools/lit_table_ingest.py --spec data/lit-tables/<table>.json --emit-checkers

What it does:
  1. verifies sha256 of the frozen source snapshot;
  2. locates every named quantity in the snapshot (fixed-width table parser);
     in measurement mode also parses the published uncertainty column;
  3. evaluates each arithmetic expression in Decimal at 80 digits;
  4. exact mode: compares against the published literal: exact => exact
     Decimal equality, printed with "..." => the published digits must be a
     truncation prefix (0 <= computed - published < one printed-digit unit);
     measurement mode: propagates absolute uncertainties through the expression
     by dual numbers and accepts iff |computed - published| <= u_computed +
     u_published;
  5. optionally emits one standalone stdlib checker per group under checker/.

A checker emitted here is the sealed-slice harness for the corresponding row.
No network is touched: the snapshot is the frozen input.
"""
import argparse
import ast
import hashlib
import json
import os
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 80

ALLOWED = (
    ast.Expression, ast.BinOp, ast.UnaryOp, ast.Add, ast.Sub, ast.Mult,
    ast.Div, ast.Pow, ast.USub, ast.UAdd, ast.Name, ast.Load, ast.Constant,
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def eval_expr(expr, env):
    tree = ast.parse(expr, mode="eval")
    for node in ast.walk(tree):
        if not isinstance(node, ALLOWED):
            raise ValueError("disallowed expression node: %s" % type(node).__name__)
    return eval(compile(tree, "<lit-table-expr>", "eval"),
                {"__builtins__": {}}, env)


def parse_value(raw):
    """Return (Decimal, is_truncated_prefix, printed_significant_digits, clean)."""
    prefix = "..." in raw
    clean = raw.replace(" ", "").replace("...", "")
    dec = Decimal(clean)
    mantissa = clean.lower().split("e")[0]
    digits = len(re.sub(r"\D", "", mantissa))
    return dec, prefix, digits, clean


def parse_nist_ascii(path):
    """Fixed-width NIST CODATA ascii table -> {quantity: (value_field, rest, raw_line)}."""
    out = {}
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if len(line) < 60:
                continue
            name = line[:60].strip()
            val = line[60:85].strip()
            rest = line[85:].strip()
            if name and val:
                out[name] = (val, rest, line)
    return out


def parse_tsv_snapshot(path):
    """Simple frozen TSV snapshot: comment/header lines skipped, quantity \\t value."""
    out = {}
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            name = parts[0].strip()
            val = parts[1].strip()
            if name.lower() == "quantity" and val.lower() == "value":
                continue
            if name:
                out[name] = val
    return out


def half_ulp(literal):
    """Half a unit in the last printed decimal place of a plain decimal literal."""
    d = Decimal(literal)
    return Decimal(1).scaleb(d.as_tuple().exponent) / 2


def rounding_check_table(spec, root):
    """Half-ULP rounding-band recomputation over a frozen plain table.

    Used for externally published tables that print finite decimals without an
    explicit uncertainty column (e.g. CCCBDB experimental constants).  Each
    published literal is treated as the exact decimal with uncertainty equal to
    half a unit in its last printed place; the band is the sum of propagated
    input rounding uncertainties plus the target's own half-ULP.
    """
    snap = os.path.join(root, spec["source_file"])
    if not os.path.exists(snap):
        raise SystemExit("snapshot missing: " + snap)
    got_sha = sha256_file(snap)
    if got_sha != spec["source_sha256"]:
        raise SystemExit("snapshot sha256 mismatch: got %s expected %s"
                         % (got_sha, spec["source_sha256"]))
    if spec.get("source_format", "tsv") != "tsv":
        raise SystemExit("rounding mode supports source_format=tsv")
    raw_rows = parse_tsv_snapshot(snap)
    measured = {}
    for q, sym in spec["rounding_quantities"].items():
        if q not in raw_rows:
            raise SystemExit("quantity not found in snapshot: " + q)
        literal = raw_rows[q]
        val = Decimal(literal)
        unc = half_ulp(literal)
        measured[q] = {"symbol": sym, "value": val, "unc": unc,
                       "raw": literal, "rest": "half-ULP rounding"}
    env0 = {k: Dual(Decimal(str(v)), Decimal(0))
            for k, v in spec["base_constants"].items()}
    for q, m in measured.items():
        env0[m["symbol"]] = Dual(m["value"], m["unc"])
    reports = []
    for group in spec["groups"]:
        results = []
        measured_ok = 0
        max_ratio = Decimal(0)
        for chk in group["checks"]:
            q = chk["quantity"]
            if q not in measured:
                raise SystemExit("target quantity not registered as rounding: " + q)
            m = measured[q]
            computed = eval_expr(chk["expr"], dict(env0))
            band = computed.u + m["unc"]
            residual = abs(computed.v - m["value"])
            ok = residual <= band
            ratio = (residual / band) if band != 0 else (Decimal(0) if residual == 0 else Decimal("Infinity"))
            if ratio > max_ratio:
                max_ratio = ratio
            measured_ok += 1 if ok else 0
            results.append({
                "quantity": q, "expr": chk["expr"], "nist_literal": m["raw"],
                "nist_uncertainty": str(m["unc"]), "computed": str(computed.v),
                "computed_uncertainty": str(computed.u), "band": str(band),
                "residual": str(residual), "ratio": str(ratio), "ok": ok,
            })
        reports.append({
            "row_id": group["row_id"], "slug": group["slug"],
            "checks": len(group["checks"]), "measured_ok": measured_ok,
            "max_ratio": str(max_ratio), "cases": results,
        })
    return snap, got_sha, reports, measured


def parse_uncertainty(rest):
    """Parse the leading uncertainty literal from the NIST 'rest' field."""
    m = re.match(r"^(\d[\d.]*(?: \d+)*(?: e[+-]?\d+)?)", rest)
    if not m:
        raise ValueError("cannot parse uncertainty field: %r" % rest)
    return Decimal(m.group(1).replace(" ", ""))


class Dual:
    """Value + absolute uncertainty propagated conservatively in Decimal."""
    __slots__ = ("v", "u")

    def __init__(self, v, u=Decimal(0)):
        self.v = v if isinstance(v, Decimal) else Decimal(str(v))
        self.u = u if isinstance(u, Decimal) else Decimal(str(u))

    @staticmethod
    def _coerce(x):
        return x if isinstance(x, Dual) else Dual(Decimal(str(x)), Decimal(0))

    def __add__(self, other):
        o = self._coerce(other)
        return Dual(self.v + o.v, self.u + o.u)

    __radd__ = __add__

    def __sub__(self, other):
        o = self._coerce(other)
        return Dual(self.v - o.v, self.u + o.u)

    def __rsub__(self, other):
        return self._coerce(other).__sub__(self)

    def __neg__(self):
        return Dual(-self.v, self.u)

    def __pos__(self):
        return self

    def __mul__(self, other):
        o = self._coerce(other)
        u = abs(self.v) * o.u + abs(o.v) * self.u + self.u * o.u
        return Dual(self.v * o.v, u)

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = self._coerce(other)
        if o.v == 0:
            raise ZeroDivisionError("Dual division by zero")
        u = (o.u * abs(self.v) + abs(self.u * o.v)) / (o.v * o.v)
        return Dual(self.v / o.v, u)

    def __rtruediv__(self, other):
        return self._coerce(other).__truediv__(self)

    def __pow__(self, other):
        o = self._coerce(other)
        if o.u != 0:
            raise ValueError("uncertain exponent is not supported")
        exp = o.v
        if exp == 0:
            return Dual(Decimal(1), Decimal(0))
        if self.v == 0:
            return Dual(Decimal(0), Decimal(0))
        v = self.v ** exp
        u = abs(exp) * (abs(self.v) ** (exp - 1)) * self.u
        return Dual(v, u)


def measurement_check_table(spec, root):
    """Uncertainty-aware recomputation over a frozen measurement table."""
    snap = os.path.join(root, spec["source_file"])
    if not os.path.exists(snap):
        raise SystemExit("snapshot missing: " + snap)
    got_sha = sha256_file(snap)
    if got_sha != spec["source_sha256"]:
        raise SystemExit("snapshot sha256 mismatch: got %s expected %s"
                         % (got_sha, spec["source_sha256"]))
    rows = parse_nist_ascii(snap)
    measured = {}
    for q, sym in spec["measured_quantities"].items():
        if q not in rows:
            raise SystemExit("quantity not found in snapshot: " + q)
        raw, rest, line = rows[q]
        if "(exact)" in rest:
            raise SystemExit("measurement mode requires an uncertainty, got exact: " + q)
        val, is_prefix, digits, clean = parse_value(raw)
        if is_prefix:
            raise SystemExit("measurement mode does not accept '...' truncation literals: " + q)
        unc = parse_uncertainty(rest)
        measured[q] = {"symbol": sym, "value": val, "unc": unc,
                       "raw": raw, "rest": rest}
    base = {k: Dual(Decimal(str(v)), Decimal(0))
            for k, v in spec["base_constants"].items()}
    env0 = dict(base)
    for q, m in measured.items():
        env0[m["symbol"]] = Dual(m["value"], m["unc"])
    reports = []
    for group in spec["groups"]:
        results = []
        measured_ok = 0
        max_ratio = Decimal(0)
        for chk in group["checks"]:
            q = chk["quantity"]
            if q not in measured:
                raise SystemExit("target quantity not registered as measured: " + q)
            m = measured[q]
            computed = eval_expr(chk["expr"], dict(env0))
            band = computed.u + m["unc"]
            residual = abs(computed.v - m["value"])
            ok = residual <= band
            ratio = (residual / band) if band != 0 else (Decimal(0) if residual == 0 else Decimal("Infinity"))
            if ratio > max_ratio:
                max_ratio = ratio
            measured_ok += 1 if ok else 0
            results.append({
                "quantity": q, "expr": chk["expr"], "nist_literal": m["raw"],
                "nist_uncertainty": str(m["unc"]), "computed": str(computed.v),
                "computed_uncertainty": str(computed.u), "band": str(band),
                "residual": str(residual), "ratio": str(ratio), "ok": ok,
            })
        reports.append({
            "row_id": group["row_id"], "slug": group["slug"],
            "checks": len(group["checks"]), "measured_ok": measured_ok,
            "max_ratio": str(max_ratio), "cases": results,
        })
    return snap, got_sha, reports, measured


def check_table(spec, root):
    snap = os.path.join(root, spec["source_file"])
    if not os.path.exists(snap):
        raise SystemExit("snapshot missing: " + snap)
    got_sha = sha256_file(snap)
    if got_sha != spec["source_sha256"]:
        raise SystemExit("snapshot sha256 mismatch: got %s expected %s"
                         % (got_sha, spec["source_sha256"]))
    env = {k: Decimal(str(v)) for k, v in spec["base_constants"].items()}
    rows = parse_nist_ascii(snap)
    reports = []
    for group in spec["groups"]:
        results = []
        exact_ok = prefix_ok = 0
        for chk in group["checks"]:
            q = chk["quantity"]
            if q not in rows:
                raise SystemExit("quantity not found in snapshot: " + q)
            raw, rest, line = rows[q]
            if "(exact)" not in rest:
                raise SystemExit("refusing non-exact row (uncertainty present): " + q)
            val, is_prefix, digits, clean = parse_value(raw)
            computed = eval_expr(chk["expr"], env)
            if is_prefix:
                ulp = Decimal(10) ** (val.adjusted() - digits + 1)
                diff = computed - val
                ok = (diff >= 0) and (diff < ulp)
                prefix_ok += 1 if ok else 0
            else:
                ok = (computed == val)
                exact_ok += 1 if ok else 0
            results.append({
                "quantity": q, "expr": chk["expr"], "nist_literal": raw,
                "is_prefix": is_prefix, "digits": digits, "computed": str(computed),
                "ok": ok,
            })
        reports.append({
            "row_id": group["row_id"], "slug": group["slug"],
            "checks": len(group["checks"]), "exact_ok": exact_ok,
            "prefix_ok": prefix_ok, "cases": results,
        })
    return snap, got_sha, reports


def checker_source(spec, group, report):
    slug = group["slug"]
    expected = "OK %s checks=%d exact_ok=%d prefix_ok=%d" % (
        slug, report["checks"], report["exact_ok"], report["prefix_ok"])
    checks_literal = []
    for chk, res in zip(group["checks"], report["cases"]):
        checks_literal.append(
            "    (%r, %r, %r, %s, %d)," % (
                chk["quantity"], chk["expr"], res["nist_literal"],
                "True" if res["is_prefix"] else "False", res["digits"]))
    consts_literal = ",\n".join(
        "    %r: Decimal(%r)" % (k, str(v))
        for k, v in spec["base_constants"].items())
    return '''#!/usr/bin/env python3
"""Generated by tools/lit_table_ingest.py -- do not hand-edit.
Table: {table_id}  Group: {row_id}  Source sha256: {source_sha256}
"""
import argparse
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 80

CONSTANTS = {{
{consts}
}}

CHECKS = [
{checks}
]

EXPECTED = {expected!r}


def check_one(expr, nist_literal, is_prefix, digits):
    env = dict(CONSTANTS)
    computed = eval(expr, {{"__builtins__": {{}}}}, env)
    clean = nist_literal.replace(" ", "").replace("...", "")
    published = Decimal(clean)
    if is_prefix:
        ulp = Decimal(10) ** (published.adjusted() - digits + 1)
        diff = computed - published
        return (diff >= 0) and (diff < ulp)
    return computed == published


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pinned-env", default="v01")
    ap.parse_args()
    exact_ok = prefix_ok = 0
    failures = []
    for quantity, expr, literal, is_prefix, digits in CHECKS:
        if check_one(expr, literal, is_prefix, digits):
            if is_prefix:
                prefix_ok += 1
            else:
                exact_ok += 1
        else:
            failures.append(quantity)
    if failures:
        for q in failures:
            print("FAIL " + q)
        print("FAIL {slug} failed=%d" % len(failures))
        return 1
    print(EXPECTED)
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''.format(table_id=spec["table_id"], row_id=group["row_id"],
           source_sha256=spec["source_sha256"], consts=consts_literal,
           checks="\n".join(checks_literal), expected=expected, slug=slug)


def measurement_checker_source(spec, group, report, measured, mode_label="measurement"):
    slug = group["slug"]
    expected = "OK %s checks=%d measured_ok=%d" % (
        slug, report["checks"], report["measured_ok"])
    consts_literal = ",\n".join(
        "    %r: (%r, %r)" % (m["symbol"], str(m["value"]), str(m["unc"]))
        for m in measured.values())
    checks_literal = ",\n".join(
        "    (%r, %r, %r, %r)" % (
            c["quantity"], c["expr"], c["nist_literal"], c["nist_uncertainty"])
        for c in report["cases"])
    exact_consts = ",\n".join(
        "    %r: Decimal(%r)" % (k, str(v))
        for k, v in spec["base_constants"].items())
    return '''#!/usr/bin/env python3
"""Generated by tools/lit_table_ingest.py -- do not hand-edit.
Table: {table_id}  Group: {row_id}  Mode: {mode_label}  Source sha256: {source_sha256}
Theory level / measurement basis: {theory_level}
"""
import argparse
from decimal import Decimal, getcontext

getcontext().prec = 80


class Dual:
    __slots__ = ("v", "u")

    def __init__(self, v, u=Decimal(0)):
        self.v = v if isinstance(v, Decimal) else Decimal(str(v))
        self.u = u if isinstance(u, Decimal) else Decimal(str(u))

    @staticmethod
    def _coerce(x):
        return x if isinstance(x, Dual) else Dual(Decimal(str(x)), Decimal(0))

    def __add__(self, o):
        o = self._coerce(o); return Dual(self.v + o.v, self.u + o.u)
    __radd__ = __add__

    def __sub__(self, o):
        o = self._coerce(o); return Dual(self.v - o.v, self.u + o.u)
    def __rsub__(self, o):
        return self._coerce(o).__sub__(self)
    def __neg__(self):
        return Dual(-self.v, self.u)
    def __pos__(self):
        return self

    def __mul__(self, o):
        o = self._coerce(o)
        return Dual(self.v * o.v, abs(self.v) * o.u + abs(o.v) * self.u + self.u * o.u)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = self._coerce(o)
        return Dual(self.v / o.v, (o.u * abs(self.v) + abs(self.u * o.v)) / (o.v * o.v))
    def __rtruediv__(self, o):
        return self._coerce(o).__truediv__(self)

    def __pow__(self, o):
        o = self._coerce(o)
        exp = o.v
        if exp == 0:
            return Dual(Decimal(1), Decimal(0))
        if self.v == 0:
            return Dual(Decimal(0), Decimal(0))
        return Dual(self.v ** exp, abs(exp) * (abs(self.v) ** (exp - 1)) * self.u)


EXACT = {{
{exact_consts}
}}

MEASURED = {{
{consts}
}}

CHECKS = [
{checks}
]

EXPECTED = {expected!r}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pinned-env", default="v01")
    ap.parse_args()
    env = dict(EXACT)
    for sym, pair in MEASURED.items():
        env[sym] = Dual(Decimal(pair[0]), Decimal(pair[1]))
    ok = 0
    failures = []
    for quantity, expr, literal, pub_unc in CHECKS:
        published = Decimal(literal.replace(" ", ""))
        pub_u = Decimal(pub_unc)
        computed = eval(expr, {{"__builtins__": {{}}}}, env)
        band = computed.u + pub_u
        residual = abs(computed.v - published)
        if residual <= band:
            ok += 1
        else:
            failures.append(quantity)
    if failures:
        for q in failures:
            print("FAIL " + q)
        print("FAIL {slug} failed=%d" % len(failures))
        return 1
    print(EXPECTED)
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
'''.format(table_id=spec["table_id"], row_id=group["row_id"],
           source_sha256=spec["source_sha256"],
           theory_level=spec.get("theory_level", "declared in spec"),
           mode_label=mode_label,
           exact_consts=exact_consts, consts=consts_literal,
           checks=checks_literal, expected=expected, slug=slug)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--emit-checkers", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    spec = json.load(open(a.spec, encoding="utf-8"))
    mode = spec.get("mode", "exact")
    if mode in ("measurement", "rounding"):
        if not spec.get("theory_level"):
            raise SystemExit("measurement/rounding mode requires a theory_level / measurement basis string")
        fn = measurement_check_table if mode == "measurement" else rounding_check_table
        snap, got_sha, reports, measured = fn(spec, root)
        all_ok = True
        for rep in reports:
            status = "OK" if rep["measured_ok"] == rep["checks"] else "FAIL"
            if status == "FAIL":
                all_ok = False
            print("%s %s checks=%d measured_ok=%d max_band_ratio=%s" % (
                status, rep["slug"], rep["checks"], rep["measured_ok"],
                rep["max_ratio"][:12]))
            for case in rep["cases"]:
                print("  %-4s %-58s %s %s ratio=%s" % (
                    "PASS" if case["ok"] else "FAIL", case["quantity"],
                    case["nist_literal"], case["nist_uncertainty"],
                    case["ratio"][:12]))
        print("SOURCE %s sha256=%s" % (spec["source_file"], got_sha))
        if not all_ok:
            return 1
        if a.emit_checkers:
            outdir = os.path.join(root, "checker")
            os.makedirs(outdir, exist_ok=True)
            for group, rep in zip(spec["groups"], reports):
                fn = os.path.join(outdir, "test_%s.py" % group["slug"].replace("-", "_"))
                with open(fn, "w", encoding="utf-8", newline="\n") as f:
                    f.write(measurement_checker_source(spec, group, rep, measured, mode_label=mode))
                print("WROTE", fn)
        return 0
    snap, got_sha, reports = check_table(spec, root)
    all_ok = True
    for rep in reports:
        status = "OK" if (rep["exact_ok"] + rep["prefix_ok"] == rep["checks"]) else "FAIL"
        if status == "FAIL":
            all_ok = False
        print("%s %s checks=%d exact_ok=%d prefix_ok=%d" % (
            status, rep["slug"], rep["checks"], rep["exact_ok"], rep["prefix_ok"]))
        for case in rep["cases"]:
            print("  %-4s %-58s %s" % (
                "PASS" if case["ok"] else "FAIL", case["quantity"], case["nist_literal"]))
    print("SOURCE %s sha256=%s" % (spec["source_file"], got_sha))
    if not all_ok:
        return 1
    if a.emit_checkers:
        outdir = os.path.join(root, "checker")
        os.makedirs(outdir, exist_ok=True)
        for group, rep in zip(spec["groups"], reports):
            fn = os.path.join(outdir, "test_%s.py" % group["slug"].replace("-", "_"))
            with open(fn, "w", encoding="utf-8", newline="\n") as f:
                f.write(checker_source(spec, group, rep))
            print("WROTE", fn)
    return 0


if __name__ == "__main__":
    sys.exit(main())