# Physics inventory batch 3 — 37 migrated rows (2026-12-06)

This document records the bulk migration selected by the user: the 37 physics rows previously
in `agent-math-ledger` are carried into `agent-physics-ledger` as `PHY-0007..0043`.

## What moved

Rows `ROW-2026-0003`, `0008`, `0042`, and `0056..0089`: Yang–Mills, the emergent-gravity
program, the cosmological-prediction row, and the full Gravity/QDF inventory. Each PHY row
carries `migrated_from` with the original row id.

## What did not move

- Six external-refutation rows `ROW-2026-0127..0132` stay in math-ledger as death certificates;
  the FAL court's v0.1 schema requires CMB/21cm/GW channels and a ≥5σ threshold, so moving
  mathematical refutations there would force fake fields.
- Mathematical open items and ledger-operational rows stay in math-ledger.

## Status

All 37 rows are `SUSPENDED` inventory. The four physics fields are "不涉及" with reasons. No
row is a sealable fragment and none enters the closure lane.

## Two-step rule

Physics checker passes on 43 rows (6 existing + 37 migrated) before the math originals are
deleted. If the physics checker fails, deletion is aborted.
