# DEDUP.md — zero-overlap check against `agent-math-ledger`

Baseline: `agent-math-ledger` main, authoritative 130-row tree at commit `f6a36e37c4ae51db64e083e3c08c4699d3186b39`
(later `9621887b` changed only the README; rows unchanged). Every row was read from the remote
tree, not from a stale local copy.

## Occupied signature families (refuse if restated)

| family | math-ledger rows | status |
|---|---|---|
| emergent gravity / non-fundamental gravity | 0008, 0061–0068, 0080–0082 | **occupied** |
| QDF / quantum dimension field / zero-mode / spectral | 0035–0041, 0056–0060, 0069–0079, 0083–0089, 0100 | **occupied** |
| negative information / obstruction cohomology | 0091–0096, 0103 | **occupied** |
| Kac / unit-distance / list colouring / Jacobian refutations | 0037, 0127–0132 | **occupied** |
| SRG-KEM quantum resistance | 0106 | **occupied** |

## Row-by-row decision for this batch

| physics row | fragment | nearest math-ledger row | overlap verdict |
|---|---|---|---|
| PHY-0001 | Fano anchor direction asymmetry: `h₂(p)=h₂(1−p)` ⇒ bound cannot distinguish p from 1−p on a frozen Bernoulli sample family | 0037 (Kac polynomial orbit counts) — different object; 0127 (Kac refutation) — external event, not a bound-direction claim | **no overlap** — deeper fragment under Judgment 0 §4.4, not asserted anywhere in math-ledger |
| PHY-0002 | mixed-court admission decision on a frozen finite sample grid: sealable vs unsealable slice before data | 0032 (Art.15 forbidden organs), 0089 (sampling-uniqueness Prop 10.1) — neither registers the mixed-court admission predicate | **no overlap** — institutional predicate from Judgment 0 §6, not a mathematical claim |
| PHY-0003 | relay-layer reproduction of the second-layer seal discipline: two independent implementations must agree on a pinned binary-entropy schedule within a declared band | 0035 (obstacle-cohomology independent implementation), 0103 (diagnostics on register refusal data) — different objects and different implementations | **no overlap** — a hardware/implementation-layer residue fragment, the second layer of §4.3 |

## Method and honest boundary

Deduplication was performed by (a) signature family over `object_registration` names and
statements, and (b) field-level comparison of the four physics fields — none of which exist in
math-ledger rows, so no physics row can be a mere copy of a math-ledger object. This demonstrates
**these three** fragments are unregistered there. It does not prove the entire physics corpus is
uncovered; only the three selected rows were checked.

## Batch 2 (2026-12-06): open-problem inventory, PHY-0004..0006

Baseline for this batch: `agent-math-ledger` main at the 140-row tree (`e6b81fc278a7`), plus the
same-batch mathematical intake `ROW-2026-0143..0149`. The three physics cells come from
`truncation-spacetime-corpus` volume C (causal-set continuum limit, Jacobson η, Bekenstein bound).

| physics row | fragment | nearest math-ledger rows | overlap verdict |
|---|---|---|---|
| PHY-0004 | causal-set continuum limit / Hauptvermutung, faithful embeddings, manifold-likeness | 0143–0149 are A/B/D/E formal-chain cells; none asserts a Lorentzian continuum-limit claim | **no overlap** — physics inventory, not a restatement |
| PHY-0005 | freedom of η and entropy-bound saturation → layer splitting | 0143–0149 do not carry thermodynamic η; 0042 registers cosmological predictions, different object | **no overlap** — physics inventory |
| PHY-0006 | interpretation dependence of the Bekenstein bound | no math-ledger row asserts Bekenstein-bound conventions; 0042 is observational cosmology | **no overlap** — physics inventory |

These three are **open-problem inventory**, not sealable-fragment closure candidates. The four
physics fields are explicitly "不涉及" with reasons; S1/S4 for closure rows remain unchanged.
