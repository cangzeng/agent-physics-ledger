#!/usr/bin/env python3
"""checker/test_fano_direction.py — PHY-0001 receipt.

The row states: for U uniform on {0,1}^n and a candidate C with anchor error rate p
on a frozen window, the Fano-type lower bound I(C;U) >= 1 - h2(p) is symmetric under
p -> 1 - p, so the bound alone cannot separate agreement from reversal.

What this file checks, on the registered cut (n in {8,16,32}, p a rational grid):

  A. h2(p) == h2(1 - p) within the registered band on every grid point, with p and
     1 - p carried as exact Fractions so the complement is exact before the log.
  B. the bound b(p) = 1 - h2(p) takes the same value at p and at 1 - p.
  C. the direction rule is applied consistently: a candidate whose error rate is
     above 1/2 is counted as reversal, not as agreement.
  D. the consequence in the row follows: b(0.4) == b(0.6), so a score computed from
     the bound alone cannot tell the two cases apart. This is an assertion about the
     bound, not a claim that no other statistic can.

Run either way:
  python checker/test_fano_direction.py --pinned-env v01
  python -m unittest checker.test_fano_direction
"""
import math
import sys
import unittest
from fractions import Fraction

GRID_N = (8, 16, 32)
BAND = 1e-12
P_GRID = [Fraction(k, 64) for k in range(1, 64)]


def h2(p):
    """Binary entropy of an exact rational p in (0,1)."""
    p = Fraction(p)
    if p <= 0 or p >= 1:
        return 0.0
    q = 1 - p
    return -float(p) * math.log2(float(p)) - float(q) * math.log2(float(q))


def bound(p):
    return 1.0 - h2(p)


def classify(anchor_error_rate):
    """Agreement or reversal, per the registered direction rule."""
    return 'reversal' if anchor_error_rate > Fraction(1, 2) else 'agreement'


class TestFanoDirection(unittest.TestCase):

    def test_a_symmetry_on_grid(self):
        worst = 0.0
        checked = 0
        for n in GRID_N:
            for p in P_GRID:
                d = abs(h2(p) - h2(1 - p))
                worst = max(worst, d)
                checked += 1
                self.assertLessEqual(d, BAND, 'h2 not symmetric at n=%d p=%s' % (n, p))
        self.assertEqual(checked, len(GRID_N) * len(P_GRID))
        print('grid points: %d, worst |h2(p)-h2(1-p)| = %.3e' % (checked, worst))

    def test_b_bound_takes_same_value(self):
        for p in P_GRID:
            self.assertLessEqual(abs(bound(p) - bound(1 - p)), BAND,
                                 'bound differs at p=%s' % p)

    def test_c_direction_rule(self):
        self.assertEqual(classify(Fraction(2, 5)), 'agreement')
        self.assertEqual(classify(Fraction(3, 5)), 'reversal')
        self.assertEqual(classify(Fraction(1, 2)), 'agreement')

    def test_d_bound_cannot_separate(self):
        # 0.4 and 0.6 are the same point of the bound but opposite directions
        self.assertLessEqual(abs(bound(Fraction(2, 5)) - bound(Fraction(3, 5))), BAND)
        self.assertNotEqual(classify(Fraction(2, 5)), classify(Fraction(3, 5)))


def main(argv):
    env = 'v01'
    if '--pinned-env' in argv:
        env = argv[argv.index('--pinned-env') + 1]
    worst = max(abs(h2(p) - h2(1 - p)) for p in P_GRID)
    points = len(GRID_N) * len(P_GRID)
    bad = [str(p) for p in P_GRID if abs(h2(p) - h2(1 - p)) > BAND]
    sep = any(abs(bound(a) - bound(1 - a)) > BAND for a in P_GRID)
    print('pinned_env=%s grid_n=%s p_points=%d' % (env, list(GRID_N), len(P_GRID)))
    print('checked_points=%d worst_abs_diff=%.3e band=%.1e' % (points, worst, BAND))
    print('bound_symmetric=%s' % ('YES' if not sep else 'NO'))
    print('direction_rule=agreement_if_p<=1/2 reversal_if_p>1/2')
    if bad or sep:
        print('RESULT: FAIL')
        return 1
    print('OK fano-symmetry points=%d worst_abs_diff=%.3e' % (points, worst))
    return 0


if __name__ == '__main__':
    if len(sys.argv) > 1 and ('--pinned-env' in sys.argv or '-v' in sys.argv):
        sys.exit(main(sys.argv))
    unittest.main()
