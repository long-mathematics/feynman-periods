"""Second exact test of the local integral. Scale all gamma arguments
simultaneously and extract the linear term, without differentiating first.
Python 3.10+ standard library."""
from fractions import Fraction as F
from itertools import permutations, combinations, product
from math import prod, factorial

def ratio(a,b,p,x,B):
    # Return multisets of arguments in numerator and denominator.
    sides={}
    top=[]
    bottom=[B]
    for path,labels,(u,v,w) in [(a,(0,1,2),x[:3]),(b,p,x[3:])]:
        sides.setdefault(labels[2],[]).append(u)
        seg=sides.setdefault(labels[0],[])
        if path:
            seg.append(v+w-B)
            top.extend([B-v,B-w])
            bottom.append(2*B-v-w)
        else:
            seg.extend([v,w])
    if len(sides)<3:
        return None
    for entries in sides.values():
        top.extend(entries)
        top.append(B-sum(entries))
        bottom.append(sum(entries))
    assert len(top)-len(bottom)==5 and sum(top)==sum(bottom)
    assert 0 not in top+bottom
    return top,bottom

def replay(a,b):
    B=101
    q=2+a+b
    # Every proper nonempty subset sum is nonzero modulo B.
    seed=(1,2,3,4,5,q*B-15)
    sums=[F(0)]*8
    for p in permutations(range(3)):
        sign=(-1)**sum(i>j for i,j in combinations(p,2))
        for x in permutations(seed):
            g=ratio(a,b,p,x,B)
            if g is None:
                continue
            top,bottom=g
            r=F(sign*prod(bottom),factorial(6)*prod(top))
            # c[k] multiplies zeta(k) in log Gamma with leading poles removed.
            c={k:F((-1)**k*(sum(i**k for i in top)-sum(i**k for i in bottom)),k)
               for k in range(2,7)}
            # Use zeta(4)=2/5 zeta(2)^2, zeta(6)=8/35 zeta(2)^3.
            for i,t in enumerate((1,c[2],c[3],c[2]**2/2+F(2,5)*c[4],
                                  c[5],c[2]*c[3],F(8,35)*c[6]+F(2,5)*c[4]*c[2]+c[2]**3/6)):
                sums[i]+=r*t
            sums[7]+=r*c[3]**2/2
    print('DS'[a]+'DS'[b],*[str(x) for x in sums[:7]],sums[7]/B)
    assert sums==[0]*7+[16*B*(-1)**(a+b)]
if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    for a,b in product(range(2),repeat=2):
        replay(a,b)
