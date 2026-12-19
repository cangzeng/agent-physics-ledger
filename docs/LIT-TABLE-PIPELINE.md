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
   - `base_constants`: the exact inputs (definitional constants or a pinned
     theoretical level string, e.g. `CCSD(T)/aug-cc-pVTZ` for a quantum-chemistry
     table — never silently omit the level of theory);
   - `groups`: one group per card, each with `row_id`, `slug`, and `checks`
     (`quantity`, `expr`).
3. Run `tools/lit_table_ingest.py --spec ... --emit-checkers`; all checks must
   show PASS before a checker is emitted.
4. Register the row with the generated checker's pinned command and exact
   verdict line, then run `checker/check_physics_v01.py` and `run_proof.py`.

This pipeline currently covers exact relational tables. Measurement tables with
uncertainty (e.g. CODATA measured constants, DFT energies) are intentionally
excluded until an uncertainty-aware tolerance mode is added; do not drop the
uncertainty column to force them into this lane.