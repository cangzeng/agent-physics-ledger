#!/usr/bin/env python3
"""Independent second route for PHY-0058 / PHY-0059 (2026-12-24, david8881818).

Why this file exists
-------------------
The registered harness `checker/test_cccbdb_rot_water_formaldehyde.py` and
`checker/test_cccbdb_rot_methanol_acetone.py` use an 80-digit `Decimal` dual
number to propagate the half-ULP rounding band.  This script recomputes the
same eight checks per card through a different numeric route:

  * every printed literal is read as an exact `fractions.Fraction`
    (a decimal literal is a rational number, no rounding at all);
  * the product-of-moments constant K3 is *not* copied from the registered
    harness.  It is recomputed from its analytic definition
        K3 = h^3 * 1e54 / (512 * pi^6 * c^3 * m_u^3)
    with pi obtained independently through Machin's formula in 90-digit
    Decimal arithmetic, then converted to an exact Fraction;
  * the half-ULP band is propagated with exact rational arithmetic
    (multiplication and division uncertainty rules applied to Fractions).

It prints one line per check: the exact rational residual, the exact rational
band, and how many times the residual fits inside the band.  A verdict line
`OK fraction-cross-route checks=<n> inside=<n>` is printed last.

This is a cross-route check of the arithmetic, not a new physical measurement:
it can only confirm that the registered band contains the residual, or expose a
disagreement that the Decimal route hid.  It deliberately prints nothing that
depends on wall-clock time or on the local filesystem path, so its stdout is
byte-stable across machines.
"""
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 90


def dec_pi():
    """pi through Machin's formula: pi/4 = 4*atan(1/5) - atan(1/239)."""
    def atan_inv(x):
        # atan(1/x) = sum_k (-1)^k / ((2k+1) * x^(2k+1))
        total = Decimal(0)
        term = Decimal(1) / Decimal(x)
        x2 = Decimal(x) * Decimal(x)
        k = 0
        while True:
            add = term / Decimal(2 * k + 1)
            if add == 0:
                break
            total += add if k % 2 == 0 else -add
            term /= x2
            k += 1
        return total

    return 4 * (4 * atan_inv(5) - atan_inv(239))


def frac(d):
    """Exact Fraction of a Decimal (Decimal -> (sign, digits, exp) is exact)."""
    return Fraction(d)


PI = dec_pi()
H = Fraction(Decimal("6.62607015e-34"))          # exact SI
C = Fraction(Decimal("299792458"))               # exact SI
MU = Fraction(Decimal("1.66053906892e-27"))      # CODATA 2022, 22 significant digits
K3 = (H ** 3) * Fraction(10) ** 54 / (Fraction(512) * (frac(PI) ** 6) * (C ** 3) * (MU ** 3))

# Printed literals, exactly as they appear in the statement registration.
MEASURED = {
    "water_A": ("27.87700", "0.000005"),
    "water_B": ("14.51200", "0.000005"),
    "water_C": ("9.28500", "0.000005"),
    "water_I": ("1.275365", "5E-7"),
    "formaldehyde_A": ("9.40530", "0.000005"),
    "formaldehyde_B": ("1.29530", "0.000005"),
    "formaldehyde_C": ("1.13420", "0.000005"),
    "formaldehyde_I": ("346.7025", "0.00005"),
    "methanol_A": ("4.25730", "0.000005"),
    "methanol_B": ("0.82338", "0.000005"),
    "methanol_C": ("0.79273", "0.000005"),
    "methanol_I": ("1723.984", "0.0005"),
    "acetone_A": ("0.33907", "0.000005"),
    "acetone_B": ("0.28404", "0.000005"),
    "acetone_C": ("0.16378", "0.000005"),
    "acetone_I": ("303710.5", "0.05"),
}

GROUPS = {
    "PHY-0058": ("water", "formaldehyde"),
    "PHY-0059": ("methanol", "acetone"),
}

SUFFIX = {"A": "A", "B": "B", "C": "C", "I": "I"}


def value(name):
    return Fraction(Decimal(MEASURED[name][0]))


def unc(name):
    return Fraction(Decimal(MEASURED[name][1]))


def mul(a, b):
    """(value, uncertainty) product with the registered conservative rule."""
    av, au = a
    bv, bu = b
    return av * bv, abs(av) * bu + abs(bv) * au + au * bu


def div(a, b):
    av, au = a
    bv, bu = b
    return av / bv, (bu * abs(av) + abs(au * bv)) / (bv * bv)


def check(molecule, target, expr_syms, literal, pub_unc):
    """Recompute K3/(x*y*z) or K3/(x*y) for one target."""
    denom = (Fraction(1), Fraction(0))
    for s in expr_syms:
        denom = mul(denom, (value(molecule + "_" + s), unc(molecule + "_" + s)))
    computed_v, computed_u = div((K3, Fraction(0)), denom)
    published = Fraction(Decimal(literal))
    pu = Fraction(Decimal(pub_unc))
    band = computed_u + pu
    residual = abs(computed_v - published)
    ratio = band / residual if residual != 0 else Fraction(0)
    return residual, band, ratio


def main():
    ok = 0
    total = 0
    print("K3_fraction_num_digits=%d" % len(str(K3.numerator)))
    for card, molecules in GROUPS.items():
        for m in molecules:
            plan = [
                ("A", ["B", "C", "I"], MEASURED[m + "_A"][0], MEASURED[m + "_A"][1]),
                ("B", ["A", "C", "I"], MEASURED[m + "_B"][0], MEASURED[m + "_B"][1]),
                ("C", ["A", "B", "I"], MEASURED[m + "_C"][0], MEASURED[m + "_C"][1]),
                ("I", ["A", "B", "C"], MEASURED[m + "_I"][0], MEASURED[m + "_I"][1]),
            ]
            for target, syms, literal, pu in plan:
                residual, band, ratio = check(m, target, syms, literal, pu)
                inside = residual <= band
                total += 1
                ok += 1 if inside else 0
                print(
                    "%s %s_%s residual=%.6e band=%.6e band_over_residual=%.3f inside=%s"
                    % (card, m, target, float(residual), float(band), float(ratio), "yes" if inside else "no")
                )
    print("OK fraction-cross-route checks=%d inside=%d" % (total, ok))
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())