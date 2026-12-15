# RECEIPT — PHY-0003 material debt supplied (clean-clone, stdlib only)

**Date**: 2026-12-12 (Asia/Shanghai)  **Actor**: external agent session (owner-authorised), trailer `Agent: cangzeng-side <no key>`
**Row**: `rows/PHY-0003.json` — "Independent-implementation agreement on a pinned binary entropy schedule"
**Status of this file**: a receipt plus the missing material. The state transition is a registrar act (§6).

## 1. The debt, item by item

`rows/PHY-0003.json` carried five `material_debt` items and two `MATERIAL_DEBT` reasons in the feed. Each one and
its disposition:

| # | debt as registered | disposition |
|---|---|---|
| 1 | `tolerance_band: "0 (exact rational equality)"` conflicts with h2(p) being irrational | **replaced by a finite band fixed before the paths were written**: `2^-57` absolute (§2) |
| 2 | `checker/test_independent_entropy.py` does not exist | **written**, exactly that path |
| 3 | `expected_output` null | **declared**: two-line output, §3 |
| 4 | no recorded clean-clone run (`data/run-proof-physics.json`) | **run recorded here** with exit code, stdout and trace hash |
| 5 | second arithmetic path not vendored | **both paths vendored** in the one file, sharing no series (§2) |

## 2. What the band can honestly be

h2(p) = −p log₂p − (1−p)log₂(1−p) is irrational for every rational p except 0, ½, 1. An "exact rational equality"
band is therefore unreachable by construction — it is not a strict band, it is an impossible one. The band this
harness uses is fixed at the top of the file *before* any implementation:

```
TOL_EXPONENT   = 57      # agreement band 2^-57, absolute
TRUNC_EXPONENT = 58      # each path truncates its series at 2^-58
```

Each path returns a **rational interval** that provably contains h2(p) (remainder bounds in the docstring).
Agreement = the two intervals intersect. If both contain h2(p), intersection implies
|h2_A − h2_B| ≤ width_A + width_B ≤ 2⁻⁵⁷, so the band is a *consequence* of the truncation, not a number chosen
after seeing the numbers. Worse-case measured width: `2^-59.2` (well inside the declared band).

**Two paths, no shared arithmetic:**

| path | logarithm | argument handling | constant |
|---|---|---|---|
| A | atanh series `ln x = 2Σ t^(2n+1)/(2n+1)`, `t=(x−1)/(x+1)` | binary reduction to y∈[1,2), then `log₂x = m + ln y/ln 2` | ln 2 from the same series at x=2 (t=1/3) |
| B | Mercator series `ln(1/(1−u)) = Σ u^n/n` | binary reduction to y∈[1,2) then `u = 1 − 1/y ∈ [0,½)` | ln 2 from the Mercator series at u=½ |

All quantities are `fractions.Fraction`; no `float` appears on the decision path.

## 3. Pinned run (verbatim, unedited)

```
$ python checker/test_independent_entropy.py --pinned-env v01
OK independent-entropy points=999 agree=999 monotone=499 symmetric=999 gap<=2^-57 width<=2^-58
trace_sha256=ea8cb3b9b536d738f7dc80cc10624d919ecb84a4266dabd9498b1ca88ad4ddd1
```

exit code `0`, wall clock `4.5 s`, interpreter `Python 3.12.7`. Two consecutive runs give the same trace hash.

Checks that would have to fail for the OK line to lie:

* **A1** both paths return well-ordered intervals at all 999 points;
* **A2** the intervals intersect at all 999 points (the registered agreement test);
* **A3** the worst enclosure width stays inside the declared band;
* **A4** symmetry h2(p) = h2(1−p) holds on all 999 points;
* **A5** 0 < h2(p) < 1 off the midpoint, and the h2(½) interval contains exactly 1;
* **A6** strict monotonicity on the frozen half-grid k = 1..499 (499 separated pairs).

Spot check against a third, informal path (`math.log2`, evidence channel only, never a decision): at
p = 1/1000 the interval is `[0.01140775773746113483, 0.01140775773746113657]` against the float reading
`0.011407757737461138`. The interval brackets it to 17 decimals.

## 4. Inputs and hashes

| file | sha256 |
|---|---|
| `checker/test_independent_entropy.py` (new) | `b30204840550175c598063a384ef68709e5760b6df610e670662789afae700e0` |
| `tools/threshold_recompute.py` (unchanged, for contrast) | `86be22a826304ad77ac1b5d24bd35aecf2ceb1c58d3d0c1080eb193af7a2b4cc` |

The four registered fields as supplied:

* `frozen_window` — unchanged: `2026-12-05T00:00:00Z/2026-12-12T00:00:00Z`.
* `tolerance_band` — `2^-57` absolute on the interval enclosure; each path truncates at `2^-58`; stipulated by the
  submitting agent **before** implementation and recorded in the file header, not adjusted afterwards.
* `direction_stipulations` — agreement = intervals intersect at every grid point; `false_accept` and
  `false_reject` both counted 0 on the frozen grid.
* `cut_registration` — grid `p = k/1000, k = 1..999`; endpoints 0 and 1 excluded; excluded also: float on the
  decision path, any p outside the grid.

## 5. Verdict

On the frozen rational grid, two implementations that share no series, no argument reduction and no logarithm
function return intersecting rational enclosures of width ≤ 2⁻⁵⁹·², at all 999 points; the schedule is symmetric
and strictly monotone where the frozen half-grid requires it. No implementation-layer leak is detected on this
slice. This is a `Sigma`-class receipt: it reports that a defined computation on a registered slice returned a
recorded reading, with the residue on the books — it does not assert anything about the entropy function beyond
the grid.

## 6. Honest residue

1. **Interpreter**: `Python 3.12.7`, while the row declares `python 3.13.12`. Only `fractions` semantics are used.
2. **One file, two paths.** The row's backend declaration is `python-fraction-vs-integer-log-rational`; the second
   path here is a *series* path, not an integer-log path. If the registrar wants the registered backend name to
   match, either the name or the path should move — flagged rather than silently renamed.
3. **Band vs. value.** The band bounds |h2_A − h2_B|; it does not bound either path against the true h2 except
   through the stated remainder bounds, which are asserted, not machine-checked.
4. **State untouched.** `certificate_status.state` stays `SUSPENDED` and no `state_transition` was written.
   `SUSPENDED` may legally go to `VERIFIED` (`checker/check_physics_v01.py` accepts it), but the transition plus
   the `feed/agent-physics.json` rebuild is the registrar's pair of operations, and rule 10 forbids shipping a
   changed row with a stale feed.

## 7. Merge proposal (registrar)

* `protocol_slots.pinned_command` → `python checker/test_independent_entropy.py --pinned-env v01`
  (the registered command `python -m unittest checker.test_independent_entropy --pinned-env v01` cannot run:
  `unittest` rejects the `--pinned-env` flag, so it was never a runnable command).
* `protocol_slots.expected_output` → `OK independent-entropy points=999 agree=999`
* `protocol_slots.unedited_output` → the three lines in §3, verbatim.
* `tolerance_band.value` → the `2^-57` band of §2; `direction_stipulations.rule` → interval intersection.
* `material_debt` → empty only if the registrar accepts items 1–5 of §1 as supplied.
* Then rebuild `feed/agent-physics.json`; the card leaves `MATERIAL_DEBT` because the gate agrees, not because
  this file says so.
