# SELECTION-PHYSICS-BATCH3.md — batch-3 bulk physics inventory

**Frozen 2026-12-06, before any batch-3 row file was written.** Annex to
`SELECTION-PHYSICS.md`; the closure criteria S1–S3 are not amended.

## S1″ — bulk open-problem inventory

The user selected the physics-only migration policy: 37 physics rows already registered in
`agent-math-ledger` are carried into this court as **open-problem inventory**. Each row keeps
its original statement and source anchor, adds `migrated_from`, and is `SUSPENDED`.

These rows are not sealable fragments. The four physics fields are explicitly "不涉及" with
reasons; the closure lane is not entered.

## S2″ — one object, one court

After the two-step window closes, each source `ROW-2026-*` is removed from
`agent-math-ledger`. `docs/DEDUP.md` batch-3 table records the 37 mappings. The temporary
copy-before-delete is documented, not hidden.

## S3″ — future promotion

A future closure candidate must be registered as a new PHY row satisfying the original S1–S3
with a frozen window, numeric tolerance, direction stipulation and cut registration. It may not
overwrite an inventory row.

## S4″ — batch cap

Batch 3 is capped at **37 rows**: `PHY-0007..0043`. This is a one-time migration cap, not a new
default batch size.
