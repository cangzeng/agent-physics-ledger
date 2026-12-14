# ROW-SCHEMA.md — physics row schema v0.1

Inherits all six top-level components of `agent-math-ledger` checker v0.3
(`object_registration` / `proposition_registration` / `certificate_status` / `protocol_slots` /
`budget` / `history`) plus `row_id`. No top-level field outside that whitelist is admitted;
`replaces` and `planted_defect` are carried over as the same v0.3 exceptions.

Row ids are `PHY-####` and are **independent** of math-ledger's `ROW-2026-####`, so the two courts
cannot collide. The checker port indexes by the `row_id` field and requires filename == row_id.

**Field name inside `object_registration` is `object_name`, not `name`.** The earlier example in
this file said `name`; all 47 rows say `object_name`. Corrected 2026-12-14, because a schema
document that disagrees with the rows is the same failure it is supposed to prevent.

## The five protocol fields

Sourced verbatim from Judgment 0 (user final text 2026-12-05), not invented here:

| field | source | content |
|---|---|---|
| `frozen_window` | §4.3 "窗口事先固定…事后选择窗口会引入选择偏差，因此窗口必须先于数据冻结" | ISO-8601 interval `start/end` plus `registered_at` (registration date, earlier than any observation) |
| `tolerance_band` | §4.3 "容差事先划定" | `value` (numeric or explicit "不涉及" with reason) plus `stipulated_by` |
| `direction_stipulations` | §4.4 "方向条件必须在界外另行约定"; 推论 1 双指标 | `rule` (which side of the quantitative bound counts as agreement), `false_accept` / `false_reject` registered separately, `stipulated_by` |
| `cut_registration` | §4.3 "切口必须登记"; §5 "切口必须以显式条目常驻" | `grid`, `boundary`, `excluded`, `justification`, `registered_at` — permanent, never silently overwritten |
| `correction_set` | 0C 定理 10 + 命题 4（2026-12-14 加入） | `family`, `cardinality`, `symmetry_breaking_source`, `status`, `reason`, `noted_at` — 见下 |

### `correction_set` — how big is the candidate family, and what broke the tie

定理 10 的读法是：一次观测不符给出的是**候选修正集的边界**，不是"某个假设被否证"。极小修正集恰有
2^m 个、基数为 m、两两互不包含；对称先验下后验相等，不提供方向。落到字段上只有一句：

> 基数大于一而不写"哪一条独立信息打破了对称"，这一行的否证只能记成**反驳（未定位）**。

```json
"correction_set": {
  "family": "the enumerated family of adjustable parameters, or a reference to it (never \"若干\")",
  "cardinality": 4,
  "symmetry_breaking_source": "the calibration run on 2026-12-06 that fixed the third parameter independently",
  "status": "registered",
  "reason": null,
  "noted_at": "2026-12-14"
}
```

Rules the checker enforces (`checker/check_physics_v01.py`, `gate_correction_set`):

1. the slot must exist;
2. `status` ∈ {`registered`, `not_registered`};
3. `registered` → `family` a non-empty string, `cardinality` an integer ≥ 1, and if `cardinality > 1`
   then `symmetry_breaking_source` non-empty;
4. `registered` with `cardinality: null` is rejected — null means unmeasured, and an unmeasured
   cardinality cannot locate a refutation;
5. `not_registered` → `reason` non-empty **and** the row must be `SUSPENDED`: a row cannot be closed
   while its correction set is unlocated;
6. a row registered on or after **2026-12-14** may not use `not_registered` — the escape hatch is
   for the historical rows only, otherwise it becomes permanent.

存量 47 行的处理：不填"不涉及"，也不填 0。两类都不是事实——"不涉及"把没登记伪装成不适用，
`0` 宣告候选族为空。填 `status: "not_registered"`、`cardinality: null` 加一条 `reason` 写明
"本行先于本条款"。null ≠ 0，这条纪律在 `docs/SCHEMA-v0.2-MIGRATION.md` 里逐行记录。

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
  },
  "correction_set": {
    "family": ["p", "n", "anchor threshold"],
    "cardinality": 3,
    "symmetry_breaking_source": "the 2026-12-06 calibration fixed p independently of n",
    "status": "registered",
    "reason": null,
    "noted_at": "2026-12-14"
  }
}
```

## Required-for rule

All five are required for every row in this court (the court only accepts sealable fragments;
there is no `lane=registry` escape hatch). Missing or empty → checker port rejects (fail-closed).
A field written as "不涉及" must carry a reason; a bare omission is not a declaration.

Enforcement lives in `gate_physics_fields()` (the four 2026-12-05 slots) and
`gate_correction_set()` (the fifth), not in `base_check()`: `base_check` only owns the top-level
whitelist, the six components, the state machine and the budget. A 2026-12-14 review claimed the
four slots were documented-but-unenforced; that was wrong — they were enforced, just in the port's
own gate rather than in `base_check`. Recorded here so the next reader does not "fix" a gate that
already bites.

## What the five fields do not do

They do not make the claim true. They make the slice auditable: a later examiner can recompute
the same frozen input, hold the same tolerance and direction, and see the same cut; and, for the
fifth field, can check whether the refutation was *located* or merely *asserted*. The cut's
reasonableness remains argued outside the protocol (§6 first point) — the machine never rules on
it.
