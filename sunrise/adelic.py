"""Finite checks for the audit of adelic tensor comparison (Python 3).
Only the standard library is used. The tests do not construct spectral points.
"""
from fractions import Fraction as Q
from itertools import product, permutations
from math import isqrt
from collections import defaultdict
from functools import reduce
from operator import xor

if not __debug__:
    raise RuntimeError("enable assertions for the audit checks")


def square():
    # Ratios at the target are bounded using 0 <= e*a_i - m_i < 1.
    # At a cut, wire log2 prices are literally zeros and ones.
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)]
    cuts = [(0,) + b for b in product(range(2), repeat=3) if any(b)]
    for e in range(1, 257):
        m = [e // 2] * 4 + [isqrt(e * e // 2)] * 2
        assert 2*m[4]**2 <= e*e < 2*(m[4]+1)**2
        assert 2*m[0] <= e < 2*(m[0]+1)
        assert len(edges) * (2 + Q(1, 2)) < 16
        for cut in cuts:
            gaps = [e*(cut[u] ^ cut[v]) - t for (u, v), t in zip(edges, m)]
            y = sum(Q(2)**d + Q(2)**(-d) for d in gaps)
            if e >= 8:
                assert max(map(abs, gaps)) >= 4 and y > 16
    print("Square comparison   256 rounding checks, all 7 cuts fail to separate at e = 8..256")


def parity(s, side):
    # Lattice boxes, one independent coordinate per label point.
    # The output port is the same kind at each check, for a given order.
    box = list(product(range(side), repeat=s))
    sites = defaultdict(dict)
    for i, o in enumerate(box):
        for j in range(s):
            y = tuple(u + (j == k) for k, u in enumerate(o))
            sites[y][j] = i
    ext = [(y, j) for y in sites for j in range(s) if j not in sites[y]]
    b = len(ext) - (len(sites) - len(box))
    assert b >= 0
    # Check bijectivity by binary matrix rank, not by generating all words.
    for order in permutations(range(s)):
        out = order[-1]
        incoming = [(y, j) for y, j in ext if j != out]
        assert len(incoming) == b
        g = [2*order.index(j) + 1 - s for j in range(s)]
        def height(y):
            return sum(a*h for a, h in zip(y, g))
        bits = {(y, j): 1 << i for i, (y, j) in enumerate(incoming)}
        inside = {}
        for y in sorted(sites, key=height, reverse=True):
            terms = [inside[sites[y][j]] if j in sites[y] else bits[y, j]
                     for j in range(s) if j != out]
            bit = reduce(xor, terms, 0)
            if out in sites[y]:
                i = sites[y][out]
                assert i not in inside
                inside[i] = bit
            else:
                bits[y, out] = bit
        assert len(inside) == len(box) and len(bits) == len(ext)
        for y in sites:
            assert reduce(xor, (inside[sites[y][j]] if j in sites[y] else bits[y, j]
                                for j in range(s)), 0) == 0
        # Distinct incoming bits are an identity submatrix.
        assert [bits[p] for p in incoming] == [1 << i for i in range(b)]
        lhs = sum(height(y) for y, j in incoming)
        rhs = ((s-1)*sum(map(height, sites))
               - sum((s-1)*height(o) + sum(g) - max(g) for o in box))
        assert lhs == rhs
    # The log2 multiplier is -M plus an explicit boundary correction.
    assert sum(s-1-len(d) for d in sites.values()) == -len(box) + b
    return b


def signs():
    # Exhaust the random masks for a single parity check with arbitrary data.
    # Include boundary checks and the one-port case.
    count = 0
    for s in range(1, 6):
        for b in range(1, s+1):
            data = [i*i - 3*i + 1 for i in range(1 << b)]
            total = 0
            for flip, sign in product(range(1 << b), repeat=2):
                bins = [0, 0]
                for i, x in enumerate(data):
                    bins[bin(i ^ flip).count('1') % 2] += (-1)**bin(i & sign).count('1') * x
                total += sum(bins[bin(j).count('1') % 2]**2 for j in range(1 << (s-b)))
            assert Q(total, 4**b) == Q(2)**(s-1-b)*sum(x*x for x in data)
            count += 1
    print("Parity checks      %d exact norm identities with flips and signs" % count)


def copy_weights():
    count = 0
    for r, q in product(range(2, 5), range(2, 6)):
        for h, z, *v in product(range(q), repeat=r+2):
            power = q-1-h+(r-1)*v[0]+sum(q-1-j for j in v[1:])+z
            assert 0 <= power <= 2*r*(q-1)
            if power != r*(q-1):
                continue
            first = z*z - h*h + 2*h*(r-1)*v[0] - sum(2*h*j for j in v[1:])
            assert first == (z-h)**2
            if first == 0:
                second = sum(j*j for j in v[1:]) - (r-1)*v[0]**2
                assert second == sum((j-v[0])**2 for j in v[1:])
                assert (second == 0) == (len(set(v)) == 1)
            count += 1
    print("Readable labels    %d supported tuples with 2..4 readers, alphabets 2..5" % count)


def trace():
    # Contract an arbitrary three-index array. First index is unlifted.
    a = [3, -2]
    data = [[[i + 2*j - 5*k + 4 for k in range(2)] for j in range(2)] for i in range(2)]
    c = [[sum(a[i]*data[i][j][k] for i in range(2))
          for k in range(2)] for j in range(2)]
    def mean_square(shared):
        sq = []
        for x, y, z, w in product((-1, 1), repeat=4):
            row, col = [x, y], [x, y] if shared else [z, w]
            sq.append(sum(c[j][k]*row[j]*col[k] for j, k in product(range(2), repeat=2))**2)
        return Q(sum(sq), len(sq))
    norm2 = sum(x*x for row in c for x in row)
    assert mean_square(False) == norm2 and mean_square(True) != norm2
    print("Trace moment       independent %d = squared norm, reused random row %d"
          % (norm2, mean_square(True)))
    # A toy scalar over Q, which also works over Q(i). Each local sum
    # may have denominators at its own place. Include an extra prime 5.
    # Local targets V_2 = 1/6, V_3 = 1/9 with common denominator 90.
    # The archimedean scalar can be rounded after the high error is fixed.
    D = 90
    for n in range(1, 17):
        targets = {2: 15, 3: 10, 5: 0}
        mod = {2: 2**(2*n+1), 3: 3**(2*n+2), 5: 5}
        M = mod[2]*mod[3]*mod[5]
        N = sum(targets[p]*(M//m)*pow(M//m, -1, m) for p, m in mod.items()) % M
        assert all((N-targets[p]) % mod[p] == 0 for p in mod)
        V = Q(N, D)
        assert V.denominator % 5
        U = V + 2**n*17
        assert (U-V)/2**n == 17
        low = V - Q(round(V*2**(2*n)), 2**(2*n))
        assert abs(low) <= Q(1, 2**(2*n+1))
        assert ((U-(V-low))/2**n).denominator != 1
    print("Trace congruences  16 CRT and rounding checks with denominators at 2, 3 and 5")


def micro():
    # Verify the scaled CAT(0) expansion in the equality case, off axis.
    for j, den in product(range(13, 50), range(2, 13)):
        t = Q(den, j)
        f, f1, a = Q(7, 5), Q(7, 5)-Q(1, j), Q(4, j*j)
        d = j * (f - f1)
        lhs = j*j*((1-t)*a + t*f1*f1 - t*(1-t)*f*f)
        rhs = (1-t)*j*j*a - 2*f*d*den + t*d*d + (f*den)**2
        assert lhs == rhs and rhs >= 0
    print("Square estimates   407 expansions of the scaled CAT(0) bound")


if __name__ == "__main__":
    square()
    micro()
    trace()
    copy_weights()
    dims = [parity(s, length) for s in range(1, 5) for length in (2, 3, 4)]
    print("Code sweeps        99 directional orders on 12 boxes, dimensions", dims)
    signs()
