# ROW-SCHEMA.md — physics row schema v0.1

Inherits all six top-level components of `agent-math-ledger` checker v0.3
(`object_registration` / `proposition_registration` / `certificate_status` / `protocol_slots` /
`budget` / `history`) plus `row_id`. No top-level field outside that whitelist is admitted;
`replaces` and `planted_defect` are carried over as the same v0.3 exceptions.

Row ids are `PHY-####` and are **independent** of math-ledger's `ROW-2026-####`, so the two courts
cannot collide. The checker port indexes by the `row_id` field and requires filename == row_id.

## The four added fields

Sourced verbatim from Judgment 0 (user final text 2026-12-05), not invented here:

| field | source | content |
|---|---|---|
| `frozen_window` | §4.3 "窗口事先固定…事后选择窗口会引入选择偏差，因此窗口必须先于数据冻结" | ISO-8601 interval `start/end` plus `registered_at` (registration date, earlier than any observation) |
| `tolerance_band` | §4.3 "容差事先划定" | `value` (numeric or explicit "不涉及" with reason) plus `stipulated_by` |
| `direction_stipulations` | §4.4 "方向条件必须在界外另行约定"; 推论 1 双指标 | `rule` (which side of the quantitative bound counts as agreement), `false_accept` / `false_reject` registered separately, `stipulated_by` |
| `cut_registration` | §4.3 "切口必须登记"; §5 "切口必须以显式条目常驻" | `grid`, `boundary`, `excluded`, `justification`, `registered_at` — permanent, never silently overwritten |

## Alignment with the v0.4 draft

`docs/SCHEMA-RESIDUE-FIELDS-v0.4-DRAFT.md` in math-ledger proposes three fields inside
`protocol_slots`: `frozen_window`, `tolerance_band`, `direction_stipulations`. This schema keeps
those **names and semantics** so a later v0.4 migration is a rename of location, not a rename of
concept. The fourth field `cut_registration` is added here because Judgment 0 §5 makes the cut a
first-class registration axiom; a physics fragment cannot be sealed without saying what was cut
out.

Location: all four live under `protocol_slots` in this version, matching the v0.4 draft's
placement. A future v0.4 promotion may lift them to top level; that change is an explicit
migration with a recorded mapping, not a silent edit.

```json
"protocol_slots": {
  "frozen_window": {
    "interval": "2026-12-05T00:00:00Z/2026-12-12T00:00:00Z",
    "registered_at": "2026-12-05T00:00:00Z"
  },
  "tolerance_band": {
    "value": "±1e-10",
    "stipulated_by": "registrar"
  },
  "direction_stipulations": {
    "rule": "agreement = candidate equals reference within tolerance on the frozen samples",
    "false_accept": "count of frozen samples accepted while outside band",
    "false_reject": "count of frozen samples rejected while inside band",
    "stipulated_by": "registrar",
    "note": "Fano bound h2(p)=h2(1-p) cannot supply direction"
  },
  "cut_registration": {
    "grid": "all binary strings of length 8",
    "boundary": "window endpoints exclusive",
    "excluded": ["runs outside the registered window", "physical hardware noise beyond the frozen input"],
    "justification": "finite sealable slice; cut is residue, not erased",
    "registered_at": "2026-12-05T00:00:00Z"
  }
}
```

## Required-for rule

All four are required for every row in this court (the court only accepts sealable fragments;
there is no `lane=registry` escape hatch). Missing or empty → checker port rejects (fail-closed).
A field written as "不涉及" must carry a reason; a bare omission is not a declaration.

## What the four fields do not do

They do not make the claim true. They make the slice auditable: a later examiner can recompute
the same frozen input, hold the same tolerance and direction, and see the same cut. The cut's
reasonableness remains argued outside the protocol (§6 first point) — the machine never rules on
it.
