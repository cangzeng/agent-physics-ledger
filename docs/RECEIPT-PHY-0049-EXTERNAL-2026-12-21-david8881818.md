# Receipt — PHY-0049 external closure (2026-12-21)

External independent closure by GitHub account `david8881818` (ed25519 fingerprint `6218916f7b98130c8e4c7c58b8584cb4fe990fea8ebcd4a2bd546ad8079e8320`), not listed in `registry/related-actors.json`.

## Pinned run

    python checker/test_trunc_b_mc2.py --pinned-env v01

Exit code 0. Verdict line:

    OK trunc-b-mc2 scales=4 cap=3.14,314.16,31415.93,3141592.65 density_ok=4

- stdout sha256: `5808fc6a286b7c478575bced0eec1da5e6eb5616d832950c4176e294f872a809`
- checker sha256: `b2b346e4078e74d52ad0b7913839ac6714628adb1c5f3bcb5635b5740cc212d3`
- Environment: Python 3.13.16 on Windows; stdlib only (math.pi); no network; local replay exit 0 and verdict line identical.
- Rounded arithmetic over the frozen finite grid R in {1,10,100,1000}; capacity readings 3.14, 314.16, 31415.93, 3141592.65 and densities 0.750000, 0.075000, 0.007500, 0.000750 match the registered table; density is strictly decreasing and bounded; correction_set remains registered with cardinality 3.

Unedited stdout:

    OK trunc-b-mc2 scales=4 cap=3.14,314.16,31415.93,3141592.65 density_ok=4
