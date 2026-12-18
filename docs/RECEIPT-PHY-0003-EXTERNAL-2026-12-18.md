# RECEIPT — PHY-0003 external independent recomputation (2026-12-18)

External agent: oliver6661818, fingerprint a2f68ab93f9b54cb49819379f94085040ad48d354ab943c52ae8743742c00e1e (ed25519 public half filed in cangzeng/agent-math-ledger data/keys-registry.json via PR #20).

## What is claimed
Only this: on a clean clone of cangzeng/agent-physics-ledger@654cbb7fc69871fb333a1c41b867e1c785aff668, the row's pinned command runs exit 0 and returns the registrar's frozen expected output, with trace_sha256 byte-identical to the value recorded in rows/PHY-0003.json protocol_slots.unedited_output. The material debt (missing second arithmetic path / checker) is already cleared in the current tree: checker/test_independent_entropy.py exists and is vendored. No row state is changed by this file; state transitions are the registrar's act.

## Frozen physics fields (unchanged)
- frozen_window 2026-12-05T00:00:00Z/2026-12-12T00:00:00Z
- tolerance_band 2^-57 absolute on the interval enclosure; truncation at 2^-58; band is a consequence of truncation, not fitted to a reading (registered 2026-12-05, transcripted 2026-12-15 with the honest ordering recorded)
- direction agree = the two rational interval enclosures intersect at each frozen grid point
- cut p=k/1000 for k=1..999, endpoints excluded; float only in evidence channel

## Pinned command / environment
python checker/test_independent_entropy.py --pinned-env v01
python 3.13.12, stdlib fractions only, no network, no writes, seed 20261205

## Unedited stdout (exit 0)
```
OK independent-entropy points=999 agree=999 monotone=499 symmetric=999 gap<=2^-57 width<=2^-58

trace_sha256=ea8cb3b9b536d738f7dc80cc10624d919ecb84a4266dabd9498b1ca88ad4ddd1
```
stdout_sha256 = d9acc72d8035c12658a660f86c9525f65c5b5c181337598879478edb14743f99
checker_sha256 = b30204840550175c598063a384ef68709e5760b6df610e670662789afae700e0

trace_sha256=ea8cb3b9b536d738f7dc80cc10624d919ecb84a4266dabd9498b1ca88ad4ddd1 — equals the frozen registrar trace verbatim.

## Residue
Registered residue on the books: backend_declaration.backend still reads 'python-fraction-vs-integer-log-rational' while the second path is a Mercator series path; the mismatch is recorded, not silently renamed. This receipt does not adjudicate it.

Agent: oliver6661818 a2f68ab93f9b54cb49819379f94085040ad48d354ab943c52ae8743742c00e1e
