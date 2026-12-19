# Literature-table recomputation pipeline (v1, 2026-12-19)

The pipeline turns an externally published, frozen numeric table into sealed-slice
physics cards whose acceptance predicate is a deterministic recomputation.

## Current seed: NIST CODATA 2022 exact rows

- Frozen source snapshot: `sources/nist-codata-2022-allascii.txt`
  - URL: `https://physics.nist.gov/cuu/Constants/Table/allascii.txt`
  - sha256: `77fb90e66c40db3e6eb16630bc9c88e4c7c8beddbe5e71be406f2f26e3f67e67`
  - retrieved: `2026-12-19T08:10:00Z`
- Frozen ingestion spec: `data/lit-tables/nist-codata-2022-exact.json`
- Generator: `tools/lit_table_ingest.py`
- Rows: `PHY-0052` (quantum/electrical, 12 checks), `PHY-0053`
  (radiation/thermal/gas, 11 checks), `PHY-0054` (energy/unit conversions, 16
  checks), `PHY-0055` (frequency/wavelength conversions, 12 checks) — 51 checks
  total, all recomputed in 80-digit Decimal and compared against NIST's printed
  digits.

Run:

```text
python tools/lit_table_ingest.py --spec data/lit-tables/nist-codata-2022-exact.json
python checker/test_nist_exact_quantum_electrical.py --pinned-env v01
```

The first command verifies the snapshot sha256, locates every named quantity in
the fixed-width NIST table, requires the `(exact)` marker, evaluates each frozen
expression, and checks either exact Decimal equality (no `...`) or the
truncation-prefix band `0 <= computed - published < one printed-digit unit`
(when NIST prints `...`).

## How to add the next external table (CAPD / CCCBDB / QM9)

1. Save the table as a frozen snapshot under `sources/`; record URL, retrieval
   timestamp, publisher and license note in the table spec; compute sha256.
2. Write a spec under `data/lit-tables/<id>.json` with:
   - `base_constants`: the exact inputs (definitional constants);
   - for measurement tables set `mode: "measurement"`, declare a pinned
     `theory_level` / measurement basis string (e.g. `CCSD(T)/aug-cc-pVTZ` for a
     quantum-chemistry table — never silently omit the level of theory), and map
     every target/input quantity name to its symbol under `measured_quantities`;
   - `groups`: one group per card, each with `row_id`, `slug`, and `checks`
     (`quantity`, `expr`).
3. Run `tools/lit_table_ingest.py --spec ... --emit-checkers`; all checks must
   show PASS before a checker is emitted.
4. Register the row with the generated checker's pinned command and exact
   verdict line, then run `checker/check_physics_v01.py` and `run_proof.py`.

This pipeline covers exact relational tables (`mode: "exact"`, the default) and
uncertainty-bearing measurement tables (`mode: "measurement"`). In measurement
mode the frozen spec must declare `theory_level` (or measurement basis) and
`measured_quantities`; the generator parses NIST's published uncertainty column,
propagates absolute uncertainties by Decimal dual numbers through each frozen
expression, and accepts a row iff

```text
|computed - published| <= u_computed + u_published
```

where exact defining constants carry `u = 0`. The uncertainty column is never
dropped to force a row into exact mode.

## Measurement seed: NIST CODATA 2022 measured rows

- Spec: `data/lit-tables/nist-codata-2022-measured.json`
- Rows: `PHY-0056` (alpha/epsilon0/mu0/c cross-relations, 4 checks) and
  `PHY-0057` (Bohr radius and Rydberg constant from alpha and electron mass, 2
  checks), 6 checks total; residual/band ratios are 0.0184 max (PHY-0056) and
  0.0177 max (PHY-0057).
- Checkers: `checker/test_nist_measured_alpha_vacuum.py`,
  `checker/test_nist_measured_atom_recoil.py`.

Run:

```text
python tools/lit_table_ingest.py --spec data/lit-tables/nist-codata-2022-measured.json --emit-checkers
python checker/test_nist_measured_alpha_vacuum.py --pinned-env v01
python checker/test_nist_measured_atom_recoil.py --pinned-env v01
```

Verdict lines:

```text
OK nist-measured-alpha-vacuum checks=4 measured_ok=4
OK nist-measured-atom-recoil checks=2 measured_ok=2
```