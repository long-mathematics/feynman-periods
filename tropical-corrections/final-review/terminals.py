"""Exact test from the terminal partitions on the Boolean lattice.
No edge contraction, shape matching, or ordered path enumeration.
Run with Python 3.10+ and assertions enabled.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations

# Input as the orbits under (123)(687)(9BA). A=10, B=11.
cycles = [(1,2,3), (6,8,7), (9,11,10)]
rotate = {a:b for cycle in cycles for a,b in zip(cycle,cycle[1:]+cycle[:1])}
edges = []
for a,b in [(1,6),(1,9),(4,9),(5,9),(6,7),(6,11)]:
    for j in range(3):
        edges.append(tuple(sorted((a,b))))
        a,b=rotate.get(a,a),rotate.get(b,b)
n=len(edges)
all_edges=(1<<n)-1
assert len(set(edges))==18
print('Edges', ' '.join('%X%X'%e for e in sorted(edges)))

def bits(s):
    while s:
        yield s&-s
        s &= s-1

def profile(s):
    # Breadth first search by vertex masks. Port bits 0,1,2.
    adj=[0]*11
    for b in bits(s):
        x,y=edges[b.bit_length()-1]
        adj[x-1] |= 1<<(y-1)
        adj[y-1] |= 1<<(x-1)
    free=(1<<11)-1
    c=0
    pair=-1   # -1 for three isolated ports, -2 for all joined
    while free:
        c+=1
        todo=free&-free
        seen=0
        while todo:
            bit=todo&-todo
            seen |= bit
            todo=(todo | adj[bit.bit_length()-1]) & ~seen
        free &= ~seen
        mask=seen&7
        if mask==7:
            pair=-2
        if mask.bit_count()==2:
            pair=(7^mask).bit_length()-1
    return pair,22-2*c-s.bit_count()

@cache
def scores(p,q):
    # p,q record the pair missing each terminal at singletons and doubletons.
    m=[p.count(i) for i in range(3)]
    t=[q.count(i) for i in range(3)]
    def determinant(w):
        return (m[1]-m[0])*(w[2]-w[0])-(m[2]-m[0])*(w[1]-w[0])
    both=determinant(t)
    d2=determinant([v*v for v in m])
    assert d2%2==0
    return d2//2,both-d2//2

def run():
    ports,w = zip(*(profile(s) for s in range(1<<n)))
    assert w[all_edges]==2
    minima=[min(w[s] for s in range(1,all_edges) if
                (1 if ports[s]==-2 else 3 if ports[s]==-1 else 2)==k)
            for k in (1,2,3)]
    assert minima==[3,2,1]
    print('Minimum heights',*minima)
    # Propagate prefix masses forwards and suffix masses backwards.
    Fwd=[F(0)]*(1<<n)
    Rev=Fwd.copy()
    Fwd[0]=Rev[-1]=F(1)
    for s in range(1<<n):
        if ports[s]!=-1: continue
        for b in bits(all_edges^s):
            t=s|b
            if ports[t]==-1:
                Fwd[t]+=Fwd[s]/w[t]
    for s in range(all_edges,-1,-1):
        if ports[s]!=-2: continue
        for b in bits(s):
            t=s^b
            if ports[t]==-2:
                Rev[t]+=Rev[s]/(w[t]-2)
    mass=Counter()
    count=Counter()
    tested=0
    for s,f in enumerate(Fwd):
        if not f: continue
        for i,j,k in combinations(bits(all_edges^s),3):
            t=s|i|j|k
            if ports[t]!=-2: continue
            tested+=1
            p=tuple(sorted((ports[s|i],ports[s|j],ports[s|k])))
            q=tuple(sorted((ports[t^i],ports[t^j],ports[t^k])))
            d,v=scores(p,q)
            if d or v:
                assert abs(d)+abs(v)==1
                count[d,v]+=1
                mass[d,v]+=f*Rev[t]
    print('Intervals of length three from discrete to indiscrete',tested)
    for key in sorted(mass):
        print(key,count[key],mass[key])
    D=sum(d*m for (d,v),m in mass.items())
    S=sum(v*m for (d,v),m in mass.items())
    assert (D,S)==(F(23395,9), F(28021,9))
    print('D S D-S final', D,S,D-S,F(32,3)*(D-S)**2)

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    run()
