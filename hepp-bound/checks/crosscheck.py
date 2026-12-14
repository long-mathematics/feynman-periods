"""Independent small-graph Hepp recurrence and label checks. Python 3.10+.
Optionally give paths to the unmodified ancillary Periods and HeppBoundsPhi4.txt.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from collections import Counter
import sys,re
import check107
if not __debug__: raise RuntimeError('Enable assertions.')

def small(E,root=1):
    # Last-merge recursion in exact rational arithmetic. The primary 107-loop
    # calculation works on arbitrary edge subsets, not on connected vertex sets.
    vertices=sorted({u for e in E for u in e}-{root})
    index={v:1<<j for j,v in enumerate(vertices)}
    edges=[index[a]|index[b] for a,b in E if root not in (a,b)]
    end=(1<<len(index))-1
    h=[0]*(end+1)
    ne=[0]*(end+1)
    for s in range(1,end+1):
        ne[s]=sum(e&s==e for e in edges)
        k=s.bit_count()-1
        if not k:
            h[s]=1
            continue
        if ne[s]<k:continue
        a=sub=s&(s-1)
        z=0
        while a:
            b=s^a
            if h[a] and h[b]:
                z+=(ne[s]-ne[a]-ne[b])*h[a]*h[b]
            a=(a-1)&sub
        w=2*k-ne[s]
        assert (w==0 if s==end else w>0)
        if z:h[s]=Fraction(z,w or 1)
    return h[end]

for name in check107.DATA:
    check107.check_block(name)
    h=small(check107.graph(name))
    assert h==2*Fraction(check107.DATA[name][1])
    print(name,h)
if len(sys.argv)>1:
    assert len(sys.argv)==3
    P,H=(Path(s).read_text() for s in sys.argv[1:])
    for name in check107.DATA:
        i,j=name
        row=next(row for row in P.splitlines() if row.startswith(f'Period[{i},{j}]:='))
        e={tuple(map(int,p)) for p in re.findall(r'\{(\d+), *(\d+)\}',row.split('}]')[0]+'}')}
        assert e==check107.graph(name),name
        val=next(row for row in H.splitlines() if row.startswith(f'H[{i},{j}] :='))
        assert Fraction(val.split(':=')[1].strip(' ;'))==2*Fraction(check107.DATA[name][1])
    print("All fourteen ancillary graphs and bounds match.")
