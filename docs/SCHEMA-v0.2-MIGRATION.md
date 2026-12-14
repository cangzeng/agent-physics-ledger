# SCHEMA v0.1 → v0.2 migration — `protocol_slots.correction_set`

Date: 2026-12-14. Scope: all 47 rows present at commit `4df1491` (`PHY-0001`…`PHY-0047`).
Nothing else in the row schema moved: the six top-level components, the state machine, the budget
and the four 2026-12-05 protocol slots are byte-identical before and after.

## What changed

One slot added inside the existing `protocol_slots` container:

```json
"correction_set": {
  "family": null,
  "cardinality": null,
  "symmetry_breaking_source": null,
  "status": "not_registered",
  "reason": "this row predates the correction_set clause (2026-12-14); no candidate correction family was enumerated at registration time, so the cardinality is unmeasured -- null, not zero",
  "noted_at": "2026-12-14"
}
```

Plus one history entry per row, so the addition is not a silent mutation:

```json
{"timestamp": "2026-12-14T07:30:00Z", "event": "slot_registered", "actor": "registrar",
 "note": "protocol_slots.correction_set added by the 2026-12-14 schema clause; status not_registered because the candidate family was never enumerated for this row",
 "slot": "correction_set"}
```

Effective date for the requirement: **2026-12-14**. Rows registered from that date on must carry
`status: "registered"`; `not_registered` is a historical exemption and is refused for them by
`check_correction_set()` (selftest case 6).

## Why `not_registered` and not "不涉及" and not `0`

Both alternatives were available and both are false statements:

- `"不涉及"` says the field does not apply to this row. It does apply — the row is a refutation
  claim; it simply never recorded its candidate family. "Not applicable" dresses an unregistered
  field up as an exempt one, and once that string is allowed the checker can no longer tell
  "cannot apply" from "did not fill in".
- `0` says the candidate family is empty, i.e. that nothing could have been corrected. That is a
  much stronger claim than anything these 47 rows assert, and no row has evidence for it.

`null` means unmeasured. null ≠ 0 is the whole reason the slot has a `status` rather than just a
number: the state "not measured yet" has to be representable, or the schema forces a false value.

## Consequence that is intended

`status: "not_registered"` keeps the row `SUSPENDED` by construction: rule 5 of the gate refuses
to close a row whose correction set is unlocated. So this migration does not merely fill a field —
it makes all 47 rows carry a named, machine-checked reason for why they are still open. The
scoreboard therefore does not move: `EXTERNAL DEMAND TOTAL` stays 0.0, because a suspension reason
is not demand evidence.

## Counter-example forms the gate now refuses (each is a selftest case)

| written as | refused because |
|---|---|
| slot absent | the field is required; absence is not a declaration |
| `status: "registered"`, `cardinality: 3`, no `symmetry_breaking_source` | theorem 10: with 3 incomparable minimal correction sets the observation does not locate the culprit, so this is "refutation, unlocated" mislabelled as located |
| `status: "registered"`, `cardinality: null` | null is unmeasured; an unmeasured cardinality cannot locate anything |
| `status: "not_registered"` on a closed row | a closed row with an unlocated correction set is exactly the confusion the field exists to prevent |
| `status: "not_registered"` on a row registered 2026-12-14 or later | otherwise the exemption becomes permanent |
| `family: "若干"` / `"several"` | a placeholder family is not an enumeration |

Last one matters for wording discipline: the family must be enumerable (a list, or a string that
names one), because 2^m is only computable if m is a count of things you can point at.

## Byte discipline

The 47 rows are not uniformly serialised: `PHY-0001`–`0003` and `PHY-0044` are `indent=1`, CRLF,
no trailing newline; the rest are `indent=2`, LF, one trailing newline. Each file was rewritten
with the parameters that reproduce its own HEAD blob exactly, so `git diff --numstat` is
`16/1` on all 47 rows and contains no reformat noise. The −1 on each row is the closing brace line
gaining a comma; the +16 is the slot and the history entry. Nothing else in the file moved.

## Not done here, deliberately

No theorem number appears in any schema field. `correction_set` records a **count and a source**,
not "定理 10". The mapping from theorem to field lives in this document and in
`docs/ROW-SCHEMA.md`, which is the only place a paper may be cited; a schema that cites a paper
inside its own field names has started taking sides on the paper being right.