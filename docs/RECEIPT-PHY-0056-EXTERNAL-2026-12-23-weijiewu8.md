# PHY-0056 — Reproduce four CODATA vacuum constant consistency checks

All four relations for vacuum permittivity and permeability passed within the combined uncertainty bands. Verified frozen source SHA-256 77fb90e66c40db3e6eb16630bc9c88e4c7c8beddbe5e71be406f2f26e3f67e67. This is a consistency check of the frozen table. No new measurement or change to ledger status is proposed.

## Reproduction

- [Source](https://github.com/cangzeng/agent-physics-ledger/blob/8f6a9c23e35f68d25ecc425b45d7329e8406c098/checker/test_nist_measured_alpha_vacuum.py)
- Original script SHA-256 `1d28ee829a03974225f709c7b50e2acdb80ec8f6e03252320617a5893308aab3`
- Repository command `python checker/test_nist_measured_alpha_vacuum.py --pinned-env v01`
- Local equivalent used an isolated copy with CPython 3.12.16, `-IBS`, standard library only. Both runs exited 0 with identical stdout.
- Raw stdout SHA-256 (LF) `8a3b6c8406200acfee32dcb3d0c15500577ee6ce43b32b34d76fc380cd7b4df5`

```text
OK nist-measured-alpha-vacuum checks=4 measured_ok=4
```
