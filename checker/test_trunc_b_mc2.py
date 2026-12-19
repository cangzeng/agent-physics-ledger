#!/usr/bin/env python3
"""PHY-0049 harness — Truncation Levels and Spacetime B, Appendix A machine check two.

Area-type capacity upper bound vs volume: for a sphere of radius R the bound is
pi*R^2 and the volume (4/3)*pi*R^3, so the density ratio is 3/(4R).  Registered
readings at R in {1,10,100,1000}: capacity 3.14, 314.16, 31415.93, 3141592.65 and
density 0.750000, 0.075000, 0.007500, 0.000750.
"""
import argparse
import math

R_VALUES = [1, 10, 100, 1000]
CAP_2DP = [3.14, 314.16, 31415.93, 3141592.65]
DENSITY_6DP = [0.750000, 0.075000, 0.007500, 0.000750]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pinned-env', default='v01')
    ap.parse_args()
    caps, dens = [], []
    for R in R_VALUES:
        cap = math.pi * R * R
        vol = (4.0 / 3.0) * math.pi * R ** 3
        caps.append(round(cap, 2))
        dens.append(round(cap / vol, 6))
    assert caps == CAP_2DP, caps
    assert dens == DENSITY_6DP, dens
    assert all(dens[i] > dens[i + 1] for i in range(len(dens) - 1))
    print('OK trunc-b-mc2 scales=%d cap=%s density_ok=%d'
          % (len(R_VALUES), ','.join('%.2f' % x for x in caps), len(dens)))


if __name__ == '__main__':
    main()