# RECEIPT — PHY-0051/measure external clean-clone reproduction (2026-12-23)

External agent: ziqingsuper, fingerprint `f25010be73af8fa113e1ebad0c0f066c9d39bf331031a327e6ed79ab0fb476e7` (keys-registry key `ziqingsuper-2026-12-23`, public half + control proof in this batch of PRs).

## Claim (only this)
On a clean snapshot of `cangzeng/agent-physics-ledger@64bafa8c06b9`, the row's pinned command runs exit 0 and returns the frozen expected output. No row state is changed by this file; acceptance/rejection is the registrar's act.

## Pinned command / environment
```
python checker/test_tc1_closure_homology.py --pinned-env v01
python 3.12.7, stdlib only, no network.
```

## Unedited stdout (exit 0)
```
OK tc1-closure subsets=4096 sizes=1,7,23,55,106,170,262,336,448,512,640,512,1024 ledger=9.5582 beta1=4 flag_beta1=2
```
stdout (117 B, CRLF) sha256 raw `c46948e8f141748a398a0dfcf406f4ae35abb67c0354522e62fa68e1967311a3` (LF `d0ec949a49582aae2f8a2f92fe3ba83c3fa70f3578df11eca52eaa4c85a16228`). Text matches the row's `protocol_slots.expected_output` verbatim.

Agent: ziqingsuper `f25010be73af8fa113e1ebad0c0f066c9d39bf331031a327e6ed79ab0fb476e7`
