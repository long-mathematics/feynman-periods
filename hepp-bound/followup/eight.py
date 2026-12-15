"""Exact prefix dynamic program for the cubic tropical coefficient. Python 3.10+."""
from fractions import Fraction
from math import lcm, prod

# Panzer and Schnetz, arXiv:1603.04289v2, ancillary file Periods.
# Field i lists the higher neighbours of i, starting at 1, with a = 10.
LABELS = {
    30: "2345 34a 68 79 678 79 a 9a a",
    36: "2345 368 79 567 8a 9a 89 a a",
    31: "2345 349 67 8a 678 9a 9a 9a",
    35: "2345 369 78 568 79 7a a 9a a",
}
EXPECTED = {
    30: (Fraction(1724488, 3), Fraction(1928220, 215561)),
    31: (Fraction(536760), Fraction(39272, 4473)),
}


def gaps(edges):
    """Compute w(S) = 2 rank(S) - |S| by a rollback forest."""
    n = len(edges)
    full = (1 << n) - 1
    w = bytearray(1 << n)
    parent = list(range(1 + max(max(edge) for edge in edges)))

    def visit(mask, start):
        for j in range(start, n):
            a, b = edges[j]
            while parent[a] != a:
                a = parent[a]
            while parent[b] != b:
                b = parent[b]
            m = mask | (1 << j)
            value = w[mask] + (1 if a != b else -1)
            if not (value == 0 if m == full else value > 0):
                raise ValueError("Rank or primitivity condition failed")
            w[m] = value
            parent[a] = b
            visit(m, j + 1)
            parent[a] = a
    visit(0, 0)
    return w


def coefficients(edges):
    """Return H, quadratic magnitude, cubic pair term, cubic triple magnitude."""
    n = len(edges)
    w = gaps(edges)
    full = (1 << n) - 1
    scale = [lcm(*range(1, min(j, n-j)+1)) for j in range(n+1)]
    # Last two rank increments in order 00,01,10,11 (left-pad with zero).
    # Also carry the weighted sums for the quadratic and two cubic terms.
    dp = [None] * (1 << n)
    dp[0] = (1, 0, 0, 0, 0, 0, 0)
    for m in range(1, full + 1):
        j = m.bit_count()
        a = b = c = d = quad = pair = triple = 0
        bits = m
        while bits:
            bit = bits & -bits
            bits ^= bit
            prev = m ^ bit
            u = w[prev]
            A, B, C, D, q, p, t = dp[prev]
            quad += q
            pair += p
            triple += t
            if w[m] > u:  # append 1
                b += A + C
                d += B + D
                signed = -(A + C)
                height = u + 2
                # 001, 101, 011, 111. The preceding height is u+1 or u-1.
                local = (-5*A - 8*C)*(u+1) - 5*B*(u-1)
            else:  # append 0
                a += A + C
                c += B + D
                signed = B + D
                height = u
                # 000, 100, 010, 110.
                local = 13*C*(u+1) + (13*D - 8*B)*(u-1)
            if j >= 2:
                quad += signed*u
                pair += signed*u*(3*height+1)
            if j >= 3:
                triple += u*local
        factor = scale[j] // (w[m] or 1)
        dp[m] = tuple(factor*x for x in (a,b,c,d,quad,pair,triple))
    total = sum(dp[full][:4])
    return (Fraction(total, prod(scale)), Fraction(quad, total),
            Fraction(pair, 2*total), Fraction(triple, 12*total))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    assert coefficients([(a,b) for a in range(4) for b in range(a+1,4)]) == (
        84, 3, Fraction(87,7), Fraction(57,7))
    cyclic_four = {30: 36, 36: 46, 31: 28, 35: 34}
    for index, code in LABELS.items():
        graph = [(i,int(s,16)) for i,field in enumerate(code.split(),1) for s in field]
        assert len(set(graph)) == len(graph) == 20
        assert all(1 <= i < j <= 10 for i,j in graph)
        for v in range(1,11):
            edges = [e for e in graph if v not in e]
            assert len(edges) == 16
            if v == 1:
                count = sum(mask.bit_count() == 4 and val < 4
                            for mask, val in enumerate(gaps(edges)))
                assert count == cyclic_four[index]
                print(f"P8,{index} delete 1: {count} cyclic four-edge subsets")
            h, q, p, t = coefficients(edges)
            assert q == 8 and (h,p-t) == EXPECTED[min(index,66-index)]
            print(f"P8,{index} delete {v}: H={h}  pair={p}  triple={t}  C3={p-t}", flush=True)


if __name__ == "__main__":
    main()
