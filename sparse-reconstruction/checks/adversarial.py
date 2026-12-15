"""Extra stress tests. Standard Python 3.10+ and scipy. Run without -O."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations
from math import exp, expm1, pi, sqrt, factorial
from scipy.integrate import quad


def powers(coefs, cutoff=384):
    """Exact univariate integer powers with lowest degree -len(coefs)//2 rounded up."""
    a = [1]
    values = {}
    for n in range(1,cutoff+1):
        b = [0]*(len(a)+len(coefs)-1)
        for i,c in enumerate(coefs):
            if c:
                for j,v in enumerate(a):
                    b[i+j] += c*v
        a = b
        if n in (96,192,384):
            values[n] = a[n*(len(coefs)//2)]
    return values


def matched_saddles():
    # Periods 2 and 1, variances 1 and 1/4, common exponential base 8.
    a,b = powers([4,0,4]),powers([1,6,1])
    # Common base 147, variance 4. The first change is in degree six.
    g = [21]*7
    delta = [1,-6,15,-20,15,-6,1]
    f = [a+b for a,b in zip(g,delta)]
    assert [sum(c*(j-3)**k for j,c in enumerate(delta)) for k in range(7)] == [0]*6+[720]
    u,v = powers(f),powers(g)
    for n in sorted(a):
        x = Q((a[n]-b[n])*n,8**n)*sqrt(2*pi*n)/2
        y = Q((u[n]-v[n])*n*n,147**n)*sqrt(8*pi*n)
        print(f"n={n} scaled differences: {x:.9f} (limit -3/8), {y:.9f} (limit -5/3136)")
    assert abs(x+3/8)<0.001 and abs(y+5/3136)<0.00002


def fractional_pole():
    # (K_f-K_g)/sqrt(t) with u=sqrt(t)*x
    for t in (1e-2,1e-4,1e-6):
        def fun(u):
            return exp(-u*u-t**1.5/u)*(-expm1(-sqrt(t)*u))/(sqrt(t)*u)
        edges = [0,t**1.5, t, sqrt(t),1.,9.]
        value = sum(quad(fun,a,b,epsabs=1e-13,epsrel=1e-12)[0]
                    for a,b in zip(edges,edges[1:]))
        print(f"t={t:g} Laplace difference / sqrt(t) = {value:.9f} (limit {sqrt(pi)/2:.9f})")
    assert abs(value-sqrt(pi)/2)<0.0003


def periodic_simplex():
    # Pull back x+y+z+(xyz)^(-2) by (x,y,z) -> (x^5 y,y,z).
    atoms = ((5,1,0),(0,1,0),(0,0,1),(-10,-4,-2))
    d = Counter({(0,0,0):1})
    for n in range(43):
        m,r = divmod(n,7)
        expected = 0 if r else factorial(7*m)//(factorial(2*m)**3*factorial(m))
        assert d[0,0,0] == expected
        new = Counter()
        for (a,b,c),count in d.items():
            for x,y,z in atoms:
                new[a+x,b+y,c+z] += count
        d = new
    print("Skew 3D simplex (support index 5, period 7): returns through n=42 passed.")


def wheel():
    # W4: four spokes, four rim edges.
    edges = [(4,i) for i in range(4)] + [(i,(i+1)%4) for i in range(4)]
    full = 255
    def rank(mask):
        comp = [{i} for i in range(5)]
        for k,(x,y) in enumerate(edges):
            if mask>>k & 1:
                a,b = (next(s for s in comp if i in s) for i in (x,y))
                if a!=b:
                    a.update(b)
                    comp.remove(b)
        return 5-len(comp)
    h = [2*rank(m)-m.bit_count() for m in range(256)]
    assert min(h[1:full])>0 and h[full]==0
    trees = [m for m in range(256) if m.bit_count()==rank(m)==4]
    @cache
    def hp(m):
        if not m:
            return Q(1)
        return sum(hp(m^b) for b in (1<<j for j in range(8)) if b&m)/(h[m] or 1)
    sectors = Counter()
    for order in permutations(range(8)):
        pref,den = 0,1
        for j in order[:-1]:
            pref |= 1<<j
            den *= h[pref]
        sectors[den]+=1
    assert sum(Q(n,d) for d,n in sectors.items())==hp(full)
    # Labeled doubled edges. Enumerate all labeled trees and exact covers recursively.
    all_trees = {t-sub+(sub<<8) for t in trees for sub in range(256) if sub&t==sub}
    by_edge = [[t for t in all_trees if t>>i&1] for i in range(16)]
    @cache
    def covers(mask):
        if not mask:
            return 1
        return sum(covers(mask^t) for t in by_edge[(mask & -mask).bit_length()-1] if t&mask==t)
    # Ordered pairs of ordinary trees tabulated by ternary incidence vector.
    code = {t:sum(3**j for j in range(8) if t>>j&1) for t in trees}
    pairs = Counter(code[a]+code[b] for a in trees for b in trees)
    c1 = pairs[(3**8-1)//2]
    c2 = sum(n*pairs[3**8-1-k] for k,n in pairs.items())
    m1,m2 = covers(full),covers(65535)
    assert 2*m1==c1 and 24*m2==2**8*c2
    print(f"W4: H={hp(full)} M1={m1} M2={m2} CT1={c1} CT2={c2}")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    matched_saddles()
    fractional_pole()
    periodic_simplex()
    wheel()
