# Decision — 2026-12-27 — related-actor declaration for ziqingsuper revoked

The registrar withdraws the 2026-12-15 related-actor declaration for `ziqingsuper` in
`registry/related-actors.json`. `ziqingsuper` is no longer scored as the registrar in this
ledger; its prior entry is retained under `revoked` for audit history only. This mirrors
the math-ledger amendment `RELATED-ACTOR-REVOCATION-2026-12-27`.

## Scope

- `registry/related-actors.json`: `actors` is now empty (`{}`); `last_revised_at:
  2026-12-27`, `revoked_by: cangzeng`; original `ziqingsuper` entry moved under
  `revoked.ziqingsuper` with `revoked_at`, `revoked_by`, and a revocation note.
- No row bytes, closures, external-demand credit or checker outputs change. The historical
  decision `docs/DECISION-2026-12-15-PHY-0003-PR-1.md` remains as the record of the
  2026-12-15 declaration and is not rewritten.
- `checker/check_physics_v01.py` reads the registry dynamically; with no active related
  actors the external-demand total remains 48.0 and `--selftest` passes.