#!/usr/bin/env python3
"""PHY-0051 harness — Theoretical Cartography 1, Appendix A.4/A.5 readings.

Closure-size distribution over all 4096 subsets of the 12 nodes:
[1, 7, 23, 55, 106, 170, 262, 336, 448, 512, 640, 512, 1024].
Global ledger two-path identity: sum_e re = 9.5582 equals
sum_v w(v)(m_v - p_v) + eta * sum_e |X_e| = -0.8390 + 10.3972 (error < 1e-9).
Hyperedge-filled complex: n0=12, n1=19, n2=4, rank d1=11, rank d2=4, beta1=4;
flag complex adds 2 two-simplices (n2=6, rank d2=6), beta1=2.
"""
import argparse
import itertools
import math
from collections import Counter

NODES = ['I', 'C', 'a1', 'a2', 'a3', 'b1', 'b2', 'b3', 'c1', 'c2', 'd1', 'd2']
EDGES = [
    ('e1', ('I', 'C'), 'a1'), ('e2', ('a1',), 'a2'), ('e3', ('a1',), 'a3'),
    ('e4', ('a2', 'a3'), 'b1'), ('e5', ('b1',), 'b2'), ('e6', ('b1',), 'b3'),
    ('e7', ('I',), 'c1'), ('e8', ('c1',), 'c2'), ('e9', ('b2', 'c2'), 'd1'),
    ('e10', ('a3', 'c1'), 'd1'), ('e11', ('C',), 'd2'),
]
SIZES = [1, 7, 23, 55, 106, 170, 262, 336, 448, 512, 640, 512, 1024]


def closure(S):
    S = set(S)
    changed = True
    while changed:
        changed = False
        for _, ps, c in EDGES:
            if c not in S and set(ps) <= S:
                S.add(c)
                changed = True
    return S


def rank_gf2(rows, ncols):
    rows = [r for r in rows if r]
    r = 0
    for col in range(ncols):
        piv = next((i for i in range(r, len(rows)) if (rows[i] >> col) & 1), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> col) & 1):
                rows[i] ^= rows[r]
        r += 1
    return r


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pinned-env', default='v01')
    ap.parse_args()
    cnt = Counter()
    for k in range(len(NODES) + 1):
        for comb in itertools.combinations(NODES, k):
            cnt[len(closure(comb))] += 1
    sizes = [cnt[i] for i in range(len(NODES) + 1)]
    assert sizes == SIZES, sizes
    assert sum(sizes) == 4096
    assert len(closure(['I', 'C'])) == 12
    assert len(closure(['a1'])) == 6
    assert len(closure(['c1'])) == 2

    # Global ledger two-path identity
    eta = math.log(2)
    w = {v: math.log(len(cone(v)) + 1) for v in NODES}
    out_count = {v: 0 for v in NODES}
    in_count = {v: 0 for v in NODES}
    for _, ps, c in EDGES:
        for x in ps:
            out_count[x] += 1
        in_count[c] += 1
    left = sum(w[c] - sum(w[x] for x in ps) + eta * len(ps) for _, ps, c in EDGES)
    right = (sum(w[v] * (in_count[v] - out_count[v]) for v in NODES)
             + eta * sum(len(ps) for _, ps, _ in EDGES))
    assert abs(left - right) < 1e-9
    assert abs(left - 9.5582) < 5.5e-5

    # Hyperedge-filled complex and flag complex
    E = set()
    tris = []
    for _, ps, c in EDGES:
        vs = list(ps) + [c]
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                E.add(tuple(sorted((vs[i], vs[j]))))
        if len(ps) == 2:
            tris.append(tuple(sorted(vs)))
    E = sorted(E)
    assert len(E) == 19 and len(tris) == 4
    d1 = []
    for v in NODES:
        row = 0
        for j, (a, b) in enumerate(E):
            if v == a or v == b:
                row |= 1 << j
        d1.append(row)
    r1 = rank_gf2(d1, len(E))
    d2 = []
    for (a, b) in E:
        row = 0
        for j, t in enumerate(tris):
            if a in t and b in t:
                row |= 1 << j
        d2.append(row)
    r2 = rank_gf2(d2, len(tris))
    beta1 = len(E) - r1 - r2
    assert (r1, r2, beta1) == (11, 4, 4), (r1, r2, beta1)

    tris_flag = []
    for t in itertools.combinations(NODES, 3):
        a, b, c = t
        if (tuple(sorted((a, b))) in E and tuple(sorted((a, c))) in E
                and tuple(sorted((b, c))) in E):
            tris_flag.append(tuple(sorted(t)))
    assert len(tris_flag) == 6
    d2f = []
    for (a, b) in E:
        row = 0
        for j, t in enumerate(tris_flag):
            if a in t and b in t:
                row |= 1 << j
        d2f.append(row)
    r2f = rank_gf2(d2f, len(tris_flag))
    beta1_flag = len(E) - r1 - r2f
    assert (r2f, beta1_flag) == (6, 2), (r2f, beta1_flag)
    print('OK tc1-closure subsets=%d sizes=%s ledger=%.4f beta1=%d flag_beta1=%d'
          % (sum(sizes), ','.join(map(str, sizes)), left, beta1, beta1_flag))


if __name__ == '__main__':
    main()