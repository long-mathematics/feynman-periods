"""Check the block tables, symmetry, and path counts directly. Standard Python 3.10+."""
from itertools import combinations, permutations, chain
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

E = {tuple(int(c,16) for c in uv) for uv in
     "04 05 16 19 28 2B 37 3A 49 4A 4B 59 5A 5B 67 68 6B 78 79 8A".split()}
T = set(range(4))
V = set(range(4,12))
N = {u:{a+b-u for a,b in E if u==a or u==b} for u in T|V}
assert len(E)==20 and all(len(N[u])==(2 if u in T else 4) for u in N)
def edge(a,b): return (min(a,b),max(a,b))
rot = [0,2,3,1,4,5,8,6,7,11,9,10]
assert {edge(rot[a],rot[b]) for a,b in E}==E
cycle = (4,9,7,6,8,10,5,11)
assert set(cycle)==V and all(edge(a,b) in E for a,b in zip(cycle,cycle[1:]+cycle[:1]))
assert set.union(*(N[t] for t in T))==V
assert all(edge(*N[t]) not in E for t in T)
def cut(S): return sum((a in S)^(b in S) for a,b in E)
def boundary(S): return len(set().union(*(N[v] for v in S))-S)
rows = []
for k in range(9):
    subsets = list(map(set,combinations(V,k)))
    rows.append([min(map(boundary,subsets))]+[
        min(cut(S|set(U)) for S in subsets for U in combinations(T,h)) for h in range(3)])
table = list(zip(*rows))
assert table==[(0,4,4,5,6,6,5,5,4),(0,4,6,6,8,8,10,10,8),
               (2,4,6,6,6,6,8,8,6),(4,6,6,6,6,6,6,6,4)]
print('Minima',*table,sep='\n')

# Independent of the path recurrence, enumerate every simple path, then check order.
def paths(i,used=()):
    for v in N[i]:
        if v==3:
            yield used
        elif v in V and v not in used:
            yield from paths(v,used+(v,))
for i in (1,2):
    ps=list(paths(i))
    totals=Counter()
    print("moving",i,"simple paths",len(ps))
    for p in permutations(sorted(V)):
        if p[0] not in N[i] or p[-1] not in N[3]: continue
        if not all(cut(set(p[:j])|{1,2})==6 for j in range(1,8)): continue
        score=0
        for path in ps:
            if sorted(path,key=p.index)!=list(path): continue
            through=(p[0] in path)+(p[-1] in path)
            score+=Q(2,3)**through * Q(1,2)**(len(path)-through)
        print(''.join(format(v,'X') for v in p),score)
        totals[score]+=1
    assert totals=={Q(12+i,9):8}
    print('Mellin coefficient',sum(v*k for v,k in totals.items())/16)

# Permutations act on the right-hand block. Verify the two orbits.
def comp(g,h): return tuple(g[v] for v in h)
def parity(g): return sum(g[i]>g[j] for i,j in combinations(range(4),2))%2
S4=set(permutations(range(4)))
H={(0,1,2,3)}
while True:
    bigger=H|{comp(g,h) for g in H for h in [(0,2,3,1),(1,0,3,2),(2,3,0,1)]}
    if H==bigger: break
    H=bigger
assert H=={g for g in S4 if parity(g)==0}
assert S4-H=={comp((0,2,1,3),g) for g in H}
for g in sorted(S4):
    def f(v): return g[v] if v<4 else v+8
    glued=E|{edge(f(a),f(b)) for a,b in E}
    assert len(glued)==40 and Counter(chain.from_iterable(glued))=={v:4 for v in range(20)}
    if g in [(0,1,2,3),(0,2,1,3)]:
        name='swapped' if parity(g) else 'parallel'
        data=''.join(f'{a} {b}\n' for a,b in sorted(glued))
        path=Path(__file__).with_name(name+'.txt')
        if path.exists(): assert path.read_text()==data
        else: path.write_text(data)
print("Verified 12 even and 12 odd gluings.")
