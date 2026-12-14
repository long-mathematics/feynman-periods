"""Adversarial checks of endpoint arithmetic, order exclusions and the signed switch.
Uses only standard Python 3.10+. Run from any directory. No numerical integration.
"""
from itertools import permutations, combinations
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
from math import prod, factorial
import re
import sys
if not __debug__: raise RuntimeError("Enable assertions.")
base=Path(__file__).resolve().parent
def read(path):return {tuple(map(int,row.split())) for row in path.read_text().splitlines()}
def remap(E,p):return {tuple(sorted((p[u],p[v]))) for u,v in E}
E=read(base/'block.txt')
V=set(range(4,12))
T=set(range(4))
N={v:{i+j-v for i,j in E if v in (i,j)} for v in T|V}
def cut(S): return sum((i in S)!=(j in S) for i,j in E)

# The two other checkers use explicit edge lists. Bind all copies to the data files.
import check_martin
assert set(check_martin.EDGES)==E
cpp=(base/'check18.cpp').read_text().split('const vector<edge> block = {')[1].split('};')[0]
assert sorted((int(a),int(b)) for a,b in re.findall(r'\{(\d+),(\d+)\}',cpp))==sorted(E)
for tau,name in [([0,1,2,3],'parallel'),([0,2,1,3],'swapped')]:
    g=E|remap(E,tau+list(range(12,20)))
    assert read(base/(name+'.txt'))==g

# Enumerate allowable sets of resonant labels after the necessary angular exclusions.
sets=[]
for j in (7,8,9):
    for J in combinations(range(9),j):
        if not any(set(x)<=set(J) for x in ((0,1),(0,2),(7,8),(6,8))):sets.append(J)
assert sets==[tuple(range(1,8))]
for moving in (1,2,3):
    side={1,2} if moving!=3 else {0,3}
    assert all(len(N[v]&side)<=1 for v in V)
    assert cut(N[moving]|side)==8

# Count all orders with six-edge proper prefix cuts. Do not prune by endpoint type.
orders=[]
for p in permutations(sorted(V)):
    if all(cut(set(p[:k])|{1,2})==6 for k in range(1,8)): orders.append(p)
assert len(orders)==32
print("All internal orders with the seven cuts:",len(orders))
def paths(i,partial):
    v=partial[-1]
    for u in N[v]-set(partial):
        if u==3: yield partial+(u,)
        elif u in V: yield from paths(i,partial+(u,))
# Pick one spanning degree-one line per selected gap. For each of the four actual
# endpoint orderings, recompute all nine powers from the radial measures and all
# edge monomials, including the unselected endpoint line. Never insert 2/3 or 1/4.
for i in (1,2):
    P=list(paths(i,(i,)))
    assert len(P)==61
    partial=Counter()
    cancel=Counter()
    for order in orders:
        h=order[0]; t=order[-1]
        rank={v:k for k,v in enumerate((i,)+order+(3,))}
        for path in P:
            if sorted(path,key=rank.get)!=list(path):continue
            angular=Q(1,2**(len(path)-2))
            for low,high in ((0,0),(0,1),(1,0),(1,1)):
                seq=((h,i) if low else (i,h))+order[1:-1]+((3,t) if high else (t,3))
                idx={v:k for k,v in enumerate(seq)}
                idx[3-i]=-1  # origin
                # exponent of each log radius at s=-3, including the fixed unit
                # as a dummy. For a gap above the fixed unit, use the negative
                # sum of the powers above it.
                a={v:4 for v in V}
                a[i]=-3
                a[3]=0
                for u,v in E:
                    if 0 in (u,v):continue
                    a[max((u,v),key=idx.get)]-=2
                for u,v in zip(path,path[1:]):
                    u,v=sorted((u,v),key=idx.get)
                    a[u]+=1
                    a[v]-=1
                powers=[sum(a[v] for v in seq[:j]) if j<=idx[3]
                        else -sum(a[v] for v in seq[j:]) for j in range(1,10)]
                assert powers[1:8]==[0]*7 and powers[0]*powers[-1]!=0
                z=angular/(powers[0]*powers[-1])
                partial[low,high]+=z
                cancel[order]+=z
    assert all((x!=0)==(p[0] in N[i] and p[-1] in N[3]) for p,x in cancel.items())
    assert sum(x!=0 for x in cancel.values())==8
    print(i, "separate radial orderings",dict(partial),"total",sum(partial.values()))
    assert sum(partial.values())==Q(12+i,18)
    assert sorted(cancel.values())==[Q(0)]*24+[Q(12+i,144)]*8

# 13-loop switch and symmetry on the decompletion, and uniqueness of its
# nontrivial four-separator. Labels agree with the supplied Balduf data.
A,B=(read(base.parent/'thirteen'/(c+'.txt')) for c in 'AB')
sw=(A-{(1,4),(5,6)})|{(1,5),(4,6)}
assert remap(sw,[0,4,1,3,2,5,6,7,8,9,10,11,12,13,14])==B
def drop(G): return {e for e in G if 14 not in e}
H=drop(A)|{(5,7)}
assert remap(drop(sw),[0,1,2,3,5,4,6,7,8,9,10,11,12,13,14])==H-{(4,7)}
p=[13,6,10,7,5,4,1,3,12,11,2,9,8,0,14]
assert remap(H,p)==H and len(H)==27
for G in (A,B):
    splits=[]
    for S in combinations(range(15),4):
        left=set(range(15))-set(S)
        cc=[]
        while left:
            C={min(left)}
            while True:
                D=C|{a+b-u for a,b in G for u in (a,b) if u in C and a+b-u in left}
                if D==C:break
                C=D
            cc.append(len(C))
            left-=C
        if len(cc)>1 and min(cc)>1:splits.append((S, sorted(cc)))
    print("13-loop nontrivial cuts:",splits)
    assert len(splits)==1 and splits[0][1]==[2,9]
print("13-loop signed identity: edge permutations verified.")
