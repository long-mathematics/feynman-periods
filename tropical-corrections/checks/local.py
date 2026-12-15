"""Direct five-dimensional quadrature, plus an exact gamma-series check.
Standard library for the exact part. Add --quad for NumPy quadrature."""
import sys
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as F
from math import prod

def sign(p):
    return (-1)**sum(i>j for i,j in combinations(p,2))

def gamma(a,b,z):
    # At t=0 put a_i=t z_i, sum z_i=0. Keep degree six, common
    # gamma product removed. Return coefficients of 1, z3, z5 and z3^2
    # in the signed sum before the common denominator prod z.
    ans = [F(0)]*4
    for p in permutations(range(3)):
        groups = Counter()
        extra = []
        for offset,path,q in [(0,a,range(3)),(3,b,p)]:
            i,j,k = z[offset:offset+3]
            groups[tuple(sorted(q[:2]))] += i
            groups[tuple(sorted(q[1:]))] += j+k
            if path:
                extra += [j,k,-j-k]
        if len(groups) != 3:
            continue
        args = list(groups.values())+extra
        assert 0 not in args and sum(args)==0
        c = F(2,3)*sum(x**3 for x in args)
        d = F(2,5)*sum(x**5 for x in args)
        for l,t in enumerate([1,c,d,c*c/2]):
            ans[l] += sign(p)*(-1)**(a+b)*t
    return ans

def exact(a,b):
    for positive in [(1,1,1,1,1),(2,3,5,7,11)]:
        z=positive+(-sum(positive),)
        orders=set(permutations(z))
        result=[sum(col)/len(orders) for col in zip(*(gamma(a,b,q) for q in orders))]
        assert result == [0,0,0,-16*(-1)**(a+b)*prod(z)]
        print('DS'[a]+'DS'[b],z,result[-1]/prod(z))

def graph(a,b,p):
    def half(series,q,v):
        x,y,z=q
        return [(x,y)]+([(y,v),(v,z)] if series else [(y,z),(y,z)])
    return half(a,range(3),3)+half(b,p,4)

def rank(edges):
    comp = [{j} for j in range(5)]
    for x,y in edges:
        A,B=comp[x],comp[y]
        for i in A|B:
            comp[i]=A|B
    return 5-len(set(map(frozenset,comp)))

def sectors(a,b):
    polys=Counter()
    words=Counter()
    for p in permutations(range(3)):
        edges=graph(a,b,p)
        r=rank(edges)
        trees=[set(t) for t in combinations(range(6),r) if rank([edges[i] for i in t])==r]
        for order in permutations(range(6)):
            flags=[set(order[:j]) for j in range(1,6)]
            ranks=tuple(max(len(S&T) for T in trees) for S in flags)
            words[ranks]+=sign(p)
            q=tuple(sorted(tuple(d-len(S&T) for S,d in zip(flags,ranks)) for T in trees))
            polys[q]+=sign(p)
    assert not any(words.values())
    return {q:c for q,c in polys.items() if c}

def quad(a,b):
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    polys=sectors(a,b)
    # Unsubtracted signed log, with each gap integration on [0,1].
    # All proper faces cancel in the sum. These are floating diagnostics.
    powers=sorted({u for q in polys for u in q})
    M=np.array([[int(q.count(u)) for u in powers] for q in polys],float)
    for n in [4,6,8]:
        nodes,w=leggauss(n)
        nodes=(nodes+1)/2
        w=w/(2*nodes)
        I=np.array(list(product(range(n),repeat=5)))
        total=0
        for i in range(0,len(I),512):
            J=I[i:i+512]
            V=np.exp(np.log(nodes[J])@np.array(powers).T)
            val=np.log(V@M.T)@np.array(list(polys.values()))
            total+=val@w[J].prod(axis=1)
        ratio=total/1.202056903159594**2
        print('DS'[a]+'DS'[b],n,round(ratio,8),flush=True)
    assert abs(ratio+16*(-1)**(a+b))<0.005

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for a,b in product(range(2),repeat=2):
        exact(a,b)
        if '--quad' in sys.argv:
            quad(a,b)
