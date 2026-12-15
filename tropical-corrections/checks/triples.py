"""Slower cross-check. Scan unordered edge triples and classify by degrees.
The extra isolated vertex 0 in the label table cancels out of every rank.
"""
if not __debug__:
    raise SystemExit('Enable assertions')
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations
edge=[tuple(int(x,16) for x in s) for s in '16 19 28 2B 37 3A 49 4A 4B 59 5A 5B 67 68 6B 78 79 8A'.split()]
m=len(edge);full=(1<<m)-1
def components(s):
 a=list(range(12))
 while s:
  j=(s&-s).bit_length()-1;s&=s-1
  x,y=edge[j]; u=a[x];v=a[y]
  if u!=v: a=[u if w==v else w for w in a]
 return a
h=[];k=[]; parts=[]
for s in range(full+1):
 a=components(s);parts.append(a)
 h.append(2*(12-len(set(a)))-s.bit_count())
 k.append(len(set(a[1:4])))
assert h[-1]==2 and all(min(h[s],h[s]+2*k[s]-4)>0 for s in range(1,full))
def weights(pre):
 F=[0]*(full+1); F[0 if pre else full]=Q(1)
 for s in (range(1,full+1) if pre else range(full-1,-1,-1)):
  if k[s]!=(3 if pre else 1):continue
  rem=s if pre else full^s
  x=Q(0)
  while rem:
   x+=F[s^(rem&-rem)]; rem&=rem-1
  F[s]=x/(h[s] if pre else h[s]-2)
 return F
F=weights(True);G=weights(False)
assert [min(h[s] for s in range(1,full) if k[s]==i) for i in (1,2,3)] == [3,2,1]
ans=Counter();counts=Counter()
for s,f in enumerate(F):
 if not f:continue
 a=parts[s]
 r={a[i]:i for i in [1,2,3]}
 rem=[(1<<j,a[x],a[y]) for j,(x,y) in enumerate(edge) if not s>>j&1 and a[x]!=a[y]]
 for (i,x,y),(j,u,v),(l,w,z) in combinations(rem,3):
  end=s|i|j|l
  if not G[end]:continue
  deg=Counter((x,y,u,v,w,z))
  ds=[deg[a[p]] for p in [1,2,3]]
  if sorted(ds)==[1,2,3]:
   kind='D';perm=[ds.index(b) for b in [1,3,2]]
  elif sorted(ds)==[1,1,2] and sorted(deg.values())==[1,1,2,2]:
   kind='S';c=ds.index(2)
   leaf=next(e for e in [(x,y),(u,v),(w,z)] if all(t in r for t in e))
   p,q=[r[t]-1 for t in leaf];b=p+q-c
   perm=[b,c,3-b-c]
  else:continue
  sign=(-1)**sum(u>v for u,v in combinations(perm,2))
  counts[kind,sign]+=1;ans[kind,sign]+=f*G[end]
for key in sorted(ans): print(*key, counts[key], ans[key])
d=ans['D',1]-ans['D',-1];s=ans['S',1]-ans['S',-1]
print(d,s,d-s,Q(32,3)*(d-s)**2)
assert d-s == -514 and Q(32,3)*(d-s)**2 == Q(8454272,3)
