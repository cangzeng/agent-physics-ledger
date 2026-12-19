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
  3. evaluates each exact arithmetic expression in Decimal at 80 digits;
  4. compares against the published literal: exact => exact Decimal equality,
     printed with "..." => the published digits must be a truncation prefix
     (0 <= computed - published < one printed-digit unit);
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--emit-checkers", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    spec = json.load(open(a.spec, encoding="utf-8"))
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