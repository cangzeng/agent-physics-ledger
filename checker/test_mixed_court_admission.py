#!/usr/bin/env python3
"""checker/test_mixed_court_admission.py — PHY-0002 receipt.

Row states: a claim is admit-able to the mixed court iff its satisfaction
condition was fixed before the observation window opened and the referred object
was frozen within that window (Judgment 0 section 6 second point). On the frozen
finite grid this predicate is machine-decidable.

What this file checks, on the registered 64-instance fixture
(checker/mixed_court_grid_v01.json):

  A. every instance carries both condition_time and window_open; an instance
     missing either is excluded from the grid, not admitted by default.
  B. the admission predicate is admit iff condition_time < window_open.
  C. the predicate output equals the registered label on every instance; the
     counts of false accept (refuse admitted) and false reject (admit refused)
     are both zero.
  D. the fixture's frozen-input hash matches the row's input_bytes declaration.

Run either way:
  python checker/test_mixed_court_admission.py --pinned-env v01
  python -m unittest checker.test_mixed_court_admission
"""
import hashlib
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURE = os.path.join(HERE, "mixed_court_grid_v01.json")
EXPECTED_INPUT_BYTES = "sha256:71935b23b14afb47c80d35a91ca10432b6b2ceedaab20672824fcbb9d73e77da"


def load_fixture():
    return json.load(open(FIXTURE, encoding="utf-8"))


def predicate(inst):
    """Admit iff condition fixed before the window opened and both present."""
    if not inst.get("condition_time") or not inst.get("window_open"):
        return False
    return inst["condition_time"] < inst["window_open"]


def fixture_hash(payload):
    core = {k: v for k, v in payload.items() if k != "input_bytes"}
    raw = json.dumps(core, ensure_ascii=False, sort_keys=True,
                     separators=(",", ":")).encode("utf-8")
    return "sha256:" + hashlib.sha256(raw).hexdigest()


class TestMixedCourtAdmission(unittest.TestCase):

    def test_a_fields_present(self):
        payload = load_fixture()
        for inst in payload["instances"]:
            self.assertTrue(inst.get("condition_time"), inst["id"])
            self.assertTrue(inst.get("window_open"), inst["id"])

    def test_b_predicate_matches_labels(self):
        payload = load_fixture()
        false_accept = false_reject = 0
        for inst in payload["instances"]:
            p = predicate(inst)
            if p and not inst["label"]:
                false_accept += 1
            if not p and inst["label"]:
                false_reject += 1
        self.assertEqual(false_accept, 0)
        self.assertEqual(false_reject, 0)

    def test_d_fixture_hash(self):
        payload = load_fixture()
        self.assertEqual(fixture_hash(payload), EXPECTED_INPUT_BYTES)


def main(argv):
    env = "v01"
    if "--pinned-env" in argv:
        env = argv[argv.index("--pinned-env") + 1]
    payload = load_fixture()
    insts = payload["instances"]
    false_accept = sum(1 for x in insts if predicate(x) and not x["label"])
    false_reject = sum(1 for x in insts if not predicate(x) and x["label"])
    hash_ok = fixture_hash(payload) == EXPECTED_INPUT_BYTES
    print("pinned_env=%s instances=%d" % (env, len(insts)))
    print("false_accept=%d false_reject=%d" % (false_accept, false_reject))
    print("fixture_hash_match=%s" % ("YES" if hash_ok else "NO"))
    if false_accept or false_reject or not hash_ok:
        print("RESULT: FAIL")
        return 1
    print("OK mixed-court-admission instances=%d false_accept=%d false_reject=%d"
          % (len(insts), false_accept, false_reject))
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and ("--pinned-env" in sys.argv or "-v" in sys.argv):
        sys.exit(main(sys.argv))
    unittest.main()
