"""Martin invariant and doubled Martin invariant for the two 18-loop graphs.

Use Python 3.10+ with assertions. For the graph with each edge repeated k
times, eliminate internal vertices by Panzer–Yeats, arXiv:2304.05299,
Definition 1.1. At each step pair 4k labelled stubs and drop all matchings
that would produce a loop. Equal multigraphs are collected with multiplicity.
The two halves meet only at the terminals, so they can be eliminated
independently until four vertices remain. Glue using the proposed relabeling.
One last elimination at vertex 0 leaves the three-vertex base graph
with Martin invariant one in every loopless branch.
Theorem 1.8 gives c2 modulo 3 from the doubled invariant divided by 9.
"""
from functools import cache
from collections import Counter
EDGES = [
    (0,4), (0,5), (1,6), (1,9), (2,8), (2,11), (3,7), (3,10),
    (4,9), (4,10), (4,11), (5,9), (5,10), (5,11),
    (6,7), (6,8), (6,11), (7,8), (7,9), (8,10)]

@cache
def pairings(v):
    if not v:
        return {():1}
    ans=Counter()
    for i,b in enumerate(v):
        a=v[0]
        if a==b:continue
        for edges,c in pairings(v[1:i]+v[i+1:]).items():
            ans[tuple(sorted(((a,b),)+edges))]+=c
    return ans
def eliminate(E,v,k):
    neighbors=tuple(sorted(a+b-v for a,b in E if v in (a,b)))
    assert len(neighbors)==4*k
    rem=tuple(e for e in E if v not in e)
    for z,c in pairings(neighbors).items():
        yield tuple(sorted(rem+z)),c
def reduction(k,order):
    states={tuple(sorted(EDGES*k)):1}
    for v in order:
        cur=Counter()
        for E,count in states.items():
            for F,mult in eliminate(E,v,k):
                cur[F]+=count*mult
        states=cur

    return states
def main(k):
    dist=reduction(k,[4,5,9,10,11,6,7,8])
    C=Counter()
    for E,c in dist.items():
        w=tuple(E.count((0,j)) for j in [1,2,3])
        assert sum(w)==2*k
        C[w]+=c
    assert len(C)==len(dist)
    print('k =',k, 'boundary counts indexed by multiplicities 01, 02, 03')
    for counts in sorted(C):
        print(counts, C[counts])
    result=[]
    def twist(E):
        s=[0,2,1,3]
        return tuple(sorted(tuple(sorted((s[a],s[b]))) for a,b in E))
    for crossed in [False,True]:
        total=0
        for E,c in dist.items():
            for F,d in dist.items():
                graph=tuple(sorted(E+(twist(F) if crossed else F)))
                for rem,mult in eliminate(graph,0,k):
                    total+=c*d*mult
        print('swapped' if crossed else 'parallel', total)
        result.append(total)
    return result
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    m1 = main(1)
    m2 = main(2)
    assert m1 == [11817648,11817648]
    assert m2 == [275533714520583327510140289024,275533728862529547287736090624]
    assert all(m%27==0 for m in m2)
    print('c2(3) = 0 for both')
    import sys
    if '--prime-five' in sys.argv:
        m4 = main(4)
        assert [x%75 for x in m4] == [60,0]
        print('c2(5) = 4 (parallel), 0 (swapped)')
