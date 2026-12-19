#!/usr/bin/env python3
"""PHY-0048 harness — Truncation Levels and Spacetime B, Appendix A machine check one.

Finite-capacity threshold arithmetic: for capacity C bits, the first
indistinguishable level n* satisfies 2^n* > 2^C and is minimal, so n* = C + 1;
the state-number excess 2^n* - 2^C = 2^C.  Registered values for
C in {2,4,8,16,32}: n* = 3,5,9,17,33 and excess = 4,16,256,65536,4294967296.
"""
import argparse

C_VALUES = [2, 4, 8, 16, 32]
NSTAR = [3, 5, 9, 17, 33]
EXCESS = [4, 16, 256, 65536, 4294967296]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pinned-env', default='v01')
    ap.parse_args()
    nstar, excess = [], []
    for C in C_VALUES:
        capacity = 1 << C
        n = 0
        while (1 << n) <= capacity:
            n += 1
        nstar.append(n)
        excess.append((1 << n) - capacity)
    assert nstar == NSTAR, nstar
    assert excess == EXCESS, excess
    print('OK trunc-b-mc1 cases=%d nstar=%s excess_ok=%d'
          % (len(C_VALUES), ','.join(map(str, nstar)), len(EXCESS)))


if __name__ == '__main__':
    main()