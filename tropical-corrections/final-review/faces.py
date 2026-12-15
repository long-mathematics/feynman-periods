"""Check the log faces by direct tree enumeration and the independent
balanced-direction beta products by summing over a binary expression tree.
Python 3.10+, no dependencies."""
from itertools import combinations, permutations, product
from collections import Counter
from math import prod

def parity(p):
    return (-1)**sum(i>j for i,j in combinations(p,2))

def halves(a,b,p):
    # The boundary is 0,1,2. The optional internal vertices are 3 and 4.
    def half(s,q,k):
        i,j,l=q
        return [(i,j)]+([(j,k),(k,l)] if s else [(j,l),(j,l)])
    return half(a,(0,1,2),3)+half(b,p,4)

def tree_sets(a,b,p):
    edges=halves(a,b,p)
    vertices=set().union(*edges)
    trees=[]
    for T in combinations(range(6),len(vertices)-1):
        reached={0}
        for _ in range(len(vertices)):
            for i in T:
                if reached.intersection(edges[i]):
                    reached.update(edges[i])
        if reached==vertices:
            trees.append(sum(1<<i for i in T))
    return trees

def faces(a,b):
    # Check the greedy term and the log on each codimension-one face.
    # For each order and cut retain the two factors, including their
    # multiplicities across orders, with no rank-word inversion.
    coeff=Counter()
    greedy=[0]*5
    for p in permutations(range(3)):
        trees=tree_sets(a,b,p)
        for order in permutations(range(6)):
            prefix=[sum(1<<v for v in order[:l]) for l in range(1,6)]
            counts=[[(pref&T).bit_count() for pref in prefix] for T in trees]
            r=list(map(max,zip(*counts)))
            for j,v in enumerate(r):
                greedy[j]+=parity(p)*v
            powers=[tuple(i-j for i,j in zip(r,x)) for x in counts]
            assert len(set(powers))==len(powers)
            for j in range(5):
                face={x for x in powers if not x[j]}
                left=tuple(sorted({x[:j] for x in face}))
                right=tuple(sorted({x[j+1:] for x in face}))
                assert len(face)==len(left)*len(right)
                coeff[j,0,left]+=parity(p)
                coeff[j,1,right]+=parity(p)
    assert not any(greedy) and not any(coeff.values())
    print('DS'[a]+'DS'[b],len(coeff),'signed face factor counts all zero')

def tree(a,b,p):
    side={}
    for i,s,q in [(0,a,(0,1,2)),(3,b,p)]:
        side.setdefault(q[2],[]).append(i)
        pair=side.setdefault(q[0],[])
        if s:
            pair.append((-1,i+1,i+2))
        else:
            pair.extend([i+1,i+2])
    if len(side)<3:
        return None
    def fold(sign,seq):
        t=seq[0]
        for v in seq[1:]:
            t=(sign,t,v)
        return t
    return fold(-1,[fold(1,seq) for seq in side.values()])

def beta_stats(expr,z):
    # Return sum of frequencies, derivative sign, and log-gamma powers.
    if isinstance(expr,int):
        return z[expr],1,[0]*7
    eps,x,y=expr
    u,s,A=beta_stats(x,z)
    v,t,B=beta_stats(y,z)
    return u+v,-eps*s*t,[A[k]+B[k]+(-eps*u)**k+(-eps*v)**k-
                          (-eps*(u+v))**k for k in range(7)]

def check(a,b):
    cols=[]
    signed=0
    for p in [(0,2,1),(1,0,2),(1,2,0),(2,0,1)]:
        expr=tree(a,b,p)
        total=0
        for pos in combinations(range(6),3):
            z=[1 if i in pos else -1 for i in range(6)]
            h,s,r=beta_stats(expr,z)
            assert h==0 and -s==(-1)**(a+b) and r[1]==0
            assert (r[2],r[4],r[6])==(6,6,6) and r[3]%6==0
            total+=(r[3]//6)**2
        cols.append(total)
        signed+=parity(p)*total
    print('DS'[a]+'DS'[b],*cols,'signed',signed,'log constant',-2*(-1)**(a+b)*signed//20)
    assert signed==160

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    for a,b in product(range(2),repeat=2):
        faces(a,b)
        check(a,b)

def manuscript(a,b):
    # Cross-check Table 1 and cancellation of all powers below six
    # directly by the leaf recursion on the original direction.
    row=[]
    cube=fifth=0
    for p in [(0,2,1),(1,0,2),(1,2,0),(2,0,1)]:
        expr=tree(a,b,p)
        acc=0
        for i in range(6):
            z=[1]*6
            z[i]=-5
            h,s,r=beta_stats(expr,z)
            assert h==0 and -s==(-1)**(a+b)
            vals=[]
            for k in [3,5]:
                t=r[k]+sum(v**k for v in z)
                assert t%2==0
                vals.append(t//2)
            cube+=parity(p)*vals[0]
            fifth+=parity(p)*vals[1]
            acc+=vals[0]**2
        row.append(acc)
    assert cube==fifth==0 and -row[0]-row[1]+row[2]+row[3]==2160
    print('DS'[a]+'DS'[b],*row,'signed',2160,'lower odd sums',cube,fifth)

if __name__=='__main__':
    print('Original Table 1')
    for a,b in product(range(2),repeat=2):
        manuscript(a,b)
