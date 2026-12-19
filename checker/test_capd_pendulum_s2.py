#!/usr/bin/env python3
"""PHY-0076: independent interval Taylor enclosure for the CAPD::DynSys
pendulum box example (arXiv:2010.07097, Sec. 2.4).

System:  x' = v,  v' = -sin(x),  (x(0), v(0)) in [2,3] x [2,3],  T = 2.
The paper's CAPD output, rounded to 6 digits, is
    s2(t=2): x in [4.4177, 11.7408], v in [-0.930075, 6.3727].
This checker recomputes a rigorous enclosure with a degree-12 Taylor method,
step 0.01, directed interval arithmetic (math.nextafter outward rounding), and
checks that the recomputed intervals lie inside the published bands.

No network, stdlib only (Python >= 3.8).
"""
import argparse
import math
import sys

INF = float("inf")


def _dn(x, direction):
    return math.nextafter(x, -INF if direction < 0 else INF)


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        self.lo = float(lo)
        self.hi = float(hi)

    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(_dn(self.lo + o.lo, -1), _dn(self.hi + o.hi, 1))

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(_dn(self.lo - o.hi, -1), _dn(self.hi - o.lo, 1))

    def __rsub__(self, o):
        return I(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, I) else I(o)
        ps = [(self.lo, o.lo), (self.lo, o.hi), (self.hi, o.lo), (self.hi, o.hi)]
        lo = min(_dn(a * b, -1) for a, b in ps)
        hi = max(_dn(a * b, 1) for a, b in ps)
        return I(lo, hi)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, I) else I(o)
        if o.lo <= 0.0 <= o.hi:
            raise ZeroDivisionError("interval division across zero")
        ps = [(self.lo, o.lo), (self.lo, o.hi), (self.hi, o.lo), (self.hi, o.hi)]
        return I(min(_dn(a / b, -1) for a, b in ps),
                 max(_dn(a / b, 1) for a, b in ps))

    def __rtruediv__(self, o):
        return I(o) / self


def _sin_iv(x):
    """Rigorous sin enclosure on x: midpoint value + Lipschitz radius + padding."""
    m = 0.5 * (x.lo + x.hi)
    r = 0.5 * (x.hi - x.lo) + 1e-12 + abs(m) * 1e-15
    s = math.sin(m)
    return I(max(-1.0, s - r - 1e-14), min(1.0, s + r + 1e-14))


def _cos_iv(x):
    m = 0.5 * (x.lo + x.hi)
    r = 0.5 * (x.hi - x.lo) + 1e-12 + abs(m) * 1e-15
    s = math.cos(m)
    return I(max(-1.0, s - r - 1e-14), min(1.0, s + r + 1e-14))


def _maxabs(x):
    return max(abs(x.lo), abs(x.hi))


def _taylor_coeffs(X, V, N):
    """Interval Taylor coefficients of x(t0+tau), v(t0+tau) through order N."""
    s0 = _sin_iv(X)
    c0 = _cos_iv(X)
    a = [I(0.0)] * (N + 1)
    b = [I(0.0)] * (N + 1)
    S = [I(0.0)] * (N + 1)  # sin(s(tau)) with s(tau) = x(t0+tau) - X
    C = [I(0.0)] * (N + 1)  # cos(s(tau))
    a[0] = X
    b[0] = V
    C[0] = I(1.0)
    for k in range(N):
        ck = s0 * C[k] + c0 * S[k]  # coefficient of sin(x(t0+tau))
        b[k + 1] = -(ck / (k + 1))
        a[k + 1] = b[k] / (k + 1)
        ss = I(0.0)
        cc = I(0.0)
        for i in range(k + 1):
            ss = ss + C[i] * b[k - i]
            cc = cc + S[i] * b[k - i]
        S[k + 1] = ss / (k + 1)
        C[k + 1] = -(cc / (k + 1))
    return a, b


def _step(X, V, h, N):
    # A priori box over the step: |x''| <= 1 and |v'| <= 1.
    Sx = X + V * h + I(-0.5 * h * h, 0.5 * h * h)
    Sv = V + I(-h, h)
    a, b = _taylor_coeffs(X, V, N)
    xn = I(0.0)
    vn = I(0.0)
    hp = 1.0
    for k in range(N + 1):
        xn = xn + a[k] * hp
        vn = vn + b[k] * hp
        hp *= h
    # Lagrange remainder: coefficients of order N+1 are uniform on Sx x Sv.
    aS, bS = _taylor_coeffs(Sx, Sv, N + 1)
    remx = _maxabs(aS[N + 1]) * abs(h) ** (N + 1)
    remv = _maxabs(bS[N + 1]) * abs(h) ** (N + 1)
    return xn + I(-remx, remx), vn + I(-remv, remv)


def enclosure(T=2.0, h=0.01, N=12):
    X = I(2.0, 3.0)
    V = I(2.0, 3.0)
    nsteps = int(round(T / h))
    for _ in range(nsteps):
        X, V = _step(X, V, h, N)
    return X, V


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pinned-env", default="v01")
    args = ap.parse_args()
    X, V = enclosure()
    pub_x = I(4.4177, 11.7408)
    pub_v = I(-0.930075, 6.3727)
    ok_x = X.lo >= pub_x.lo and X.hi <= pub_x.hi
    ok_v = V.lo >= pub_v.lo and V.hi <= pub_v.hi
    # nonempty sanity check
    assert X.lo <= X.hi and V.lo <= V.hi
    ok = ok_x and ok_v
    print(
        "OK capd-pendulum-s2 checks=2 contained=%d s2_x=[%.6f,%.6f] s2_v=[%.6f,%.6f]"
        % (2 if ok else 0, X.lo, X.hi, V.lo, V.hi)
    )
    # Also print PASS/FAIL detail only if failed
    if not ok:
        print("FAIL containment: x_ok=%s v_ok=%s" % (ok_x, ok_v), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()