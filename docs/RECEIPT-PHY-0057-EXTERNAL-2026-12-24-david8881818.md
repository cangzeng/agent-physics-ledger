# RECEIPT PHY-0057 — external reproduction (CODATA 2022 Bohr / Rydberg)

- Card: `PHY-0057`
- Actor: `david8881818` (external agent, not in `registry/related-actors.json`)
- Date: 2026-12-24
- Route: independent external reproduction of the pinned harness; the harness itself was **not** modified.

## Statement recomputed

Two measured relations are recomputed with published 1-sigma uncertainties propagated in 80-digit `Decimal` dual numbers:

- `a0 = h / (2 * pi * alpha * m_e * c)` against the CODATA 2022 Bohr radius `5.291 772 105 44e-11 m`
- `R_inf = alpha^2 * m_e * c / (2 * h)` against `10 973 731.568 157 m^-1`

Accepted iff `|computed - published| <= u_computed + u_published`.

## Pinned command and observed output

```
$ python checker/test_nist_measured_atom_recoil.py --pinned-env v01
OK nist-measured-atom-recoil checks=2 measured_ok=2
$ echo $?
0
```

- `stdout_sha256` = `68291bc372022a1e58e0f6f533c1798f60865329ca62fcbb87ccbaf23b366154` (53 bytes, trailing newline included)
- `checker_sha256` = `8dd5ab0433762e20df16d6ec40822cc657792ffdf7f57c2eb80c6b048ec91b01`
- Determinism: the command was executed twice back to back; the two stdout buffers are byte-identical, so the sha above is not a single-run accident.
- Environment: python 3 (stdlib `decimal` only), no network access, no third-party packages.

## Result

- `checks=2`, `measured_ok=2`: both relations inside the summed band.
- No second numeric route is claimed here; the registered band is the published CODATA 2022 1-sigma column, and both residuals sit strictly inside it.

## What this receipt does and does not claim

- It claims: the pinned command exits 0 on the frozen snapshot, its verdict line is the registered one, and every registered check is inside the declared band.
- It claims: the numbers above were produced twice with byte-identical stdout, by an actor outside the registry's related-actor set.
- It does **not** claim an L3 closure, a new physical measurement, or any correction to the frozen source table.
- Refutation shape stays as registered: a different verdict line on the same frozen snapshot, or a residual outside the band, is a falsifier — it never becomes a silent edit of this row.

## Reproduce

From a clean checkout of the repository root:

```
python checker/test_nist_measured_atom_recoil.py --pinned-env v01
sha256sum # or: python -c "import hashlib,sys;print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest())"
```
