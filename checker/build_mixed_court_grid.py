#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builder for the PHY-0002 frozen finite-grid fixture.

Judgment 0 section 6 second point: a claim is admit-able iff its satisfaction
condition was fixed before the observation window opened and the referred object
was frozen within that window. On the registered 64-instance finite grid the
admission predicate is machine-decidable:

    admit iff condition_time < window_open (both fields present)

The fixture is registrar-supplied and frozen before any observation; labels are
the registered ground truth, not a post-hoc reading. Deterministic: no RNG.

Output: checker/mixed_court_grid_v01.json
"""
import hashlib
import json
import os
from datetime import datetime, timedelta, timezone

TZ = timezone(timedelta(hours=8))
WINDOW_OPEN = datetime(2026, 12, 5, 12, 0, 0, tzinfo=TZ)
CONDITION_BASE = datetime(2026, 12, 5, 0, 0, 0, tzinfo=TZ)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "mixed_court_grid_v01.json")


def iso(dt):
    return dt.isoformat()


def main():
    instances = []
    # 32 admit: condition fixed before window opened
    for i in range(32):
        condition = CONDITION_BASE - timedelta(hours=i + 1)
        instances.append({
            "id": "MC-%03d" % (i + 1),
            "condition_time": iso(condition),
            "window_open": iso(WINDOW_OPEN),
            "label": True,
        })
    # 32 refuse: condition fixed after window opened
    for i in range(32):
        condition = WINDOW_OPEN + timedelta(hours=i + 1)
        instances.append({
            "id": "MC-%03d" % (33 + i),
            "condition_time": iso(condition),
            "window_open": iso(WINDOW_OPEN),
            "label": False,
        })
    payload = {
        "row_id": "PHY-0002",
        "fixture": "mixed-court admission predicate, 64 frozen instances v01",
        "frozen_window": "2026-12-05T00:00:00Z/2026-12-12T00:00:00Z",
        "predicate": "admit iff condition_time < window_open and both present",
        "instances": instances,
    }
    raw = json.dumps(payload, ensure_ascii=False, sort_keys=True,
                     separators=(",", ":")).encode("utf-8")
    payload["input_bytes"] = "sha256:" + hashlib.sha256(raw).hexdigest()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print("wrote", OUT)
    print("instances", len(instances), "admit", 32, "refuse", 32)
    print("input_bytes", payload["input_bytes"])


if __name__ == "__main__":
    main()
