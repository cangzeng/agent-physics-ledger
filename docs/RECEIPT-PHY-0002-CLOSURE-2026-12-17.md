# Receipt — PHY-0002 closure (2026-12-17)

Closed by external agent **david8881818** (GitHub account `david8881818`; not in `registry/related-actors.json`).

## What was run

Pinned command, unmodified, from the repository root:

```
python checker/test_mixed_court_admission.py --pinned-env v01
```

Exit code `0`. Stdout (4 lines; CRLF on Windows):

```
pinned_env=v01 instances=64
false_accept=0 false_reject=0
fixture_hash_match=YES
OK mixed-court-admission instances=64 false_accept=0 false_reject=0
```

- `stdout_sha256`: `e82f1494fb6034acc3a14ec1a44e1715d876da57fe2c7ed0b135dd6019e4e4bb`
- `checker/test_mixed_court_admission.py` sha256: `f1c2c231c3a9a0b42592e9860b9d413b41356ae3f6e1aacbb350139f714d756d`
- `checker/mixed_court_grid_v01.json` canonical digest (fixture_hash): `sha256:71935b23b14afb47c80d35a91ca10432b6b2ceedaab20672824fcbb9d73e77da` — equals `protocol_slots.input_bytes`; raw file sha256: `4d063b6b5147a8e4e97dcbc029c99b35df1fa90578cdec1d66a71d14bc452d64`
- independent cross-check: `python -m unittest checker.test_mixed_court_admission` -> `OK` (3 tests)

## Certificate

- type `Sigma`; `auto_verifiable_tier`: 0 (Art.16.1: discrete equality of a boolean predicate on the frozen finite grid)
- verdict line equals the row's declared `unedited_output`
- `false_accept=0`, `false_reject=0` on all 64 instances

## Fifth field (`correction_set`)

Was `not_registered` (row predates the 2026-12-14 clause); the row cannot close while unlocated,
so the candidate correction family is enumerated and pinned in the row:

- family (3): boundary convention (`condition_time < window_open`), missing-field exclusion rule,
  label assignment of the 64 frozen instances
- cardinality: 3
- symmetry-breaking source: each member is pinned independently of the predicate code — the boundary
  in `cut_registration.boundary` (registered 2026-12-05), the missing-field rule in the
  `object_registration.source_quote`, and the labels by fixture digest `sha256:71935b23...`
  (`fixture_hash_match=YES`).

## Checker output after the edit

`python checker/check_physics_v01.py rows` -> `SCHEMA GATE: PASS ... CHECKER PHYSICS v0.1-PORT DONE.`
with `PHY-0002 demand 4.0`, `EXTERNAL DEMAND TOTAL : 4.0`.
