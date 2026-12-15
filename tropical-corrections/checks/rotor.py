"""Exact six-edge computation by matching edges between contracted components.
Python 3.10+ standard library. Vertices here are 1,...,11 (A=10,B=11)."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import lcm
from collections import Counter

EDGES = [tuple(int(x,16) for x in e) for e in
         '16 19 28 2B 37 3A 49 4A 4B 59 5A 5B 67 68 6B 78 79 8A'.split()]
n = len(EDGES)
full = (1 << n) - 1
L = lcm(*range(1,11))

def bits(x):
    while x:
        yield x & -x
        x &= x-1

def sign(p):
    return (-1)**sum(x > y for x,y in combinations(p,2))

def main():
    assert __debug__ and n == 18
    rot = dict(zip(range(1,12),[2,3,1,4,5,8,6,7,11,9,10]))
    assert {tuple(sorted(map(rot.get,e))) for e in EDGES} == set(EDGES)
    part = [None]*(full+1)
    part[0] = tuple(range(1,12))
    left = [0]*(full+1)
    right = [0]*(full+1)
    left[0] = right[full] = 1
    minima = [99]*4
    for s in range(1,full+1):
        bit = s & -s
        a = part[s-bit]
        u,v = EDGES[bit.bit_length()-1]
        x,y = a[u-1],a[v-1]
        a = part[s] = tuple(x if k == y else k for k in a)
        w = 2*(11-len(set(a)))-s.bit_count()
        k = len(set(a[:3]))
        if s == full:
            assert k == 1 and w == 2
        else:
            minima[k]=min(w,minima[k])
            assert w >= 4-k
        if k == 3:
            assert L%w == 0
            left[s] = (L//w)*sum(left[s-i] for i in bits(s))
    print("minima", minima[1:])
    assert minima[1:]==[3,2,1]
    for s in range(full-1,0,-1):
        a = part[s]
        if len(set(a[:3])) == 1:
            w = 2*(11-len(set(a)))-s.bit_count()-2
            assert L%w == 0
            right[s] = (L//w)*sum(right[s+i] for i in bits(full^s))
    count,weight = Counter(),Counter()
    for s,f in enumerate(left):
        if not f:
            continue
        a = part[s]
        port = a[:3]
        # Store all eligible edges of the quotient. No triangle or star
        # contributes. A nonsymmetric path has a unique ordered port triple.
        pairs = {}
        for i,(u,v) in enumerate(EDGES):
            x,y = a[u-1],a[v-1]
            if x != y:
                for key in [(x,y),(y,x)]:
                    pairs.setdefault(key,[]).append(1 << i)
        for p in permutations(range(3)):
            x,y,z = (port[i] for i in p)
            line = pairs.get((x,y))
            if not line:
                continue
            def add(kind, choices):
                for i,(j,k) in product(line,choices):
                    end = s+i+j+k
                    assert right[end]
                    key = kind,sign(p)
                    count[key] += 1
                    weight[key] += f*right[end]
            add('D',combinations(pairs.get((y,z),()),2))
            for t in set(a)-set(port):
                if (y,t) in pairs and (t,z) in pairs:
                    add('S',product(pairs[y,t],pairs[t,z]))
    delta = {}
    for kind in 'DS':
        for eps in [1,-1]:
            key=kind,eps
            weight[key] = Fraction(weight[key],L**(n-3))
            print(kind,eps,count[key],weight[key])
        delta[kind] = weight[kind,1]-weight[kind,-1]
    d = delta['D']-delta['S']
    print('D, S, D-S, coefficient in units of zeta(3)^2')
    print(delta['D'],delta['S'],d,Fraction(32,3)*d*d)
    assert (delta['D'],delta['S'],d)==(Fraction(23395,9),Fraction(28021,9),-514)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
