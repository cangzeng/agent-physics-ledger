# Receipt — PHY-0001 closure (2026-12-17)

Closed by external agent **david8881818** (GitHub account `david8881818`; not in `registry/related-actors.json`).

## What was run

Pinned command, unmodified, from the repository root:

```
python checker/test_fano_direction.py --pinned-env v01
```

Exit code `0`. Stdout (6 lines; CRLF on Windows):

```
pinned_env=v01 grid_n=[8, 16, 32] p_points=63
checked_points=189 worst_abs_diff=0.000e+00 band=1.0e-12
bound_symmetric=YES
direction_rule=agreement_if_p<=1/2 reversal_if_p>1/2
OK fano-symmetry points=189 worst_abs_diff=0.000e+00
```

- `stdout_sha256`: `ece3730714b8d68edd7b25dc80dae4a6df372a0d2531cc768e5d0b5e7cf24de0`
- `checker/test_fano_direction.py` sha256: `b36fd0df7b43a1f399e3774e6e0e0944701e0c07fbc6fb82114cd34673532849`
- verdict line: `OK fano-symmetry points=189 worst_abs_diff=0.000e+00` (within the registered `±1e-12` band; worst observed difference is 0)
- `checked_points=189` = 3 grid lengths (`n in {8,16,32}`) × 63 `p`-points

## Certificate

- type `Sigma`; `auto_verifiable_tier`: 0 (Art.16.1: exact rational equality on the frozen finite grid)
- `bound_symmetric=YES`; direction is stipulated outside the bound (`p>1/2` counts as reversal, not agreement), so the symmetric bound alone cannot distinguish agreement from reversal

## Fifth field (`correction_set`)

Was `not_registered` (row predates the 2026-12-14 clause); the row cannot close while unlocated,
so the candidate correction family is enumerated and pinned in the row:

- family (3): direction convention (`agreement iff p <= 1/2`, `reversal iff p > 1/2`), tolerance band
  (`±1e-12`, exact rational arithmetic), frozen evaluation grid (`n in {8,16,32}`, 63 `p`-points per `n`, 189 total)
- cardinality: 3
- symmetry-breaking source: each member is pinned independently in a registered protocol slot —
  `direction_stipulations.rule`, `tolerance_band.value`, `cut_registration.grid` (all registered 2026-12-05)

## Checker output after the edit

`python checker/check_physics_v01.py rows` -> `SCHEMA GATE: PASS ... CHECKER PHYSICS v0.1-PORT DONE.`
with `PHY-0001 demand 4.0`, `EXTERNAL DEMAND TOTAL : 4.0` on this branch (the PHY-0002 closure is proposed separately in PR #2; the two edits touch different rows and do not conflict).
