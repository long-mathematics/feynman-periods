"""Mellin coefficient check by direct enumeration, normalized S^3."""
from fractions import Fraction as Q
from itertools import combinations,permutations
from collections import Counter

EDGES = [
    (0,4), (0,5), (1,6), (1,9), (2,8), (2,11), (3,7), (3,10),
    (4,9), (4,10), (4,11), (5,9), (5,10), (5,11),
    (6,7), (6,8), (6,11), (7,8), (7,9), (8,10)]
I = set(range(4,12))
N = {v:{a+b-v for a,b in EDGES if v==a or v==b} for v in range(12)}
def wt(S,terminals):
    T = S | terminals
    return 2*len(S)-sum(a in T and b in T for a,b in EDGES)

for k in range(9):
    for sub in combinations(I,k):
        S=set(sub)
        w = wt(S,{1,2})
        assert w==wt(I-S,{0,3})
        assert (w==0 if k in (0,8) else w>=1)
for b in [1,2,3]:
    assert wt(N[b],{1,2} if b!=3 else {0,3}) == 2

for b in [1,2]:
    scores = Counter()
    for order in permutations(sorted(I)):
        if order[0] not in N[b] or order[-1] not in N[3]:
            continue
        S = {1,2,order[0]}
        F = {1:Q(0), 2:Q(0), b:Q(1), order[0]:Q(2,3)}
        for v in order[1:-1]:
            prev = N[v]&S
            if len(prev)!=2:
                break
            F[v]=sum(F[i] for i in prev)/2
            S.add(v)
        else:
            last=order[-1]
            F[last]=Q(2,3)*sum(F[i] for i in N[last]&S)
            score=sum(F[v] for v in N[3])
            scores[score]+=1
    print('moving terminal', b, 'path scores', dict(scores))
    coeff = sum(z*c for z,c in scores.items())/16
    print('degree-1 angular projection, coefficient of (s+3)^(-7):', coeff)
    assert coeff == Q(12+b,18)
