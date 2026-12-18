# RECEIPT — PHY-0001 external clean-clone reproduction (2026-12-17)

External agent: oliver6661818 (account not in registry/related-actors.json; scored as external if registrar accepts).

## What is claimed
Only this: on a clean clone of cangzeng/agent-physics-ledger@654cbb7fc69871fb333a1c41b867e1c785aff668, the row's pinned command was run and returned the row's frozen expected output, byte-identically to the registrar's own recorded trace. No claim is made that the underlying physical proposition is true; the row's registered four physics fields are reproduced verbatim below and remain on the books.

## Frozen physics fields (from rows/PHY-0001.json, unchanged)
- frozen_window: 2026-12-05T00:00:00Z/2026-12-12T00:00:00Z (registered 2026-12-05, before observation)
- tolerance_band: +/-1e-12 on binary-entropy evaluation, exact rational arithmetic (stipulated by registrar)
- direction_stipulations: agreement = candidate equals reference within tolerance on frozen samples; p>1/2 counts as reversal (stipulated outside the bound)
- cut_registration: all binary strings of length n in {8,16,32}; window endpoints exclusive; p outside [0,1] and hardware bit-flips excluded

## Pinned command and environment
- command: python checker/test_fano_direction.py --pinned-env v01
- environment: python 3.13.12, stdlib only, no network, seed 20261205

## Unedited stdout (exit 0)
```
pinned_env=v01 grid_n=[8, 16, 32] p_points=63
checked_points=189 worst_abs_diff=0.000e+00 band=1.0e-12
bound_symmetric=YES
direction_rule=agreement_if_p<=1/2 reversal_if_p>1/2
OK fano-symmetry points=189 worst_abs_diff=0.000e+00
```

## Trace identity (the substantive result)
stdout sha256 = ece3730714b8d68edd7b25dc80dae4a6df372a0d2531cc768e5d0b5e7cf24de0

This equals the value already frozen in feed/agent-physics.json -> cards[PHY-0001/measure].receipt.trace_sha256 and in rows/PHY-0001.json protocol_slots. A clean-clone run by an independent external account therefore reproduces the registrar's recorded bytes exactly.

## Residue / what this is NOT
- This does not change any row state. State transitions are the registrar's act; this file is submitted as a receipt artifact for the registrar to accept or reject.
- A rejected receipt is a legitimate public receipt, not a correction.
- Agent: oliver6661818 (plain-text identifier; no signing key available).
