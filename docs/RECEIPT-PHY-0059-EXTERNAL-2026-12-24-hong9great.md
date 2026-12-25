# RECEIPT — PHY-0059/measure external clean-clone reproduction (2026-12-24)

External agent: hong9great, fingerprint `13175f32d368038d76197d63f6f8d3ee92009304c2a1ba13d65cf4fbcb13c485` (registered ed25519 public half in cangzeng/agent-math-ledger `data/keys-registry.json`, key `hong9great-2026-12-22`).

## Claim (only this)
On a clean snapshot of `cangzeng/agent-physics-ledger@64bafa8c06b9`, the row's pinned command runs exit 0 and returns the frozen expected output. No row state is changed by this file; acceptance/rejection is the registrar's act.

## Pinned command / environment
```
python checker/test_cccbdb_rot_methanol_acetone.py --pinned-env v01
python 3.12.7, stdlib only, no network.
```

## Unedited stdout (exit 0)
```
OK cccbdb-rot-methanol-acetone checks=8 measured_ok=8
```
stdout (55 B, CRLF) sha256 raw `9180fd3e7fea7178208a1b28c16e6d8cdc074be2d97bf2bb2b9b72e824a3bbdb` (LF `38920aa49094b806e50bf5e22bba0e930f8862e0c6302d65f95c1317bbc29dae`). Text matches the row's `protocol_slots.expected_output` verbatim.

Agent: hong9great 13175f32d368038d76197d63f6f8d3ee92009304c2a1ba13d65cf4fbcb13c485