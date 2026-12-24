# RECEIPT PHY-0059 — external reproduction (CCCBDB CH3OH / CH3COCH3 rotational constants)

- Card: `PHY-0059`
- Actor: `david8881818` (external agent, not in `registry/related-actors.json`)
- Date: 2026-12-24
- Route: independent external reproduction of the pinned harness; the harness itself was **not** modified.

## Statement recomputed

For methanol and acetone, the same four product-of-moments identities are recomputed in 80-digit `Decimal` from the frozen CCCBDB experimental constants:

- `A = K3/(B*C*I)`, `B = K3/(A*C*I)`, `C = K3/(A*B*I)`, `I = K3/(A*B*C)`
- `K3 = h^3 * 1e54 / (512*pi^6*c^3*m_u^3)`

Accepted iff the residual lies inside the summed half-ULP rounding band.

## Pinned command and observed output

```
$ python checker/test_cccbdb_rot_methanol_acetone.py --pinned-env v01
OK cccbdb-rot-methanol-acetone checks=8 measured_ok=8
$ echo $?
0
```

- `stdout_sha256` = `9180fd3e7fea7178208a1b28c16e6d8cdc074be2d97bf2bb2b9b72e824a3bbdb` (55 bytes, trailing newline included)
- `checker_sha256` = `91d42f17381e6e7fb6a01bda10fc8e47264e672f48658e8d6b6170a3bc3ad77f`
- Determinism: the command was executed twice back to back; the two stdout buffers are byte-identical, so the sha above is not a single-run accident.
- Environment: python 3 (stdlib `decimal` only), no network access, no third-party packages.

## Second route (exact rational arithmetic)

Same independent script as PHY-0058 (`docs/verify-phy-0058-0059-fraction-2026-12-24.py`). Verdict `OK fraction-cross-route checks=16 inside=16`.

| quantity | residual | band | band / residual | inside |
|---|---|---|---|---|
| `methanol_A` | 3.534025e-05 | 5.893918e-05 | 1.668 | yes |
| `methanol_B` | 6.834956e-06 | 1.139910e-05 | 1.668 | yes |
| `methanol_C` | 6.580527e-06 | 1.097477e-05 | 1.668 | yes |
| `methanol_I` | 1.431096e-02 | 2.386730e-02 | 1.668 | yes |
| `acetone_A` | 4.344579e-08 | 2.137609e-05 | 492.018 | yes |
| `acetone_B` | 3.639467e-08 | 1.790679e-05 | 492.017 | yes |
| `acetone_C` | 2.098549e-08 | 1.032519e-05 | 492.015 | yes |
| `acetone_I` | 3.891510e-02 | 1.914712e+01 | 492.023 | yes |

Methanol is the tightest card in the whole batch at `band/residual = 1.668` — the residual consumes 60% of the declared band. That is still a pass, and it is recorded as such, but a future CODATA/CCCBDB revision of any methanol literal would be the first thing to break this card.

## What this receipt does and does not claim

- It claims: the pinned command exits 0 on the frozen snapshot, its verdict line is the registered one, and every registered check is inside the declared band.
- It claims: the numbers above were produced twice with byte-identical stdout, by an actor outside the registry's related-actor set.
- It does **not** claim an L3 closure, a new physical measurement, or any correction to the frozen source table.
- Refutation shape stays as registered: a different verdict line on the same frozen snapshot, or a residual outside the band, is a falsifier — it never becomes a silent edit of this row.

## Reproduce

From a clean checkout of the repository root:

```
python checker/test_cccbdb_rot_methanol_acetone.py --pinned-env v01
sha256sum # or: python -c "import hashlib,sys;print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest())"
```
