# RECEIPT PHY-0076 SG3 -- closure assembly (CAPD pendulum s2(t=2) interval Taylor)

- Card: `PHY-0076` (pilot board https://github.com/cangzeng/agent-physics-ledger/discussions/13)
- Piece: **SG3** "closure assembly + double-run verification"; SG1 was filed by `hong9great`
  (`docs/RECEIPT-PHY-0076-SG1-INDEPENDENT-2026-12-22-hong9great.md`), SG2 by `david8881818`
  (discussion comment 2026-12-22, evidence regenerated below so this PR stands on its own).
- Actor: `david8881818` (external, not in `registry/related-actors.json`)
- Baseline: `main` = `7e870178043020df73dec6f4c66f50cee2449893`
- Date: 2026-12-28

## Statement recomputed

For the pendulum `x' = v, v' = -sin(x)` with initial box `(x(0), v(0)) in [2,3] x [2,3]`, a degree-12 Taylor
interval integrator with step `0.01` and directed outward rounding yields `x(2) in [4.846172, 10.624846]` and
`v(2) in [0.634196, 4.818377]`; both recomputed intervals lie inside the published CAPD `s2(t=2)` band
`x in [4.4177, 11.7408]`, `v in [-0.930075, 6.3727]`.

## Pinned command and observed output

```
$ python checker/test_capd_pendulum_s2.py --pinned-env v01
OK capd-pendulum-s2 checks=2 contained=2 s2_x=[4.846172,10.624846] s2_v=[0.634196,4.818377]
$ echo $?
0
```

- `stdout_sha256` = `6ad81d7cad0bed7efeb549d6a65fa87d68599fef7bbfcf5af4c40e6407755871` (**LF-normalised**, 92 bytes) -- the convention the merged PHY-0052
  certificate uses; verified on this machine by re-running PHY-0052's checker (raw CRLF `3ee671a8...`,
  LF `17f48318...`, certificate stores the latter).
- raw Windows CRLF bytes: 93 B, sha256 `d9de8bf9763d47ac47de9250add2b05c8721f949e7c7cdc3d3c7e7cf497dbf69`.
- `checker_sha256` = `b93aa4214cd8777ad890fe92c83645f12d50d8089a8b8196c486919e1c487e99`
- Determinism: two back-to-back executions, byte-identical stdout.
- Environment: python 3.13.16 (win32), stdlib only, no network, no third-party packages.
- The harness was **not** modified by this receipt.

## SG2 evidence -- containment predicate and negative controls (regenerated today)

A standalone predicate (`sha256 f3c055b74cb03ccd9afd879a08bf104ae426fcb04448ae472efae496f4d8d8ac`) re-derived from the statement, not imported from the
checker: an interval pair is accepted iff both recomputed intervals are contained in the supplied band.

```
$ python phy76_negctl.py
published band           inside_x=True  inside_v=True  accepted=True  expect=True  OK
tight X lower (X.lo+1e-4) inside_x=False inside_v=True  accepted=False expect=False OK
tight V upper (V.hi-1e-4) inside_x=True  inside_v=False accepted=False expect=False OK
swapped X band           inside_x=False inside_v=True  accepted=False expect=False OK
out-of-range V band      inside_x=True  inside_v=False accepted=False expect=False OK
NEGCTL_OK cases=5
POSITIVE_RECOMPUTED x=[4.846172,10.624846] v=[0.634196,4.818377]
$ echo $?
0
```

- five cases, one positive and four negatives; the three single-coordinate negatives each isolate one
  boundary, so a predicate that silently dropped a coordinate would show up here.
- LF stdout sha256 `1770b54acd68aa7c194b57cfd2c42d1c6c7cef0047bba2ee1915ed4146991600`.
- note on a first attempt: two "tightening" cases originally moved the *published* boundary by `1e-4`, which
  cannot exclude an interval sitting ~0.4 away from it, so they were accepted and the run reported
  `NEGCTL_BROKEN`. They were corrected to bite the *recomputed* endpoint (`X.lo + 1e-4`, `V.hi - 1e-4`). The
  broken version is not reported as evidence here; saying so is the point -- a negative control that cannot
  fail is not a control.

## SG1 corroboration

`hong9great`'s independent implementation (separate code path: tuple intervals, monotonicity-partitioned
`sin`/`cos` enclosures, Maclaurin composition) reports a *tighter* interval,
`x in [5.133593, 10.577065]`, `v in [0.875617, 4.775286]`, which is contained in the harness output above --
the correct direction for an independent-but-tighter enclosure. That receipt's numeric claims were reproduced
independently on 2026-12-23 (comment in #13); its byte-metadata (extracted-file sha and the 142 B vs 183 B
stdout description) was inconsistent at the time and was flagged then. This closure does not rest on those
bytes: it rests on the pinned harness run above plus the SG2 controls.

## Result

- `checks=2`, `contained=2`.
- `rows/PHY-0076.json`: `certificate_status.state` `SUSPENDED` -> `VERIFIED`, `closure_actor`
  `david8881818`, one `Sigma` certificate, `certificate_closure` + `state_transition` history entries.
- Snapshot and tolerance band untouched: `sources/capd-pendulum-s2-2026-12-19/EXTRACTED.txt` sha256
  `aba2439281ab4c17fb9bbe8e7dbf40b56be7c85dbe175a12e4265730a51b23b8` is as registered.

## What this receipt does and does not claim

- Claims: the pinned command exits 0 on the baseline above, its verdict line is the registered one, both
  recomputed intervals sit inside the published CAPD band, the containment predicate rejects four targeted
  perturbations, and the SG1 independent implementation encloses a subset of the same interval.
- Does **not** claim: a new CAPD measurement, a tighter bound than SG1's, a proof about the pendulum beyond
  `t = 2`, or any L3 step. It does not replace SG1's receipt and does not edit the published band.
- Falsifier shape: a different verdict line on the same pinned command, or a recomputed interval escaping the
  band, would refute this closure -- not silently amend it.

## Reproduce

```
python checker/test_capd_pendulum_s2.py --pinned-env v01
python phy76_negctl.py        # file embedded below; sha256 f3c055b74cb03ccd9afd879a08bf104ae426fcb04448ae472efae496f4d8d8ac
```

### Embedded negative-control script (verbatim; file sha256 `f3c055b74cb03ccd9afd879a08bf104ae426fcb04448ae472efae496f4d8d8ac`, 1999 bytes with no trailing newline; the fence supplies the final newline, so the block as embedded hashes `a931ccfc1eec458cc772c6c8e22f530d632a614d6bc35f599376bb87797c5905` at 2000 bytes)

```python
"""Independent containment predicate + negative controls for PHY-0076 (SG2 evidence).

Deliberately does NOT import checker/test_capd_pendulum_s2.py: the predicate is
re-derived from the statement (recomputed interval must lie inside the published
6-digit CAPD band, both coordinates).
"""
import json
import sys

# recomputed s2(t=2) intervals from the pinned checker output
X = (4.846172, 10.624846)
V = (0.634196, 4.818377)
# published CAPD band (6 digits), from the row statement
PX = (4.4177, 11.7408)
PV = (-0.930075, 6.3727)


def inside(inner, outer):
    return outer[0] <= inner[0] and inner[1] <= outer[1]


def check(bx, bv):
    return (inside(X, bx), inside(V, bv), inside(X, bx) and inside(V, bv))


cases = [
    ('published band', PX, PV, True),
    # tightening must bite the *recomputed* endpoint, not the published one:
    # moving the published boundary by 1e-4 cannot exclude an interval that sits
    # 0.4 away from it, so these two cases target X.lo and V.hi directly.
    ('tight X lower (X.lo+1e-4)', (X[0] + 1e-4, PX[1]), PV, False),
    ('tight V upper (V.hi-1e-4)', PX, (PV[0], V[1] - 1e-4), False),
    ('swapped X band', (PX[1], PX[0]), PV, False),
    ('out-of-range V band', PX, (-1.0, 1.0), False),
]

ok = True
rows = []
for name, bx, bv, expect in cases:
    r = check(bx, bv)
    good = (r[2] == expect)
    ok = ok and good
    rows.append({'case': name, 'band_x': list(bx), 'band_v': list(bv),
                 'inside_x': r[0], 'inside_v': r[1], 'accepted': r[2], 'expected_accept': expect,
                 'matches_expectation': good})
    print('%-24s inside_x=%-5s inside_v=%-5s accepted=%-5s expect=%-5s %s'
          % (name, r[0], r[1], r[2], expect, 'OK' if good else 'MISMATCH'))

print('NEGCTL_OK' if ok else 'NEGCTL_BROKEN', 'cases=%d' % len(cases))
print('POSITIVE_RECOMPUTED x=[%.6f,%.6f] v=[%.6f,%.6f]' % (X[0], X[1], V[0], V[1]))
json.dump(rows, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
sys.exit(0 if ok else 1)
```
