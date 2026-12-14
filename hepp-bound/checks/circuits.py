"""Ordinary Martin polynomials for all 24 gluings. Python 3.10+, standard library.
Retain free circuits with a variable y=x-2. At a vertex there are three ways
to pair four distinguishable stubs, including the stubs on any loops.
"""
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def ordered(edges):
    return tuple(sorted(tuple(sorted(e)) for e in edges))

def smooth(edges, v):
    rest = tuple(e for e in edges if v not in e)
    ends = [a+b-v for a,b in edges if v in (a,b) and a != b]
    loops = edges.count((v,v))
    assert len(ends) + 2*loops == 4
    if loops == 2:
        yield rest, 2, 1
        yield rest, 1, 2
    elif loops == 1:
        reduced = ordered(rest + (ends,))
        yield reduced, 1, 1
        yield reduced, 0, 2
    else:
        for j in range(1,4):
            a = ends[0], ends[j]
            b = ends[1:j]+ends[j+1:]
            yield ordered(rest + (a,b)), 0, 1

@cache
def reduce_graph(edges, nodes):
    # Count states by the remaining graph and the number of free circuits.
    if not nodes:
        return Counter({(edges,0):1})
    counts = Counter()
    for smaller, extra, mult in smooth(edges, nodes[0]):
        for (graph,k), n in reduce_graph(smaller, nodes[1:]).items():
            counts[graph,k+extra] += mult*n
    return counts

def relabel(g, perm):
    return ordered((perm[a],perm[b]) for a,b in g)

def parity(p):
    return sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2

E = ordered(tuple(map(int,row.split())) for row in
            Path(__file__).with_name("block.txt").read_text().splitlines())
boundary = reduce_graph(E, (4,5,9,10,11,6,7,8))
assert sum(boundary.values()) == 3**8
# Verify each labeled entry in the single-circuit tally in Section 6.
assert sum(k==0 for g,k in boundary) == 17
for (g,k),count in boundary.items():
    if k: continue
    loops = {u for u,v in g if u==v}
    if len(loops)==4: expected=30
    elif len(loops)==2: expected=102 if 0 in loops else 66
    elif len(loops)==1: expected=540 if 0 in loops else 380
    elif len(set(g))==2: expected=226
    else: expected=984
    assert count == expected

def glue(p):
    out = Counter()
    for (left,i), a in boundary.items():
        for (right,j), b in boundary.items():
            joint = ordered(left + relabel(right,p))
            for (rem,k), c in reduce_graph(joint, (0,1,2,3)).items():
                assert not rem and k >= 1
                out[i+j+k-1] += a*b*c
    assert sum(out.values()) == 3**20
    return tuple(out[i] for i in range(max(out)+1))

groups = Counter()
polys = {}
for p in permutations(range(4)):
    key = p[0] == 0
    groups[key,parity(p)] += 1
    coeff = glue(p)
    assert polys.setdefault(key,coeff) == coeff
for key in (True,False):
    row = polys[key]
    print("fixes 0:",key,"even/odd counts:",groups[key,0],groups[key,1])
    print("coefficients in ascending powers of x-2:",row)
    print("m(0), m(2):",sum(c*(-2)**i for i,c in enumerate(row)),row[0])
assert groups == {(True,0):3, (True,1):3, (False,0):9, (False,1):9}
assert polys[True][0] == 1056072768 and polys[False][0] == 1057055808
assert all(sum(c*(-2)**i for i,c in enumerate(row))==0 for row in polys.values())
def compose(p,q):
    return tuple(p[i] for i in q)
rotations = [(0,1,2,3),(0,2,3,1),(0,3,1,2)]
for p in permutations(range(4)):
    orbit = {compose(a,compose(p,b)) for a in rotations for b in rotations}
    assert len(orbit) == groups[p[0] == 0,parity(p)]
    assert all((q[0] == 0,parity(q)) == (p[0] == 0,parity(p)) for q in orbit)
