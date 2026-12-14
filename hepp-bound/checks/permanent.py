"""Extended graph permanent test for the four pairs. Standard Python 3.10+.

Use the incidence matrix convention of Panzer and Yeats, arXiv:2304.05299v2,
Section 1.2. The output of interest is the SQUARE of the residue.
"""
from collections import Counter
from itertools import permutations, product
from math import comb, factorial
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O.")
root = Path(__file__).resolve().parent


def coefficient(edges, p, deleted, ground):
    """Exact integer coefficient by successively extracting one variable."""
    r = (p-1)//2
    edges = [e for e in edges if deleted not in e]
    V = sorted(set().union(*edges) - {ground})
    assert all(u < v for u,v in edges) and len(edges) == 2*len(V)
    target = [2*r]*len(V)
    sign = 1
    for u,v in edges:
        if ground in (u,v):
            target[V.index(u+v-ground)] -= r
            if u == ground:
                sign *= (-1)**r
    edges = [e for e in edges if ground not in e]
    # A state is the exponent still required at each vertex in V.
    states = {tuple(target): sign}
    while V:
        u = min(V, key=lambda t: (sum(t in e for e in edges),t))
        incident = [e for e in edges if u in e]
        i = V.index(u)
        V.remove(u)
        edges = [e for e in edges if u not in e]
        caps = [r*sum(t in e for e in edges) for t in V]
        transitions = {}
        for exps in product(range(r+1), repeat=len(incident)):
            k = len(incident)*r - sum(exps)
            row, value = [0]*len(V), 1
            for (a,b),j in zip(incident,exps):
                row[V.index(a+b-u)] += j
                value *= comb(r,j)*(-1)**(j if a==u else r-j)
            transitions.setdefault(k,[]).append((row,value))
        out = Counter()
        for t,y in states.items():
            if not y:
                continue
            remaining = t[:i]+t[i+1:]
            for row,z in transitions.get(t[i],[]):
                t1 = tuple(a-b for a,b in zip(remaining,row))
                if all(0 <= a <= b for a,b in zip(t1,caps)):
                    out[t1] += y*z
        states = out
    return states.get((),0)


def field_sum(edges, p, deleted, ground):
    """Independent finite-field sum by eliminating variables from local tables."""
    edges = [e for e in edges if deleted not in e]
    V = set().union(*edges) - {ground}
    factors = []
    for i,j in edges:
        label = tuple(t for t in (i,j) if t != ground)
        table = {}
        for k in product(range(p), repeat=len(label)):
            x = dict(zip(label,k))
            x[ground] = 0
            table[k] = pow((x[i]-x[j]) % p,(p-1)//2,p)
        factors.append((label,table))
    while V:
        def scope(t):
            return set().union(*(label for label,_ in factors if t in label))
        t = min(V,key=lambda v:(len(scope(v)),v))
        V.remove(t)
        rest = tuple(sorted(scope(t)-{t}))
        order = rest+(t,)
        selected = [(tuple(order.index(a) for a in label),vals)
                    for label,vals in factors if t in label]
        factors = [(label,vals) for label,vals in factors if t not in label]
        vals = {}
        for k in product(range(p),repeat=len(rest)):
            total = 0
            for a in range(p):
                args = k+(a,)
                term = 1
                for idx,table in selected:
                    term *= table[tuple(args[i] for i in idx)]
                    if not term:
                        break
                total += term
            vals[k] = total % p
        factors.append((rest,vals))
    result = 1
    for label,vals in factors:
        assert not label
        result = result*vals[()] % p
    return result


def verify(label,E,expected,alternative):
    ell = len(E)//2-2
    squares = []
    for p in (3,5,7):
        f = factorial(p-1)**ell
        c = coefficient(E,p,0,1)
        residue = (c*f) % p
        assert field_sum(E,p,0,1) == residue
        assert (coefficient(E,p,*alternative)*f)**2 % p == residue**2 % p
        squares.append(residue**2 % p)
    assert squares == expected
    print(label, "coefficient at 7:",c,"squared residues at 3,5,7:",squares)


pairs = json.loads((root.parent/"thirteen"/"graphs.json").read_text())["pairs"]
answers = [([1,4,4],[1,4,2]),([1,0,2],[1,0,4]),([0,1,2],[0,1,4])]
for i,pair in enumerate(pairs):
    for j,g in enumerate(pair):
        E = [(u,int(w,16)) for u,s in enumerate(g['nickel'].split('/')[1:]) for w in s]
        assert len(E) == 30
        verify(f"13-loop pair {i+1}{'ab'[j]}",E,answers[i][j],(14,6))
for label,answer in [('parallel',1),('swapped',4)]:
    E = [tuple(map(int,s.split())) for s in (root/(label+'.txt')).read_text().splitlines()]
    verify(label,E,[0,1,answer],(4,1))
block = [tuple(map(int,s.split())) for s in (root/'block.txt').read_text().splitlines()]
for perm in permutations(range(4)):
    def move(u):
        return perm[u] if u < 4 else u+8
    E = block+[tuple(sorted((move(a),move(b)))) for a,b in block]
    odd = sum(a>b for i,a in enumerate(perm) for b in perm[i+1:]) % 2
    assert coefficient(E,7,0,1)**2 % 7 == (4 if odd else 1)
print('All 24 gluings have the predicted squared residue at 7.')
