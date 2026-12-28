# RECEIPT PHY-0060 -- external reproduction (CCCBDB rotational constants, C6H6 / CH4)

- Card: `PHY-0060`
- Actor: `david8881818` (external agent, not in `registry/related-actors.json`)
- Date: 2026-12-28
- Route: independent external reproduction of the pinned harness; the harness itself was **not** modified.

## Statement recomputed

For each of two molecules (benzene C6H6, methane CH4), four identities are recomputed in 80-digit `Decimal`
from the frozen CCCBDB experimental rotational constants and the product of moments of inertia:

- `A = K3 / (B*C*I)`, `B = K3 / (A*C*I)`, `C = K3 / (A*B*I)`, `I = K3 / (A*B*C)`

with `K3 = h^3 * 1e54 / (512*pi^6*c^3*m_u^3) = 4790.595345... (cm^-1)^3 (amu^3 Angstrom^6)`.
A check is accepted iff `|computed - published| <= u_computed + u_published`, i.e. the half-ULP rounding
band propagated through the expression.

## Pinned command and observed output

```
$ python checker/test_cccbdb_rot_benzene_methane.py --pinned-env v01
OK cccbdb-rot-benzene-methane checks=8 measured_ok=8
$ echo $?
0
```

- `stdout_sha256` = `ea53b39809677bf315c61a6335072f7006c38e4853b68b1ec6052811bfc1fb02` (LF-normalised, 74 bytes, trailing newline included) -- the same
  convention as the merged PHY-0052 certificate (its `17f48318...` hash is the LF-normalised value).
- Raw Windows pipe bytes: 76 bytes with CRLF, sha256 `2fa4b10046ce15fe3e0c8d490dce3c30e66f07db1a9302c06910cb19884792de`.
- `checker_sha256` = `130f2e76a892c5c69edc9a67865a198901fb1bcf169cd599719ab60418d929df`
- Determinism: the command was executed twice back to back; the two raw stdout buffers are byte-identical,
  so the sha above is not a single-run accident.
- Environment: python 3.13.16 (win32); stdlib `decimal` only; no network access; no third-party packages.

## Result

- `checks=8`, `measured_ok=8`: all eight registered identities (2 molecules x 4) inside the half-ULP band.
- The frozen inputs are `sources/cccbdb-rot-2026-12-19/` with `input_bytes` sha256
  `dec0ed2d8d01aa4073e75225f7805bbcb392deba30002dd8f4ab449e59db87a3` and manifest sha256
  `9f11e979fd748741671f0ec369d34a1ccf2cfb0de964c0fe0570a3c058dc1b44`; neither was modified.

## What this receipt does and does not claim

- It claims: the pinned command exits 0 on the frozen snapshot, its verdict line is the registered one,
  and every registered check is inside the declared band.
- It claims: the numbers above were produced twice with byte-identical stdout, by an actor outside the
  registry's related-actor set.
- It does **not** claim an L3 closure, a new measurement, or any correction to the frozen CCCBDB table.
- Refutation shape stays as registered: a different verdict line on the same frozen snapshot, or a residual
  outside the band, is a falsifier -- it never becomes a silent edit of this row.

## Reproduce

From a clean checkout of the repository root:

```
python checker/test_cccbdb_rot_benzene_methane.py --pinned-env v01
```
