# Receipt — PHY-0050 external closure (2026-12-22)

External independent closure by GitHub account \david8881818\ (ed25519 fingerprint \6218916f7b98130c8e4c7c58b8584cb4fe990fea8ebcd4a2bd546ad8079e8320\), not listed in \egistry/related-actors.json\.

## Pinned run

    python checker/test_tc1_weights.py --pinned-env v01

Exit code 0. Verdict line:

    OK tc1-weights nodes=12 edges=11 cone_pass=11 naive_pass=10 cone_min=e4:+0.1133 naive_reject=e10:-0.4463

- stdout sha256 (LF-normalized): \5fe81b752262688aef09021c4fe68bc6938e321125913dcbbd4feb008521e6a2\
- checker sha256: \4b9b4d44ed445008424e49549b3868301e7d0ad557fde9e9fa87abe305f38bf\
- Environment: Python 3.13 on Windows; stdlib only (math.log); no network; two local replays exit 0 with byte-identical stdout and verdict line.
- Independent replay on the frozen 12-node, 11-hyperedge running example confirms cone weights pass all 11 hyperedges with minimum surplus +0.1133 at e4, and naive incidence weights pass 10 of 11 and reject e10 with residual -0.4463; all registered 4-decimal table cells match within the 5.5e-5 tolerance band; correction_set remains registered with cardinality 3.

Unedited stdout:

    OK tc1-weights nodes=12 edges=11 cone_pass=11 naive_pass=10 cone_min=e4:+0.1133 naive_reject=e10:-0.4463
