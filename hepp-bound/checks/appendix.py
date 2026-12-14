"""Render the block table and check the graph labels, triangles and degrees in Appendix B."""
from itertools import combinations
from pathlib import Path
import sys
import check107 as census

def render():
    rows=[]
    for name,(copies,h,_) in sorted(census.DATA.items()):
        l,j=name
        graph=census.graph(name)
        census.check_block(name)
        # Empty fields are hyphens so counts can be checked by eye.
        fields=[''.join(format(b,'X') for a,b in sorted(graph) if a==i) or '-'
                for i in range(1,l+3)]
        code='/'.join(fields)
        assert {(i,int(v,16)) for i,part in enumerate(code.split('/'),1)
                for v in part if v!='-'} == graph
        triangle=next(''.join(format(b,'X') for b in t)
                      for t in combinations(range(1,l+3),3)
                      if t[1]>3 and set(combinations(t,2))<=graph)
        group='S' if name==census.SPECIAL else ('A' if copies>0 else 'B')
        if abs(copies)==2: group='A^*'
        rows.append(rf'${group}$ & $({l},{j})$ & ${h}$ & \texttt{{{code}}} & \texttt{{{triangle}}}\\')
    return '\n'.join(rows)

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions.")
    table=render()
    if '--print' in sys.argv:
        print(table)
    else:
        assert table in Path(__file__).resolve().parents[1].joinpath('hepp-bound.tex').read_text()
        A=[l for (l,j),(w,_,_) in census.DATA.items() if w>0 and (l,j)!=census.SPECIAL for i in range(w)]
        B=[l for (l,j),(w,_,_) in census.DATA.items() if w<0 for i in range(-w)]
        a,b=(sum(2*l-1 for l in seq) for seq in (A,B))
        assert (len(A),len(B),a,b)==(7,7,107,113)
        assert 11+2*a+1==2*b==226
        print("Appendix B: 14 rows, 14 surviving triangles and Tate exponents 107, 113, 225, 226 verified.")
