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

## Batch 3 (2026-12-06): 37-row physics inventory migration

Baseline: `agent-math-ledger` 147-row tree at `37b38a9c` plus `ROW-2026-0143..0149`.
These 37 rows are moved under the user-selected **physics-only** policy. Each PHY row carries
`migrated_from`; the original math rows are removed only after the physics checker passes.

| PHY row | migrated from | series | object |
|---|---|---|---|
| PHY-0007 | ROW-2026-0003 | <none> |  |
| PHY-0008 | ROW-2026-0008 | <none> |  |
| PHY-0009 | ROW-2026-0042 | <none> | NI-08: three conditional cosmological predictions |
| PHY-0010 | ROW-2026-0056 | Gravity is Not a Fundamental Force | GR-G-Q0: non-emptiness of the joint domain of validity |
| PHY-0011 | ROW-2026-0057 | Gravity is Not a Fundamental Force | GR-G-C: closed form of the compatibility constant C |
| PHY-0012 | ROW-2026-0058 | Gravity is Not a Fundamental Force | GR-H-kappa: identifiability of kappa once the scaling freedom s is fix |
| PHY-0013 | ROW-2026-0059 | Gravity is Not a Fundamental Force | GR-I-gate: non-emptiness of the joint model-realisability gate |
| PHY-0014 | ROW-2026-0060 | Gravity is Not a Fundamental Force | GR-N-r2: closed form of the argmin count for the residue class r = 2 |
| PHY-0015 | ROW-2026-0061 | Gravity is Not a Fundamental Force | GR-A-eta: whether the entropy-density constant eta is fixed by a micro |
| PHY-0016 | ROW-2026-0062 | Gravity is Not a Fundamental Force | GR-A-realize: realisability of the axiom set P1-P4 by concrete microsc |
| PHY-0017 | ROW-2026-0063 | Gravity is Not a Fundamental Force | GR-B-graviton: whether the graviton is a fundamental degree of freedom |
| PHY-0018 | ROW-2026-0064 | Gravity is Not a Fundamental Force | GR-B-cond3: microscopic realization of condition (iii) is what remains |
| PHY-0019 | ROW-2026-0065 | Gravity is Not a Fundamental Force | GR-C-tier-b: ontological non-fundamentality is retained as an open pro |
| PHY-0020 | ROW-2026-0066 | Gravity is Not a Fundamental Force | GR-C-discrim: no current test distinguishes classical general relativi |
| PHY-0021 | ROW-2026-0067 | Gravity is Not a Fundamental Force | GR-D-q: the counting-dilution argument carries an undetermined constan |
| PHY-0022 | ROW-2026-0068 | Gravity is Not a Fundamental Force | GR-D-alpha: the O(1) magnitude of alpha rests on a heuristic conjectur |
| PHY-0023 | ROW-2026-0069 | Gravity is Not a Fundamental Force | GR-E-eq5: whether the correspondence of Eq. (5) holds in concrete mode |
| PHY-0024 | ROW-2026-0070 | Gravity is Not a Fundamental Force | GR-E-measure: whether the choice of measure for Iq changes downstream  |
| PHY-0025 | ROW-2026-0071 | Gravity is Not a Fundamental Force | GR-F-closure: the structural gap is the absence of an explicit conditi |
| PHY-0026 | ROW-2026-0072 | Gravity is Not a Fundamental Force | GR-J-n9: the escalation gap N9 is the only channel that could promote  |
| PHY-0027 | ROW-2026-0073 | Gravity is Not a Fundamental Force | GR-J-mc: all seven pre-registered machine checks N1-N7 stand at not_ru |
| PHY-0028 | ROW-2026-0074 | Gravity is Not a Fundamental Force | GR-K-b2: the logarithmic lower bound on the spectral gap is the most f |
| PHY-0029 | ROW-2026-0075 | Gravity is Not a Fundamental Force | GR-K-b3: existence of a discrete dense subgroup sequence recovering th |
| PHY-0030 | ROW-2026-0076 | Gravity is Not a Fundamental Force | GR-L-debt24: twenty-four first-layer debts are registered and none is  |
| PHY-0031 | ROW-2026-0077 | Gravity is Not a Fundamental Force | GR-L-dl: recalculation of dL after switching the ternary hypergraph |
| PHY-0032 | ROW-2026-0078 | Gravity is Not a Fundamental Force | GR-M-eta: the physical definition of eta is not frozen, so the /t/^4 d |
| PHY-0033 | ROW-2026-0079 | Gravity is Not a Fundamental Force | GR-M-indep: the independence tension among P1, P2, P3 is unresolved |
| PHY-0034 | ROW-2026-0080 | Quantum Dimension Field | QDF-A-notrun: the ex ante prediction list stands not_run, awaiting ext |
| PHY-0035 | ROW-2026-0081 | Quantum Dimension Field | QDF-B-deff: the category assignment of deff is undetermined |
| PHY-0036 | ROW-2026-0082 | Quantum Dimension Field | QDF-C-action: the complete dimension-corrected action has not been wri |
| PHY-0037 | ROW-2026-0083 | Quantum Dimension Field | QDF-D-holo: the holographic functor is a conjectured equivalence witho |
| PHY-0038 | ROW-2026-0084 | Quantum Dimension Field | QDF-E-exceptional: whether the exceptional set of the transversality t |
| PHY-0039 | ROW-2026-0085 | Quantum Dimension Field | QDF-F-weyl: the Weyl counting and regularization invariance behind the |
| PHY-0040 | ROW-2026-0086 | Quantum Dimension Field | QDF-G-higher: rigorous error bounds for the higher differentials are m |
| PHY-0041 | ROW-2026-0087 | Quantum Dimension Field | QDF-H-functor: the functoriality of the morphism layer has not passed  |
| PHY-0042 | ROW-2026-0088 | Quantum Dimension Field | QDF-I-o2: the boundary-manifold treatment is open problem O-2 |
| PHY-0043 | ROW-2026-0089 | Quantum Dimension Field | QDF-J-higher-d: the higher-dimensional sampling threshold is a program |

No conceptual overlap remains after migration: each source row is removed from math-ledger
and carried once in this court. During the two-step window the PHY copy exists before deletion;
that temporary duplication is intentional and is resolved in the same migration batch.

