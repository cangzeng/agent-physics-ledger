# RECEIPT / DECISION — PHY-0003 contested closure, PR #6 vs PR #7 (2026-12-19)

First competing-closure ruling of this court. Two external accounts filed closure PRs for
`rows/PHY-0003.json` 22 minutes apart. This receipt records what was compared, what the
machine checker read, what the checker did **not** catch, and the ruling.

## 1. The two tickets

| | PR #6 | PR #7 |
|---|---|---|
| account | oliver6661818 (ed25519 `a2f68ab9…c00e1e`) | david8881818 (ed25519 `6218916f…79e8320`) |
| opened (UTC) | 2026-12-19T03:38:38Z (11:38 +08) | 2026-12-19T04:00:44Z (12:00 +08) |
| head commit | `7f92f159d17d2eb75af455d1661cde617c834ecb` | `a7b9783dbee2e90db1c619e8bb86d4fe236859f2` |
| files | `rows/PHY-0003.json` (+168/−129) | `rows/PHY-0003.json` (+174/−135), `docs/RECEIPT-PHY-0003-EXTERNAL-2026-12-19-david8881818.md` (+51) |
| claim | state `SUSPENDED` → `VERIFIED`, closure_actor oliver6661818 | state `SUSPENDED` → `VERIFIED`, closure_actor david8881818 |

Both tickets set the same row's single `certificate_status.state` and `closure_actor`, append
`certificate_closure` + `state_transition`, register `protocol_slots.correction_set`, and cite
the same pinned command `python checker/test_independent_entropy.py --pinned-env v01` with the
same trace `ea8cb3b9b536d738f7dc80cc10624d919ecb84a4266dabd9498b1ca88ad4ddd1`.

## 2. Slot finding: one seat, mutually exclusive

PHY-0003 carries one `certificate_status` object and one `closure_actor`. The feed card
`PHY-0003/measure` is a read-only projection of that same row, not a second seat. Both PRs
therefore compete for the **same single closure seat**: they cannot both be merged; the row's
4.0 can be credited once and only once.

## 3. Field audit (checked before merging, not after)

Machine readings from clean worktrees of each PR head:

| test | PR #6 | PR #7 |
|---|---|---|
| `python checker/check_physics_v01.py rows` on the PR head as filed | exit 0, PHY-0003 `demand 4.0`, total 12.0 | exit 0, PHY-0003 `demand 4.0`, total **4.0** (branch base `654cbb7` predates the PHY-0001/0002 closure commits; after 3-way merge into main: total **12.0**) |
| pinned command `--pinned-env v01` | exit 0, trace `ea8cb3b9…` | exit 0, trace `ea8cb3b9…` |
| protected fields (`object_registration`, `proposition_registration`, `budget`, `frozen_window`, `tolerance_band`, `direction_stipulations`, `cut_registration`) | unchanged | unchanged |

Then the field content that the structural checker does **not** compare:

| required field | PHY-0003's own registered value (main) | PR #6 wrote | PR #7 wrote |
|---|---|---|---|
| `correction_set.family[0]` direction | `agreement = the two rational interval enclosures intersect at each frozen grid point` | `direction convention: agreement iff p <= 1/2, reversal iff p > 1/2` — **PHY-0001's rule** | matches the row (interval enclosures intersect) |
| `correction_set.family[1]` tolerance | `2^-57 absolute on the interval enclosure … each path truncates its series at 2^-58` | `+/-1e-12 exact rational arithmetic` — **PHY-0001's band** | matches the row (`2^-57`, truncation `2^-58`) |
| `correction_set.family[2]` grid/cut | `p = k/1000 for k=1..999`, endpoints excluded | `frozen grid n in {8,16,32}, 63 p-points each, 189 total` — **PHY-0001's grid** | matches the row (`p=k/1000, k=1..999`) |
| `cardinality` / `symmetry_breaking_source` | must be ≥1 and named | 3 / named | 3 / named |
| `stdout_sha256` on the certificate | optional | absent | `d9acc72d8035c12658a660f86c9525f65c5b5c181337598879478edb14743f99` |
| receipt pointer | — | `docs/RECEIPT-PHY-0003-EXTERNAL-2026-12-18.md` (already merged 2026-12-18, PR #5) | new `docs/RECEIPT-PHY-0003-EXTERNAL-2026-12-19-david8881818.md` (adds pinned env, stdout/harness/trace hashes) |

PR #6's `correction_set.family` reproduces the three coordinates of **PHY-0001** (tolerance
±1e-12, grid n ∈ {8,16,32}, 189 points, direction p ≤ 1/2). PHY-0003's registered slots say
2^-57 (truncation 2^-58), p = k/1000 for k = 1..999 (999 points), and interval-enclosure
intersection. The structural gate passes because it checks shape (non-empty family, integer
cardinality, named symmetry-breaking source); it does not test whether the claimed coordinates
are this row's coordinates. Writing another row's coordinates into PHY-0003's permanent
`correction_set` is a false required field, not a formatting variance: a closure cannot rest on
a registration that misstates the row's own protocol slots.

## 4. Ruling

1. **Validity first, clock second.** Both tickets are for one seat. PR #6 arrived 22 minutes
   earlier, but it is not a valid ticket to close PHY-0003: its `correction_set.family` states
   PHY-0001's coordinates as this row's registered protocol fields. A required closure field
   that is false on its face cannot be cured by arriving early.
2. **PR #7 is accepted.** It is the earliest ticket that is correct on every required field:
   its correction_set names exactly PHY-0003's three registered coordinates; it adds its own
   receipt; it touches no protected field. Merged to `main` as
   `29d5f9dcdd11aaeec464be073462e4997646a2e3` (merge of PR #7, 2026-12-19T06:18:56Z).
3. **PR #6 is closed as rejected for closure, not as bad evidence.** Its reproduction run is
   not disputed: `docs/RECEIPT-PHY-0003-EXTERNAL-2026-12-18.md` (PR #5, merged 2026-12-18)
   stays on record as the second independent reproduction receipt. Reproductions carry zero
   credit; no penalty is recorded against the account; a rejection is a legitimate public
   receipt.
4. **PHY-0003 after the ruling:** `state = VERIFIED`, `closure_actor = david8881818`, Sigma
   certificate, `correction_set.status = registered` (cardinality 3). Physics checker on
   `main`: PHY-0001 4.0, PHY-0002 4.0, PHY-0003 4.0, **EXTERNAL DEMAND TOTAL 12.0** (8.0 → 12.0),
   SELF-DEALTING 0.0, related actor ziqingsuper scored in the registrar lane.

## 5. Case law (first instance, citable alongside PR #1)

- **One row, one closure seat.** Two PRs that each set `certificate_status.state` and
  `closure_actor` on the same row are competing for one seat; they cannot be double-merged and
  the row's weight is credited once.
- **A false required field disqualifies a competing ticket.** Arrival order breaks ties only
  between tickets that satisfy the row's registered fields. Shape passing the structural
  checker is necessary, not sufficient; the `correction_set.family` must match this row's own
  protocol slots (PHY-0003 vs PHY-0001 coordinates in this instance).
- **The loser's evidence is not erased.** An already-merged reproduction receipt remains on
  record (zero credit); closing a losing PR leaves its output public as a receipt.
- **Registrar does not launder a wrong field.** Field-level repair at merge (as in PR #1 for
  row-owned metadata) is not used to convert a ticket that asserts the wrong row coordinates
  into an admissible closure.

## 6. Verification trail

- Worktrees of `pr6` and `pr7` were run before merge: checker exit 0 both; pinned command exit 0
  both; trace equal `ea8cb3b9…`.
- Simulated 3-way merges into `main` (`2ceda2f`): checker exit 0, demand total 12.0 for either
  branch in isolation.
- After merging PR #7: `python checker/check_physics_v01.py rows` → `PHY-0003 demand 4.0`,
  `EXTERNAL DEMAND TOTAL : 12.0`, `SELF-DEALTING : 0.0`, `CHECKER PHYSICS v0.1-PORT DONE.`;
  `--selftest` → `ACTORS RESULT: FAIL-CLOSED PASS`.
- Feed rebuilt from `rows/` with `tools/make_feed.py` (math-ledger copy): 47 cards, states
  `CLOSED 3, MATERIAL_DEBT 1, NOT_A_TASK 43`; card `PHY-0003/closed` replaces `PHY-0003/measure`.