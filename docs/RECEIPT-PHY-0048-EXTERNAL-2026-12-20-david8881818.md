# Receipt — PHY-0048 external closure (2026-12-20)

External independent closure by GitHub account `david8881818` (ed25519 fingerprint `6218916f7b98130c8e4c7c58b8584cb4fe990fea8ebcd4a2bd546ad8079e8320`), not listed in `registry/related-actors.json`.

## Pinned run

    python checker/test_trunc_b_mc1.py --pinned-env v01

Exit code 0. Verdict line:

    OK trunc-b-mc1 cases=5 nstar=3,5,9,17,33 excess_ok=5

- stdout sha256: `9efa61720720abb4600cfb1edf6f932f5c2becdfa9fd75a8594c47824445c731`
- checker sha256: `8125ce56012bd437f746e1fa78fceca125d1500ceac302d51b07c9eb3c472d5d`
- Environment: Python 3.13.16 on Windows; stdlib only; no network; two consecutive local runs produced identical verdict line and exit 0.
- Exact integer arithmetic over the frozen finite grid C in {2,4,8,16,32}; all five n* and excess values match the registered table, correction_set remains registered with cardinality 3.

Unedited stdout:

    OK trunc-b-mc1 cases=5 nstar=3,5,9,17,33 excess_ok=5
