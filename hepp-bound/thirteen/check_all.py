"""Recompute all three pairs in V. S. Baraiya, doi:10.5281/zenodo.24560046.
Ordinary circuit counts use distinguishable stubs, including for loops.
"""
from check13 import cuts, hepp, martin, parse
from collections import Counter
from functools import cache
import re,json
from pathlib import Path
from fractions import Fraction
@cache
def circuits(E):
    if not E:return Counter({0:1})
    v=E[0][0]
    ends=[a+b-v for a,b in E if v in (a,b) and a!=b]
    loops=E.count((v,v))
    assert len(ends)+2*loops==4
    R=tuple(e for e in E if v not in e)
    # Two loops close either one circuit (two pairings) or two (one pairing).
    # A single loop can be spliced in two ways or closed in one.
    if loops==2:
        return Counter({k+1:n for k,n in combine(circuits(R)).items()})
    if loops==1:return combine(circuits(tuple(sorted(R+(tuple(sorted(ends)),)))))
    out=Counter()
    for j in (1,2,3):
        a=tuple(sorted((ends[0],ends[j])))
        b=tuple(sorted(x for i,x in enumerate(ends) if i not in (0,j)))
        out.update(circuits(tuple(sorted(R+(a,b)))))
    return out
def combine(count):
    out=Counter()
    for j,n in count.items():
        out[j]+=2*n
        out[j+1]+=n
    return out
for i,pair in enumerate(json.loads(Path(__file__).with_name('graphs.json').read_text())['pairs'],1):
    pairs=[]
    for idx,g in enumerate(pair):
        e=tuple((int(a),int(b)) for a,b in re.findall(r'{(\d+),(\d+)}',g["graph"]))
        assert e==tuple((v,int(w,16)) for v,s in enumerate(g['nickel'].split('/')[1:]) for w in s)
        assert len(e)==len(set(e))==30 and Counter(t for edge in e for t in edge)=={u:4 for u in range(15)}
        if i==3:assert e==parse("AB"[idx])
        cuts(e)
        h=hepp(e)
        m=martin(e,2)
        m2=martin(tuple(sorted(e*2)),4)
        assert m2%9==0
        c=circuits(e)
        assert sum(c.values())==3**15
        print(i,idx,h,m,m2,(m2//9)%3,sorted(c.items()),flush=True)
        pairs.append((h,m,m2,c))
        martin.cache_clear()
    assert pairs[0][0]==pairs[1][0] and pairs[0][2]!=pairs[1][2]
    assert (pairs[0][1]==pairs[1][1]) == (i<3)
    assert (pairs[0][3]==pairs[1][3]) == (i==1)
    assert pairs[0][0] == (Fraction(318225505609903,145800),Fraction(64887321751,25),Fraction(5237427787193,1944))[i-1]
    print("equal circuit polynomials?",pairs[0][3]==pairs[1][3],flush=True)
