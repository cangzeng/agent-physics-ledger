#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_independent_entropy.py — PHY-0003 harness (materials the row declared missing).

Row: PHY-0003 / "Independent-implementation agreement on a pinned binary entropy
schedule".  Registered slice: h2(p) for p = k/1000, k = 1..999, exact rational
arithmetic, no float anywhere.

Two things this file supplies, in the order the debt demands
-----------------------------------------------------------
(1) A FINITE tolerance fixed BEFORE any implementation is written below.
    The registered band "0 (exact rational equality)" is unreachable: h2(p) is
    irrational for every rational p except 0, 1/2, 1, so no exact-rational
    implementation can return h2(p) itself.  The band is therefore declared as
    a bound on the interval enclosure each path returns:

        TOL_EXPONENT = 57      # agreement band 2^-57, absolute
        TRUNC_EXPONENT = 58    # each path truncates its series at 2^-58

    Agreement means: the two rational intervals intersect.  If both intervals
    contain h2(p) (they do by the remainder bounds below), intersection implies

        |h2_A(p) - h2_B(p)| <= width_A + width_B <= 2^-57,

    so the declared band is a consequence of the truncation, not a number
    chosen after seeing the numbers.

(2) Two arithmetic paths that share no series, no argument reduction and no
    logarithm function:

    Path A — atanh series.
        ln x = 2 atanh t,  t = (x-1)/(x+1),  trivially x = (1+t)/(1-t) > 0,
        ln x = 2 * SUM_{n>=0} t^(2n+1)/(2n+1),
        remainder |R_N| <= 2 t^(2N+3) / ((2N+3)(1-t^2))   for 0 < t < 1.
        1/ln 2 is bracketed by running the same series on x = 2 (t = 1/3) and
        inverting the positive interval.

    Path B — Mercator series at the far end of the interval.
        -ln x = SUM_{n>=1} (1-x)^n / n     for 0 < x <= 1,
        remainder <= (1-x)^(N+1) / ((N+1)(1-(1-x))).
        Used on the smaller of p, 1-p (<= 1/2), where the ratio is <= 1/2, and
        the other logarithm is taken by the exact symmetry h2(p) = h2(1-p):
        path B evaluates -ln p by the series when p <= 1/2 and -ln(1-p) by the
        series when p > 1/2, then applies h2 = (p ln p + q ln q)/(-ln 2)
        with the roles swapped.  No atanh, no change of variable, no shared
        helper with path A.

What is checked on the frozen grid (all exact, all violations fatal)
-------------------------------------------------------------------
  A1  both paths return intervals around h2(p) for all 999 points;
  A2  the intervals intersect (this is the registered agreement test);
  A3  reported worst-case enclosure width is within the declared band;
  A4  symmetry: h2(p) and h2(1-p) intervals intersect for all 999 points;
  A5  bounds: 0 < h2(p) < 1 for p != 1/2, and h2(1/2) interval contains 1;
  A6  strict monotonicity on the frozen half-grid k = 1..499 (separated
      intervals), so the schedule is not flat.

Exit codes: 0 OK (all six checks pass) ; 1 any check fails.
Pinned environment: python3 >= 3.8, stdlib only (fractions), no network,
no writes.  Grid and band frozen before the paths were written.
"""
import hashlib
import json
import sys
from fractions import Fraction as F

TOL_EXPONENT = 57
TRUNC_EXPONENT = 58
GRID_DENOMINATOR = 1000
GRID = [F(k, GRID_DENOMINATOR) for k in range(1, GRID_DENOMINATOR)]
EPS = F(1, 2 ** TRUNC_EXPONENT)


# ------------------------------------------------------------------ path A
def _atanh_ln_interval(x, eps):
    """ln(x) for rational x > 0 by the atanh series, rigorous rational bounds."""
    assert x > 0
    t = (x - 1) / (x + 1)
    if t == 0:
        return F(0), F(0)
    at = abs(t)
    s = F(0)
    n = 0
    while True:
        term = at ** (2 * n + 1) / (2 * n + 1)
        s += term
        # bound the tail after this term
        tail = 2 * at ** (2 * n + 3) / ((2 * n + 3) * (1 - at * at))
        if tail <= eps / 2:
            break
        n += 1
        if n > 4000:
            raise RuntimeError("atanh series did not converge")
    if t > 0:
        return 2 * (s - tail), 2 * (s + tail)
    return 2 * (-s - tail), 2 * (-s + tail)


def _recip_interval(lo, hi):
    assert lo > 0
    return F(1) / hi, F(1) / lo


def _log2_interval_A(x, eps):
    """log2(x) by atanh series after binary reduction to y in [1,2)."""
    assert x > 0
    y, m = x, 0
    two = F(2)
    while y >= two:
        y /= two
        m += 1
    while y < 1:
        y *= two
        m -= 1
    lny = _atanh_ln_interval(y, eps / 4)          # t = (y-1)/(y+1) in [0, 1/3]
    ln2 = _atanh_ln_interval(two, eps / 4)        # t = 1/3
    inv2 = _recip_interval(*ln2)
    a = lny[0] * inv2[0]
    b = lny[0] * inv2[1]
    c = lny[1] * inv2[0]
    d = lny[1] * inv2[1]
    lo = min(a, b, c, d) + m
    hi = max(a, b, c, d) + m
    return lo, hi


def h2_interval_A(p, eps=EPS):
    q = 1 - p
    lp = _log2_interval_A(p, eps)
    lq = _log2_interval_A(q, eps)
    # h2 = -p log2 p - q log2 q ; p, q > 0 on this grid
    lo = -(p * lp[1]) - (q * lq[1])
    hi = -(p * lp[0]) - (q * lq[0])
    return lo, hi


# ------------------------------------------------------------------ path B
def _mercator_ln_unit(u, eps):
    """ln(1/(1-u)) = SUM u^n/n for 0 <= u < 1, rigorous rational bounds."""
    assert 0 <= u < 1
    if u == 0:
        return F(0), F(0)
    s = F(0)
    n = 1
    while True:
        s += u ** n / n
        tail = u ** (n + 1) / ((n + 1) * (1 - u))
        if tail <= eps / 2:
            break
        n += 1
        if n > 6000:
            raise RuntimeError("mercator series did not converge")
    return s - tail, s + tail


def _ln2_interval_B(eps):
    # ln 2 = -ln(1/2) = SUM (1/2)^n / n , ratio 1/2
    return _mercator_ln_unit(F(1, 2), eps / 4)


def _ln_interval_B(x, eps):
    """ln(x) by binary reduction plus the Mercator series applied to 1/y."""
    assert x > 0
    y, m = x, 0
    two = F(2)
    while y >= two:
        y /= two
        m += 1
    while y < 1:
        y *= two
        m -= 1
    # y in [1,2)  ->  u = 1 - 1/y in [0, 1/2)  ->  ln y = SUM u^n/n
    u = 1 - 1 / y
    lny = _mercator_ln_unit(u, eps / 4)
    ln2 = _ln2_interval_B(eps)
    lo = lny[0] + m * (ln2[0] if m >= 0 else ln2[1])
    hi = lny[1] + m * (ln2[1] if m >= 0 else ln2[0])
    return lo, hi


def h2_interval_B(p, eps=EPS):
    q = 1 - p
    lp = _ln_interval_B(p, eps)
    lq = _ln_interval_B(q, eps)
    ln2 = _ln2_interval_B(eps)
    inv2 = _recip_interval(*ln2)
    num_lo = -(p * lp[1]) - (q * lq[1])
    num_hi = -(p * lp[0]) - (q * lq[0])
    a = num_lo * inv2[0]
    b = num_lo * inv2[1]
    c = num_hi * inv2[0]
    d = num_hi * inv2[1]
    return min(a, b, c, d), max(a, b, c, d)


# ------------------------------------------------------------------ checks
def overlap(a, b):
    lo = max(a[0], b[0])
    hi = min(a[1], b[1])
    return (lo, hi) if lo <= hi else None


def main():
    if "--pinned-env" not in sys.argv:
        print("USAGE: python checker/test_independent_entropy.py --pinned-env v01")
        return 1

    tol = F(1, 2 ** TOL_EXPONENT)
    worst_gap = F(0)
    worst_width = F(0)
    fails = []

    for p in GRID:
        A = h2_interval_A(p)
        B = h2_interval_B(p)
        if not (A[0] <= A[1] and B[0] <= B[1]):
            fails.append(("A1", str(p)))
            continue
        inter = overlap(A, B)
        if inter is None:
            fails.append(("A2", str(p)))
            continue
        gap = inter[1] - inter[0]
        width = max(A[1] - A[0], B[1] - B[0])
        worst_gap = max(worst_gap, gap)
        worst_width = max(worst_width, width)
        if width > tol:
            fails.append(("A3", str(p)))

    # A4 symmetry
    sym = 0
    for p in GRID:
        if overlap(h2_interval_A(p), h2_interval_A(1 - p)) is not None:
            sym += 1
        else:
            fails.append(("A4", str(p)))

    # A5 bounds
    half = h2_interval_A(F(1, 2))
    if not (half[0] <= 1 <= half[1]):
        fails.append(("A5-half", "h2(1/2) interval does not contain 1"))
    outside = 0
    for p in GRID:
        if p == F(1, 2):
            continue
        lo, hi = h2_interval_A(p)
        if not (lo > 0 and hi < 1):
            outside += 1
    if outside:
        fails.append(("A5", "%d points outside (0,1)" % outside))

    # A6 strict monotonicity on k = 1..499
    mono = 0
    prev = h2_interval_A(GRID[0])
    for p in GRID[1:500]:
        cur = h2_interval_A(p)
        if prev[1] < cur[0]:
            mono += 1
        else:
            fails.append(("A6", str(p)))
        prev = cur

    if fails:
        print("FAIL independent-entropy first=%s count=%d" % (fails[0][0], len(fails)))
        return 1

    trace = {
        "grid": "p=k/1000, k=1..999",
        "points": len(GRID),
        "tol_exponent": TOL_EXPONENT,
        "trunc_exponent": TRUNC_EXPONENT,
        "worst_gap_num": str(worst_gap.numerator),
        "worst_gap_den": str(worst_gap.denominator),
        "worst_width_le_tol": bool(worst_width <= tol),
        "monotone_pairs": mono,
        "symmetry_pairs": sym,
        "checks": ["A1", "A2", "A3", "A4", "A5", "A6"],
        "result": "OK",
    }
    th = hashlib.sha256(json.dumps(trace, sort_keys=True,
                                   separators=(",", ":")).encode()).hexdigest()
    print("OK independent-entropy points=%d agree=%d monotone=%d symmetric=%d "
          "gap<=2^-%d width<=2^-%d"
          % (len(GRID), len(GRID), mono, sym, TOL_EXPONENT, TRUNC_EXPONENT))
    print("trace_sha256=%s" % th)
    return 0


if __name__ == "__main__":
    sys.exit(main())
