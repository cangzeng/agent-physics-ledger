#!/usr/bin/env python3
"""PHY-0050 harness — Theoretical Cartography 1, Appendix A.2/A.3 Tables 1-2.

12 nodes, 11 hyperedges; two weight schemes: cone Nv=|cone(v)|+1 and naive
Nv=2+incidences; w(v)=ln Nv, eta=ln 2.  Residual re = w(y) - sum w(x) + eta*|X|.
Registered readings: cone passes 11/11 (min +0.1133 at e4); naive passes 10/11,
rejects e10 with -0.4463, with e4 and e9 on the zero boundary (0.0000).
"""
import argparse
import math

NODES = ['I', 'C', 'a1', 'a2', 'a3', 'b1', 'b2', 'b3', 'c1', 'c2', 'd1', 'd2']
EDGES = [
    ('e1', ('I', 'C'), 'a1'), ('e2', ('a1',), 'a2'), ('e3', ('a1',), 'a3'),
    ('e4', ('a2', 'a3'), 'b1'), ('e5', ('b1',), 'b2'), ('e6', ('b1',), 'b3'),
    ('e7', ('I',), 'c1'), ('e8', ('c1',), 'c2'), ('e9', ('b2', 'c2'), 'd1'),
    ('e10', ('a3', 'c1'), 'd1'), ('e11', ('C',), 'd2'),
]
CONE_W4 = [0.6931, 0.6931, 1.3863, 1.6094, 1.6094, 1.9459,
           2.0794, 2.0794, 1.0986, 1.3863, 2.3979, 1.0986]
NAIVE_W4 = [1.3863, 1.3863, 1.6094, 1.3863, 1.6094, 1.6094,
            1.3863, 1.0986, 1.6094, 1.3863, 1.3863, 1.0986]


def cone(v):
    s = {v}
    changed = True
    while changed:
        changed = False
        for _, ps, c in EDGES:
            if c in s and not set(ps) <= s:
                s |= set(ps)
                changed = True
    return s


def weights(scheme):
    if scheme == 'cone':
        return {v: math.log(len(cone(v)) + 1) for v in NODES}
    inc = {v: 0 for v in NODES}
    for _, ps, c in EDGES:
        for x in ps:
            inc[x] += 1
        inc[c] += 1
    return {v: math.log(2 + inc[v]) for v in NODES}


def residuals(w):
    eta = math.log(2)
    return [(name, w[c] - sum(w[x] for x in ps) + eta * len(ps)) for name, ps, c in EDGES]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pinned-env', default='v01')
    ap.parse_args()
    wc = weights('cone')
    wn = weights('naive')
    for i, v in enumerate(NODES):
        assert abs(wc[v] - CONE_W4[i]) <= 5.5e-5, (v, wc[v], CONE_W4[i])
        assert abs(wn[v] - NAIVE_W4[i]) <= 5.5e-5, (v, wn[v], NAIVE_W4[i])
    rc = dict(residuals(wc))
    rn = dict(residuals(wn))
    cone_pass = sum(1 for x in rc.values() if x >= 0)
    naive_pass = sum(1 for x in rn.values() if x >= 0)
    assert cone_pass == 11 and naive_pass == 10
    cmin_name = min(rc, key=rc.get)
    assert cmin_name == 'e4' and abs(rc['e4'] - 0.1133) <= 5.5e-5
    nmax = min(rn, key=rn.get)
    assert nmax == 'e10' and abs(rn['e10'] - (-0.4463)) <= 5.5e-5
    assert abs(rn['e4']) <= 5.5e-5 and abs(rn['e9']) <= 5.5e-5
    print('OK tc1-weights nodes=%d edges=%d cone_pass=%d naive_pass=%d '
          'cone_min=%s:%+.4f naive_reject=%s:%+.4f'
          % (len(NODES), len(EDGES), cone_pass, naive_pass,
             cmin_name, rc[cmin_name], nmax, rn[nmax]))


if __name__ == '__main__':
    main()