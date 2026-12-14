#!/usr/bin/env python3
"""Verify the 107-loop Hepp collision. Python 3.10+, no third-party modules.
Default: recompute every bound by exact subset DP. --quick trusts the bound table.
--write DIR also writes both completions and their decompletions as edge lists.
The analytic nonsquare argument is separate from this combinatorial check.
"""
import argparse
from fractions import Fraction
from itertools import combinations
from math import lcm, prod
from pathlib import Path

# (loops, census number): (signed multiplicity before doubling, H/2, completion)
# Each two-hex-digit token is an edge. Sources: Panzer and Schnetz, arXiv:1603.04289
# ancillary Periods, and Panzer's Oxford HeppBoundsPhi4.txt. Graph (7,9) is used once.
DATA = {
    (3, 1): (-1, "42", "12 13 14 15 23 24 25 34 35 45"),
    (4, 1): ( 2, "286", "12 13 14 15 23 24 26 35 36 45 46 56"),
    (7, 10): (-1, "55432", "12 13 14 15 23 26 28 37 39 45 46 47 58 59 67 68 79 89"),
    (7, 9): ( 1, "49284", "12 13 14 15 23 26 28 37 39 45 46 47 58 59 68 69 78 79"),
    (8, 1): ( 1, "2145284/3", "12 13 14 15 23 24 26 35 37 46 48 57 59 68 6A 79 7A 89 8A 9A"),
    (9, 122): (-1, "1870794", "12 13 14 15 23 24 26 37 38 4A 4B 56 57 59 68 69 78 7A 8B 9A 9B AB"),
    (9, 127): (-1, "19193020/9", "12 13 14 15 23 24 26 37 3A 49 4B 56 57 58 68 69 78 7A 8B 9A 9B AB"),
    (9, 183): ( 1, "3802538/3", "12 13 14 1A 23 25 26 37 3B 45 46 47 58 59 68 69 78 7A 8B 9A 9B AB"),
    (10, 341): (-1, "13075992", "12 13 14 15 23 24 26 35 37 48 4A 5B 5C 67 68 69 79 7A 89 8B 9C AB AC BC"),
    (10, 861): ( 1, "10417112", "12 13 14 15 23 24 28 36 39 47 4A 56 57 5B 68 69 78 7A 8C 9B 9C AB AC BC"),
    (11, 5666): (-1, "1440492640/27", "12 13 14 15 23 24 28 36 37 49 4C 56 57 5A 68 69 7B 7D 8A 8B 9C 9D AB AC BD CD"),
    (11, 6119): (-1, "48072294", "12 13 14 15 23 24 28 36 39 47 4A 56 57 5B 68 6C 79 7B 8A 8D 9A 9C AD BC BD CD"),
    (11, 6276): ( 1, "56577360", "12 13 14 15 23 24 2A 36 38 47 4C 56 57 59 68 69 7B 7D 8A 8B 9C 9D AB AC BD CD"),
    (11, 8615): ( 1, "32111640", "12 13 14 1A 23 25 28 36 39 45 46 4D 57 5C 67 6B 78 79 8A 8B 9A 9C AD BC BD CD"),
}
SPECIAL = (7, 9)
def edge(a, b):
    return (min(a, b), max(a, b))

def graph(i):
    return {tuple(int(c, 16) for c in token) for token in DATA[i][2].split()}

def vertices(E):
    return sorted({x for e in E for x in e})

def regular(E, n):
    assert vertices(E) == list(range(1, n + 1))
    assert all(u < v for u, v in E)
    assert all(sum(x in e for e in E) == 4 for x in vertices(E))

def check_block(i):
    E = graph(i)
    n = i[0] + 2
    regular(E, n)
    for size in range(2, n//2+1):
        for part in combinations(range(1, n+1), size):
            assert sum((x in part) != (y in part) for x,y in E) >= 6, (i, part)
    assert set(combinations((1, 2, 3), 2)) <= E
    assert any(set(combinations(t, 2)) <= E and len(set(t) & {1,2,3}) <= 1
               for t in combinations(vertices(E), 3))

def hepp(i):
    # Decomplete at 1. For each subset S compute omega(S)=2 rank(S)-|S|
    # by a depth-first traversal with a rollback forest.
    edges = sorted(e for e in graph(i) if 1 not in e)
    n = len(edges)
    assert n == 2*i[0]
    full = (1 << n) - 1
    omega = bytearray(full+1)
    parent = list(range(i[0]+3))
    def visit(mask, start, w):
        for j in range(start, n):
            a,b = edges[j]
            while a != parent[a]:
                a = parent[a]
            while b != parent[b]:
                b = parent[b]
            m = mask | (1 << j)
            v = w + (1 if a != b else -1)
            assert (v > 0 if m != full else v == 0)
            omega[m] = v
            parent[a] = b
            if j+1 < n:
                visit(m, j+1, v)
            parent[a] = a
    visit(0, 0, 0)
    # D[k] below is a common scaling per step, since omega <= min(k,n-k).
    scales = [lcm(*range(1, min(k, n-k)+1)) for k in range(n+1)]
    dp = [0]*(full+1)
    dp[0] = 1
    for m in range(1, full):
        z = 0
        bits = m
        while bits:
            bit = bits & -bits
            z += dp[m ^ bit]
            bits ^= bit
        dp[m] = z * (scales[m.bit_count()] // omega[m])
    return Fraction(sum(dp[full ^ (1<<j)] for j in range(n)), prod(scales))

def chain(indices):
    # Lexicographically first surviving triangle in the accumulated graph.
    E = graph(indices[0])
    for i in indices[1:]:
        F = graph(i)
        tri = next(t for t in combinations(vertices(E),3) if set(combinations(t,2)) <= E)
        mapping = dict(zip((1, 2, 3), tri))
        n = max(vertices(E))
        mapping.update({x: n+x-3 for x in vertices(F) if x>3})
        mapped = {edge(mapping[x], mapping[y]) for x,y in F}
        common = set(combinations(tri,2))
        assert E & mapped == common
        E = E ^ mapped
        regular(E, n+i[0]-1)
    regular(E, 109)
    return E

def verify_whole(E):
    # A side of size >= 2 with no internal edge has cut size >= 8.
    # Thus a bad nontrivial cut separates two vertex-disjoint edges.
    # For each such pair, certify six units of flow between their endpoints.
    n = max(vertices(E)) + 1
    nbr = [[] for _ in range(n)]
    for u,v in sorted(E):
        nbr[u].append(v)
        nbr[v].append(u)
    tested = 0
    for (a,b),(c,d) in combinations(sorted(E),2):
        if a in (c,d) or b in (c,d):
            continue
        tested += 1
        residual = [row[:] for row in nbr]
        for _ in range(6):
            prev = [-1]*n
            prev[a] = prev[b] = 0
            queue = [a,b]
            for u in queue:
                for v in residual[u]:
                    if prev[v] < 0:
                        prev[v] = u
                        queue.append(v)
                if prev[c] >= 0 or prev[d] >= 0:
                    break
            v = c if prev[c] >= 0 else d
            assert prev[v] >= 0, (a,b,c,d)
            while prev[v]:
                u = prev[v]
                residual[u].remove(v)
                residual[v].append(u)
                v = u
    print('Six units of flow certified for', tested, 'disjoint edge pairs.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true')
    parser.add_argument('--write', type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O. This checker uses assertions.")
    h = {}
    for i, (w, val, _) in DATA.items():
        check_block(i)
        h[i] = Fraction(val)
        if not args.quick:
            assert hepp(i) == 2*h[i], i
        print(i, 'H/2 =', h[i], 'tabulated' if args.quick else 'verified', flush=True)
    A = [i for i,(w,*_) in DATA.items() if w>0 and i!=SPECIAL for _ in range(w)]
    B = [i for i,(w,*_) in DATA.items() if w<0 for _ in range(-w)]
    bound = lambda seq: prod(h[i] for i in seq)
    assert h[SPECIAL] == 222**2 and bound(B) == 222*bound(A)
    print('A =', A)
    print('B =', B)
    X, Y = [SPECIAL]+A+A, B+B
    assert bound(X) == bound(Y)
    print('H(X) = H(Y) =', 2*bound(Y))
    for name, seq in [('X', X), ('Y', Y)]:
        E = chain(seq)
        verify_whole(E)
        F = {e for e in E if 1 not in e}
        assert len(F) == 214 and len(vertices(F)) == 108
        assert 1 + sum(i[0]-1 for i in seq) == 107
        if args.write:
            args.write.mkdir(exist_ok=True, parents=True)
            for suffix, edges in [('_completed',E), ('',F)]:
                path = args.write/(name+suffix+'.txt')
                path.write_text(''.join(f'{a} {b}\n' for a,b in sorted(edges)))
        print(name, len(seq), 'blocks, 107 loops, 214 edges')
    print('PASS (tabulated bounds, verified cuts and arithmetic)' if args.quick else 'PASS (all block bounds recomputed)')

if __name__ == '__main__':
    main()
