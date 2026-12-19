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
   - for tables with printed decimals but no uncertainty column, set
     `mode: "rounding"`, `source_format: "tsv"`, and map all quantities under
     `rounding_quantities`; half-ULP rounding becomes the declared band;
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

## Rounding mode and CCCBDB seed (experimental rotational constants)

For external tables that print finite decimals without an uncertainty column
(e.g. CCCBDB experimental pages), `mode: "rounding"` treats each printed literal
as a half-ULP rounded observation: `u = 0.5 * 10^(last printed decimal place)`.
Uncertainties propagate by the same Decimal dual-number arithmetic; the verdict
is `|computed - published| <= u_computed + u_published`. This is not silently
treating rounded values as exact; the spec must declare `theory_level` /
measurement basis and `source_format: "tsv"`.

- Frozen snapshot: `sources/cccbdb-rot-2026-12-19/EXTRACTED.tsv`
  - sha256: `dec0ed2d8d01aa4073e75225f7805bbcb392deba30002dd8f4ab449e59db87a3`
  - raw HTML pages for six molecules are kept under `sources/cccbdb-rot-2026-12-19/raw/`
    and their sha256 + URLs + per-page references are in
    `sources/cccbdb-rot-2026-12-19/MANIFEST.json`;
  - retrieval timestamp: `2026-12-19T08:42:00Z`
- Spec: `data/lit-tables/cccbdb-rotational-2026-12-19.json`
- Base constant: `K3 = h^3 * 1e54 / (512*pi^6*c^3*m_u^3) = 4790.595345...`
  in `(cm^-1)^3 (amu^3 Angstrom^6)`; h and c are SI exact, m_u is CODATA 2022
  (relative uncertainty 3.1e-10, negligible versus the printed rounding band).
- Rows: `PHY-0058` (H2O, H2CO), `PHY-0059` (CH3OH, acetone), `PHY-0060`
  (benzene, methane), 8 checks each, 24 checks total; max residual/band ratio is
  0.5997 (methanol), all other groups below 0.35.
- Checkers: `checker/test_cccbdb_rot_water_formaldehyde.py`,
  `checker/test_cccbdb_rot_methanol_acetone.py`,
  `checker/test_cccbdb_rot_benzene_methane.py`.

Run:

```text
python tools/lit_table_ingest.py --spec data/lit-tables/cccbdb-rotational-2026-12-19.json --emit-checkers
python checker/test_cccbdb_rot_water_formaldehyde.py --pinned-env v01
python checker/test_cccbdb_rot_methanol_acetone.py --pinned-env v01
python checker/test_cccbdb_rot_benzene_methane.py --pinned-env v01
```

Verdict lines:

```text
OK cccbdb-rot-water-formaldehyde checks=8 measured_ok=8
OK cccbdb-rot-methanol-acetone checks=8 measured_ok=8
OK cccbdb-rot-benzene-methane checks=8 measured_ok=8
```
## Seed 5: QM9 frozen prefix slice (2026-12-19)

- Source: DeepChem MoleculeNet QM9 CSV
  `https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/qm9.csv`
  (HTTP 206, requested `Range: bytes=0-20000`, response
  `Content-Range: bytes 0-20000/29856825`, ETag
  `"84d1e24e955bf96ed6b2986687119ad9-4"`, Last-Modified
  `Fri, 10 Jul 2020 07:00:04 GMT`, retrieved `2026-12-19T08:47:59Z`).
- Theory level: QM9 computed property table at B3LYP/6-31G(2df,p)
  (Ramakrishnan et al., Scientific Data 2014); values are computed and printed
  to finite decimals without an uncertainty column.
- Freeze: raw 20,001-byte range sha256
  `a4fa1e2a55c34583b1d2e7b2a656c6ea541d85e5a0c92ed11234b48ea3b9f449`;
  trimmed to the last complete CSV row (96 data rows, `gdb_1`..`gdb_96`) as
  `sources/qm9-prefix-2026-12-19/QM9-SLICE.csv` sha256
  `6bfaf4f7db21f6e90c17375c3d5a098d5c641162ecdcf24a4bdde902624b619f`;
  derived `QM9-EXTRACTED.tsv` sha256
  `67f302e5cb8f55ccc4a68c33858dc7c2d9dd17b77785dd70eca4f03868337b23`;
  hashes and headers in `sources/qm9-prefix-2026-12-19/MANIFEST.json`.
- Extraction tool: `tools/qm9_prefix_extract.py`.
- Identities (half-ULP rounding mode): `H298 - U298 = RT` with
  `RT = k_B*298.15/E_h = 0.0009441848676445276...` Hartree from SI exact k_B,
  T=298.15 K, and CODATA 2022 E_h (relative uncertainty 1.1e-12, negligible
  against the printed 1e-6 Hartree band); and `gap = LUMO - HOMO`.
- Spec: `data/lit-tables/qm9-prefix-2026-12-19.json`.
- Rows: `PHY-0061` (`gdb_1..gdb_48`) and `PHY-0062` (`gdb_49..gdb_96`),
  96 checks each, 192 checks total; max residual/band ratio is 0.8151323554
  (the RT identity); gap checks max ratio 0.6666666666.
- Checkers: `checker/test_qm9_thermo_gap_gdb_1_to_48.py`,
  `checker/test_qm9_thermo_gap_gdb_49_to_96.py`.

Run:

```text
python tools/lit_table_ingest.py --spec data/lit-tables/qm9-prefix-2026-12-19.json --emit-checkers
python checker/test_qm9_thermo_gap_gdb_1_to_48.py --pinned-env v01
python checker/test_qm9_thermo_gap_gdb_49_to_96.py --pinned-env v01
```

Verdict lines:

```text
OK qm9-thermo-gap-gdb-1-to-48 checks=96 measured_ok=96
OK qm9-thermo-gap-gdb-49-to-96 checks=96 measured_ok=96
```

Poison test (first check expression changed to `gdb_1_u298 + RT * 2`, temporary
spec outside the repo) exits 1, confirming the checker rejects a wrong RT factor.

## Seed 6: CCCBDB rotational constants batch b (2026-12-19)

- Source: ten CCCBDB experimental pages
  `https://cccbdb.nist.gov/exp2x.asp?casno=<casno>&charge=0` for
  ethanol (64175), ammonia (7664417), ethane (74840), ethylene (74851),
  propane (74986), propene (115071), dimethyl ether (115106),
  acetaldehyde (75070), methylamine (74895), formic acid (64186);
  retrieved `2026-12-19T08:52:47Z`; per-page references in
  `sources/cccbdb-rot-2026-12-19-b/MANIFEST.json`.
- Freeze: raw HTML pages under `sources/cccbdb-rot-2026-12-19-b/raw/`,
  derived `EXTRACTED.tsv` sha256
  `1df9c43f8133e70f2ddbaec28e7e8def5b47777de5cab1e0a0e630554c73bdc9`,
  `MANIFEST.json` sha256
  `359c0da9e0d8c103089661f08351994a4144ce80364a4eb4d98f06a3db59dcc4`.
- Extraction tool: `tools/cccbdb_rot_extract.py --cases-json <cases.json>`
  (default cases remain the original six-molecule snapshot).
- Spec: `data/lit-tables/cccbdb-rotational-2026-12-19-b.json`.
- Rows: `PHY-0063` (ethanol, ammonia), `PHY-0064` (ethane, ethylene),
  `PHY-0065` (propane, propene), `PHY-0066` (dimethyl ether, acetaldehyde),
  `PHY-0067` (methylamine, formic acid), 8 checks each, 40 checks total;
  max residual/band ratios: 0.4740693381, 0.2222399566, 0.3275297971,
  0.0104784318, 0.1452042156 respectively.
- Checkers: `checker/test_cccbdb_rot_ethanol_ammonia.py`,
  `checker/test_cccbdb_rot_ethane_ethylene.py`,
  `checker/test_cccbdb_rot_propane_propene.py`,
  `checker/test_cccbdb_rot_dimethyl_ether_acetaldehyde.py`,
  `checker/test_cccbdb_rot_methylamine_formic_acid.py`.

Run:

```text
python tools/lit_table_ingest.py --spec data/lit-tables/cccbdb-rotational-2026-12-19-b.json --emit-checkers
python checker/test_cccbdb_rot_ethanol_ammonia.py --pinned-env v01
python checker/test_cccbdb_rot_ethane_ethylene.py --pinned-env v01
python checker/test_cccbdb_rot_propane_propene.py --pinned-env v01
python checker/test_cccbdb_rot_dimethyl_ether_acetaldehyde.py --pinned-env v01
python checker/test_cccbdb_rot_methylamine_formic_acid.py --pinned-env v01
```

Verdict lines:

```text
OK cccbdb-rot-ethanol-ammonia checks=8 measured_ok=8
OK cccbdb-rot-ethane-ethylene checks=8 measured_ok=8
OK cccbdb-rot-propane-propene checks=8 measured_ok=8
OK cccbdb-rot-dimethyl-ether-acetaldehyde checks=8 measured_ok=8
OK cccbdb-rot-methylamine-formic-acid checks=8 measured_ok=8
```

## Seed 7: QM9 continuation slice gdb_97..gdb_192 (2026-12-19)

- Source: same DeepChem QM9 CSV
  `https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/qm9.csv`,
  HTTP 206, requested `Range: bytes=0-50000`, response
  `Content-Range: bytes 0-50000/29856825`, ETag
  `"84d1e24e955bf96ed6b2986687119ad9-4"`, retrieved `2026-12-19T09:08:29Z`.
- Freeze: raw 50,001-byte range sha256
  `a3c81d46730836572ae29ac7de75b00b1ce1499fe0c634a5b3afe44eabc1dfe8`;
  trimmed complete-row CSV (238 rows, `gdb_1`..`gdb_238`) sha256
  `d018b1252bb213f633088b9d1b8c34cd5818842353b1a3efdfe72e305c331400`;
  extracted continuation slice `gdb_97`..`gdb_192` as
  `sources/qm9-prefix-gdb97-2026-12-19/QM9-EXTRACTED.tsv` sha256
  `485d9e17acd86b09cfd1fc9e823bbd66b8b9100f9037957e014859021c860ff9`;
  hashes and id range in `sources/qm9-prefix-gdb97-2026-12-19/MANIFEST.json`.
- Extraction tool: `tools/qm9_prefix_extract.py --start-id gdb_97 --end-id gdb_192`.
- Spec: `data/lit-tables/qm9-prefix-gdb97-2026-12-19.json`.
- Rows: `PHY-0068` (`gdb_97..gdb_144`) and `PHY-0069`
  (`gdb_145..gdb_192`), 96 checks each, 192 checks total; max
  residual/band ratio 0.8151323554 for both groups.
- Checkers: `checker/test_qm9_thermo_gap_gdb_97_to_144.py`,
  `checker/test_qm9_thermo_gap_gdb_145_to_192.py`.

Verdict lines:

```text
OK qm9-thermo-gap-gdb-97-to-144 checks=96 measured_ok=96
OK qm9-thermo-gap-gdb-145-to-192 checks=96 measured_ok=96
```

## Seed 8: CCCBDB rotational constants batch c (2026-12-19)

- Source: twelve CCCBDB experimental pages for isobutane (75285),
  cyclopropane (75194), ethylene oxide (75218), acetic acid (64197),
  methyl formate (107313), dimethylamine (124403), nitromethane (75525),
  dichloromethane (75092), propyne (74997), ethyl chloride (75003),
  ethylamine (75047), acetonitrile (75058); retrieved `2026-12-19T09:10:19Z`;
  references in `sources/cccbdb-rot-2026-12-19-c/MANIFEST.json`.
- Freeze: raw HTML under `sources/cccbdb-rot-2026-12-19-c/raw/`;
  `EXTRACTED.tsv` sha256
  `dab45e165ff28bcca70ebd5ad5c5b63e31dd71f160e49f5b178f8b3f72cebf7e`;
  `MANIFEST.json` sha256
  `0f81d1e01e9a35c08eda6dee6a545624ccbde2f92d66b4501373aba20a1e1bcb`.
- Spec: `data/lit-tables/cccbdb-rotational-2026-12-19-c.json`.
- Rows: `PHY-0070`..`PHY-0075` (six pairs, two molecules each), 8 checks each,
  48 checks total; max residual/band ratios: 0.1837446613, 0.2022560743,
  0.5012047782, 0.4349805709, 0.4696083986, 0.4451062496.
- Checkers: `checker/test_cccbdb_rot_isobutane_cyclopropane.py`,
  `checker/test_cccbdb_rot_ethylene_oxide_acetic_acid.py`,
  `checker/test_cccbdb_rot_methyl_formate_dimethylamine.py`,
  `checker/test_cccbdb_rot_nitromethane_dichloromethane.py`,
  `checker/test_cccbdb_rot_propyne_ethyl_chloride.py`,
  `checker/test_cccbdb_rot_ethylamine_acetonitrile.py`.
