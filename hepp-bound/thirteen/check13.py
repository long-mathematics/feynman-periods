"""Exact independent 13-loop checks by vertex subsets and Martin recursion, Python 3.10+."""
from collections import Counter
from functools import cache
from fractions import Fraction
from itertools import combinations
from pathlib import Path

def parse(name):
    E = tuple(tuple(map(int,s.split())) for s in Path(__file__).with_name(name+'.txt').read_text().splitlines())
    assert len(E) == len(set(E)) == 30
    assert all(0 <= a < b < 15 for a,b in E)
    assert Counter(v for e in E for v in e) == {v:4 for v in range(15)}
    return E

def cuts(E):
    V = (1<<15)-1
    adj = [0]*15
    for u,v in E:
        adj[u] |= 1<<v
        adj[v] |= 1<<u
    for S in range(1,V+1):
        n = S.bit_count()
        if 2 <= n <= 13:
            assert sum((adj[v]&~S).bit_count() for v in range(15) if (S>>v)&1) >= 6
        if n >= 12:
            seen = todo = S & -S
            while todo:
                q = todo & -todo
                todo ^= q
                todo |= adj[q.bit_length()-1] & S & ~seen
                seen |= todo
            assert seen == S

def hepp(E):
    # Delete vertex zero. The mask for v>0 is 2**(v-1).
    edges = [((1<<(a-1)) | (1<<(b-1))) for a,b in E if a>0]
    full = (1<<14)-1
    count = [0]*(full+1)
    h = [0]*(full+1)
    for S in range(1,full+1):
        n = S.bit_count()
        count[S] = sum((e&S)==e for e in edges)
        if n == 1:
            h[S] = 1
            continue
        if count[S] < n-1:
            continue
        w = 2*(n-1) - count[S]
        assert (w>0 if S!=full else w==0)
        # Enumerate unordered proper bipartitions by holding the lowest bit in B.
        rest = S & (S-1)
        A = rest
        z = 0
        while A:
            B = S ^ A
            if h[A] and h[B]:
                cut = count[S]-count[A]-count[B]
                if cut:
                    z += cut*h[A]*h[B]
            A = (A-1) & rest
        if z:
            h[S] = Fraction(z,w or 1)
    return h[full]

@cache
def pairings(neighbors):
    """Ordered stubs are distinguishable. Equal resulting matchings accumulate."""
    if not neighbors:
        return {():1}
    ans = Counter()
    a = neighbors[0]
    for i,b in enumerate(neighbors):
        if a == b:
            continue
        for rest,c in pairings(neighbors[1:i]+neighbors[i+1:]).items():
            ans[tuple(sorted(((a,b),)+rest))] += c
    return ans

@cache
def martin(E,k):
    # E is a sorted sequence of undirected edges. Graph degree is 2*k.
    if len(E)==3*k:
        return 1
    counts = Counter(E)
    if max(counts.values()) > k:
        return 0
    score = [0]*15
    for (a,b),m in counts.items():
        score[a] += m*m
        score[b] += m*m
    pivot = score.index(max(score))
    stubs = tuple(sorted(a+b-pivot for a,b in E if pivot in (a,b)))
    assert len(stubs)==2*k
    remaining = tuple(e for e in E if pivot not in e)
    return sum(c*martin(tuple(sorted(remaining+P)),k) for P,c in pairings(stubs).items())

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for name, expected in [('A',(71544,268222963836147204096,1)),('B',(71604,268261011285444919296,0))]:
        E = tuple(sorted(parse(name)))
        cuts(E)
        H = hepp(E)
        M = martin(E,2)
        M2 = martin(tuple(sorted(E*2)),4)
        assert M2%9 == 0
        c2 = (M2//9)%3
        assert H == Fraction(5237427787193,1944)
        assert (M,M2,c2) == expected
        print(name, 'H =', H, 'M =', M, 'M2 =', M2, 'c2(3) =', c2)
