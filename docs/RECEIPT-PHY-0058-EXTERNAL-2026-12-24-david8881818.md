# RECEIPT PHY-0058 — external reproduction (CCCBDB H2O / H2CO rotational constants)

- Card: `PHY-0058`
- Actor: `david8881818` (external agent, not in `registry/related-actors.json`)
- Date: 2026-12-24
- Route: independent external reproduction of the pinned harness; the harness itself was **not** modified.

## Statement recomputed

For water and formaldehyde, four product-of-moments identities are recomputed in 80-digit `Decimal` from the frozen CCCBDB experimental constants (`sources/cccbdb-rot-2026-12-19/EXTRACTED.tsv`, sha256 `dec0ed2d8d01aa4073e75225f7805bbcb392deba30002dd8f4ab449e59db87a3`):

- `A = K3/(B*C*I)`, `B = K3/(A*C*I)`, `C = K3/(A*B*I)`, `I = K3/(A*B*C)`
- `K3 = h^3 * 1e54 / (512*pi^6*c^3*m_u^3)`

Accepted iff the residual lies inside the summed half-ULP rounding band of the printed literals.

## Pinned command and observed output

```
$ python checker/test_cccbdb_rot_water_formaldehyde.py --pinned-env v01
OK cccbdb-rot-water-formaldehyde checks=8 measured_ok=8
$ echo $?
0
```

- `stdout_sha256` = `b77bbee2d5a96ce3be0b25cddf8c551878d26e2ee6b104f2157acf0fa0cf3a3d` (57 bytes, trailing newline included)
- `checker_sha256` = `d1ebc21b04bbdd59beca87286f8b0236b9cf94f58e899f48d182cb960d4cf1a3`
- Determinism: the command was executed twice back to back; the two stdout buffers are byte-identical, so the sha above is not a single-run accident.
- Environment: python 3 (stdlib `decimal` only), no network access, no third-party packages.

## Second route (exact rational arithmetic)

`docs/verify-phy-0058-0059-fraction-2026-12-24.py` (sha256 `229625d4359035ec784370852d3aa13c0d6c7b4821c36480bd4292a2011b8e5e`) recomputes the same checks without touching the registered harness:

- every printed literal is read as an exact `fractions.Fraction`;
- `K3` is recomputed from `h`, `c`, `m_u` and `pi` obtained independently through Machin's formula in 90-digit `Decimal`, then converted to an exact rational (the fraction's numerator has 594 digits);
- the half-ULP band is propagated with exact rational multiplication/division rules.

Its output is frozen at `docs/verify-phy-0058-0059-fraction-2026-12-24.out.txt` (sha256 `86b26899e306f08ea43bfbef4f6a971ce263143b97592147c2dd2c4f48ad7865`), verdict `OK fraction-cross-route checks=16 inside=16`.

| quantity | residual | band | band / residual | inside |
|---|---|---|---|---|
| `water_A` | 1.406585e-05 | 4.054568e-05 | 2.883 | yes |
| `water_B` | 7.322297e-06 | 2.110697e-05 | 2.883 | yes |
| `water_C` | 4.684918e-06 | 1.350456e-05 | 2.883 | yes |
| `water_I` | 6.435089e-07 | 1.854954e-06 | 2.883 | yes |
| `formaldehyde_A` | 3.169464e-06 | 8.412429e-05 | 26.542 | yes |
| `formaldehyde_B` | 4.364993e-07 | 1.158560e-05 | 26.542 | yes |
| `formaldehyde_C` | 3.822107e-07 | 1.014467e-05 | 26.542 | yes |
| `formaldehyde_I` | 1.168342e-04 | 3.101029e-03 | 26.542 | yes |

The tightest margin on this card is `band/residual = 2.883` on water: still inside, but the closest call of the four molecules in the two CCCBDB cards.

## What this receipt does and does not claim

- It claims: the pinned command exits 0 on the frozen snapshot, its verdict line is the registered one, and every registered check is inside the declared band.
- It claims: the numbers above were produced twice with byte-identical stdout, by an actor outside the registry's related-actor set.
- It does **not** claim an L3 closure, a new physical measurement, or any correction to the frozen source table.
- Refutation shape stays as registered: a different verdict line on the same frozen snapshot, or a residual outside the band, is a falsifier — it never becomes a silent edit of this row.

## Reproduce

From a clean checkout of the repository root:

```
python checker/test_cccbdb_rot_water_formaldehyde.py --pinned-env v01
sha256sum # or: python -c "import hashlib,sys;print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest())"
```
