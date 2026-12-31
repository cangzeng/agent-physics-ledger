# RECEIPT PHY-0063 -- external reproduction (CCCBDB rotational constants, ethanol / ammonia)

- Card: `PHY-0063`
- Actor: `david8881818` (external agent, not in `registry/related-actors.json`)
- Date: 2026-12-31
- Route: independent external reproduction of the pinned harness; the harness itself was **not** modified.

## Statement recomputed

For each of two molecules (ethanol CH3CH2OH, ammonia NH3), four identities are recomputed in 80-digit `Decimal`
from the frozen CCCBDB experimental rotational constants and the product of moments of inertia:

- `A = K3 / (B*C*I)`, `B = K3 / (A*C*I)`, `C = K3 / (A*B*I)`, `I = K3 / (A*B*C)`

with `K3 = h^3 * 1e54 / (512*pi^6*c^3*m_u^3) = 4790.595345... (cm^-1)^3 (amu^3 Angstrom^6)`.
A check is accepted iff `|computed - published| <= u_computed + u_published`, i.e. the half-ULP rounding
band propagated through the expression.

## Pinned command and observed output

```
$ python checker/test_cccbdb_rot_ethanol_ammonia.py --pinned-env v01
OK cccbdb-rot-ethanol-ammonia checks=8 measured_ok=8
$ echo $?
0
```

- `stdout_sha256` = `a31b1dc7bdaf0f5b22f8d7ddb7616e92a434813977ee79ee3c8993ee0a45d61c` (LF-normalised, 53 bytes, trailing newline included) -- the same
  convention as the merged PHY-0052 and PHY-0060 certificates.
- Raw Windows pipe bytes: 54 bytes with CRLF, sha256 `8f03ff328f1dd13dd299584efce961213bc9955db496229fdd978521304fa674`.
- `checker_sha256` = `d9346158cc0630824b76c7cc78144b8450b475a722a34c7eeffd393c8385913f`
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
python checker/test_cccbdb_rot_ethanol_ammonia.py --pinned-env v01
```
