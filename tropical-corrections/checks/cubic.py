"""Independent cubic check by summing unordered blocks, with no rank-word scores."""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm

# Higher neighbours, taken from the Periods ancillary file of arXiv:1603.04289v2.
records={30:"2345 34a 68 79 678 79 a 9a a",
         36:"2345 368 79 567 8a 9a 89 a a",
         31:"2345 349 67 8a 678 9a 9a 9a",
         35:"2345 369 78 568 79 7a a 9a a"}

def evaluate(edges):
    m=len(edges)
    full=2**m-1
    L=lcm(*range(1,m//2+1))
    r=[0]*(full+1)
    F=[1]+[0]*full
    G=[0]*full+[1]
    labels=[tuple(range(11))]+[None]*full
    for s in range(1,full+1):
        e=s&-s
        x,y=edges[e.bit_length()-1]
        p=labels[s-e]
        i,j=p[x],p[y]
        labels[s]=p if i==j else tuple(i if z==j else z for z in p)
        r[s]=r[s-e]+(i!=j)
    del labels
    w=[2*r[s]-s.bit_count() for s in range(full+1)]
    assert w[full]==0 and min(w[1:full])>0
    for s in range(1,full+1):
        t=s
        mass=0
        while t:
            mass+=F[s-(t&-t)]
            t&=t-1
        if s!=full:
            F[s]=mass*(L//w[s])
    H=Q(mass,L**(m-1))
    two=three=0
    for s in range(full-1,-1,-1):
        rem=[1<<i for i in range(m) if not s>>i&1]
        if s:
            G[s]=sum(G[s+e] for e in rem)*(L//w[s])
        inc=[i for i in rem if r[s+i]>r[s]]
        for i,j in combinations(inc,2):
            u=s+i+j
            if r[u]==r[s]+1:
                two+=F[s]*G[u]*(3*(w[s]+1)+1)
        for i,j,k in combinations(rem,3):
            u=s+i+j+k
            d=r[u]-r[s]
            if d==1:
                choices=r[s+i]+r[s+j]+r[s+k]-3*r[s]
            elif d==2:
                choices=(r[u-i]==r[u])+(r[u-j]==r[u])+(r[u-k]==r[u])
            else:
                continue
            if choices>=2:
                three+=F[s]*G[u]*(36 if choices==2 else 78)
    C=(Q(two,L**(m-2))-Q(three,12*L**(m-3)))/H
    return H,C,sum(s.bit_count()==4 and x<4 for s,x in enumerate(r))

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    assert evaluate(list(combinations(range(4),2)))[:2]==(84,Q(30,7))
    for k,code in records.items():
        E=[(i,int(j,16)) for i,row in enumerate(code.split(),1) for j in row]
        for v in range(1,11):
            H,C,f=evaluate([e for e in E if v not in e])
            print(k,v,H,C,f,flush=True)
            assert (H,C)==((Q(1724488,3),Q(1928220,215561)) if k in (30,36)
                          else (536760,Q(39272,4473)))
