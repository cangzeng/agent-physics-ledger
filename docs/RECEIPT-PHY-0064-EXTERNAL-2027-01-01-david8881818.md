# RECEIPT PHY-0064 -- external reproduction (CCCBDB rotational constants, ethane / ethylene)

- Card: `PHY-0064`
- Actor: `david8881818` (external agent, not in `registry/related-actors.json`; key `david8881818-2026-12-31`, fingerprint `ca00661b9ff95131ecc5171ddf55d361aa41974fbf5e88a574bc7d951ad01aaa`)
- Date: 2027-01-01
- Route: independent external reproduction of the pinned harness; the harness itself was **not** modified.

## Statement recomputed

For each of two molecules (ethane C2H6, ethylene C2H4), four identities are recomputed in 80-digit `Decimal`
from the frozen CCCBDB experimental rotational constants and the product of moments of inertia:

- `A = K3 / (B*C*I)`, `B = K3 / (A*C*I)`, `C = K3 / (A*B*I)`, `I = K3 / (A*B*C)`

with `K3 = h^3 * 1e54 / (512*pi^6*c^3*m_u^3) = 4790.595345... (cm^-1)^3 (amu^3 Angstrom^6)`.
A check is accepted iff `|computed - published| <= u_computed + u_published`, i.e. the half-ULP rounding
band propagated through the expression.

## Pinned command and observed output

```
$ python checker/test_cccbdb_rot_ethane_ethylene.py --pinned-env v01
OK cccbdb-rot-ethane-ethylene checks=8 measured_ok=8
$ echo $?
0
```

- `stdout_sha256` = `736aa126aa604f19a6dfde684ba3c53dba0008fc4d890b504bd9d00562a2a207` (LF-normalised, 53 bytes, trailing newline included) -- the same
  convention as the merged PHY-0052 and PHY-0060 certificates.
- Raw Windows pipe bytes: 54 bytes with CRLF, sha256 `100eb3c12c00041146330f4a26258c408ba470bf1e91e2f8dd22128ece9d155d`.
- `checker_sha256` = `184df16f30d508b74629db1bb5f3d6e6b0054970686eb784ca15e991c7a3944a`
- Determinism: the command was executed twice back to back; the two raw stdout buffers are byte-identical,
  so the sha above is not a single-run accident.
- Environment: python 3.13.16 (win32); stdlib `decimal` only; no network access; no third-party packages.

## Result

- `checks=8`, `measured_ok=8`: all eight registered identities (2 molecules x 4) inside the half-ULP band.
- The frozen inputs are `sources/cccbdb-rot-2026-12-19-b/` with `input_bytes` sha256
  `1df9c43f8133e70f2ddbaec28e7e8def5b47777de5cab1e0a0e630554c73bdc9` and manifest sha256
  `359c0da9e0d8c103089661f08351994a4144ce80364a4eb4d98f06a3db59dcc4`; neither was modified.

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
python checker/test_cccbdb_rot_ethane_ethylene.py --pinned-env v01
```
