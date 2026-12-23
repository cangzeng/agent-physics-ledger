# Receipt — PHY-0052 external closure (2026-12-23)

External independent closure by GitHub account `david8881818` (ed25519 fingerprint `9dc5baf985a6873d21eda406fb25cbb1a0e8b34f4666e2d99a778144b8b1cf33`), not listed in `registry/related-actors.json`.

## Pinned run

```
python checker/test_nist_exact_quantum_electrical.py --pinned-env v01
```

Exit code 0. Verdict line:

```
OK nist-exact-quantum-electrical checks=12 exact_ok=4 prefix_ok=8
```

- stdout sha256 (LF-normalized): `17f483189cb50f14c289205aadf8ad9cb2d89cc941b3e4d39b24ac004d943fad` (raw Windows bytes `3ee671a8104fcbfe7c083443ed06d1527b830c65e9dfb6457d702db23c74589b`)
- checker sha256: `74596b2e9723b37a1318f08ca55bdb3c99e6ba5b1484c5e052a6ee7461003faf`
- Environment: Python 3.13 on Windows; stdlib `decimal` only; no network; two local replays exit 0 with byte-identical stdout and verdict line.
- Independent replay on the frozen NIST CODATA 2022 complete listing snapshot (`sha256 77fb90e66c40db3e6eb16630bc9c88e4c7c8beddbe5e71be406f2f26e3f67e67`) recomputes all 12 registered quantum/electrical rows: 4 exact literals agree exactly and 8 truncation-prefix literals satisfy the registered one-printed-digit band at 80-digit Decimal precision; `exact_ok=4`, `prefix_ok=8`, `checks=12`. The correction_set and tolerance band remain registered and unchanged.

Unedited stdout:

```
OK nist-exact-quantum-electrical checks=12 exact_ok=4 prefix_ok=8
```
