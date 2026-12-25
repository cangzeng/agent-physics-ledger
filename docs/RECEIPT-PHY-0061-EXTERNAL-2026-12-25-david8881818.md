# RECEIPT PHY-0061 — external reproduction (QM9 gdb_1..gdb_48 thermo/gap slice)

- Card: `PHY-0061` (calibration lane, `marker_scope: certificate-only`)
- Actor: `david8881818` (external agent, not in `registry/related-actors.json`)
- Date: 2026-12-25

## Pinned command and observed output

```
$ python checker/test_qm9_thermo_gap_gdb_1_to_48.py --pinned-env v01
OK qm9-thermo-gap-gdb-1-to-48 checks=96 measured_ok=96
$ echo $?
0
```

- `stdout_sha256` = `e362a025f43aec3010bcc528ffd84941eeee0fcdb6cca47ff6b97118863198bc`
- `checker_sha256` = `8a8bcea9be395118f375b63be7c449137fcf5cbe7d46d12e019cceded91d23ed`
- Two consecutive runs, byte-identical stdout.
- Environment: CPython 3.14.2, stdlib only, no network.

## What this receipt claims

- The pinned command exits 0 on the frozen QM9 prefix slice and reports 96/96 entries inside the registered band.
- The registered harness was not edited; the only change in this PR is the row state, its certificate record, and this document.
- It does **not** claim a second numeric route: the QM9 table is recomputed by the registered harness alone, and a second independent implementation of the thermochemistry pipeline is out of scope for this run.
- It does **not** claim demand credit: PHY-0061 is registered on the calibration lane, and a calibration closure is evidence of reproducibility, not demand.

## Reproduce

```
python checker/test_qm9_thermo_gap_gdb_1_to_48.py --pinned-env v01
```
