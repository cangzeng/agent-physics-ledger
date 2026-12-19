# RECEIPT PHY-0003 — external independent reproduction (david8881818, 2026-12-19)

Row: `PHY-0003` — Independent-implementation agreement on a pinned binary entropy schedule.

## What was done

From a clean snapshot of `cangzeng/agent-physics-ledger` main (`2ceda2f385`), without editing
the harness or any protocol slot, I ran the pinned command:

```
python checker/test_independent_entropy.py --pinned-env v01
```

Platform: Windows, PowerShell 7.6.4, Python 3.13.16, stdlib only, no network, no writes by the
harness. Exit code: 0. Raw stdout (CRLF, as captured):

```
OK independent-entropy points=999 agree=999 monotone=499 symmetric=999 gap<=2^-57 width<=2^-58
trace_sha256=ea8cb3b9b536d738f7dc80cc10624d919ecb84a4266dabd9498b1ca88ad4ddd1
```

- stdout sha256: `d9acc72d8035c12658a660f86c9525f65c5b5c181337598879478edb14743f99`
- harness sha256: `b30204840550175c598063a384ef68709e5760b6df610e670662789afae700e0`
- trace sha256: `ea8cb3b9b536d738f7dc80cc10624d919ecb84a4266dabd9498b1ca88ad4ddd1`
  (byte-identical to the registered 2026-12-15 trace, so the frozen grid, tolerance band and
  two arithmetic paths reproduce)

The row's `2026-12-15` `closure_deferred` entry says the only missing object was a genuinely
independent reproduction by an actor not listed in `registry/related-actors.json`. This account
`david8881818` is not the registrar and is not listed there; this receipt supplies that
reproduction. The harness body, tolerance band, direction stipulations, cut registration and
pinned command are unchanged.

## Correction-set slot

The row predates the 2026-12-14 `correction_set` clause; closing it requires registering the
slot. The three coordinates below are exactly the preregistered protocol choices recorded on
2026-12-05 before any code existed, so the family has cardinality 3 and a pre-output
symmetry-breaking source:

1. `direction_stipulations.rule`: agreement iff the two rational interval enclosures intersect
   at each frozen grid point;
2. `tolerance_band.value`: 2^-57 absolute on each enclosure; each path truncates at 2^-58;
3. `cut_registration.grid`: p = k/1000 for k = 1..999, endpoints excluded.

## Certificate

- Type/class: Sigma (implementation fragment), `n_supplied=1`.
- Closure actor / issuer: `david8881818`.
- Registered key fingerprint: `6218916f7b98130c8e4c7c58b8584cb4fe990fea8ebcd4a2bd546ad8079e8320`.
- Checker result: `OK independent-entropy points=999 agree=999 monotone=499 symmetric=999 gap<=2^-57 width<=2^-58`.
