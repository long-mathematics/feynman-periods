"""Independent finite checks for the sparse reconstruction manuscript.
Python 3.10+. Standard library and SciPy. No network, no file inputs.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import exp, factorial, log, pi, prod, sqrt
from scipy.integrate import quad


def skew_test():
    # f=x^-2+2x^-1+1+4x. The critical log-coordinate is zero.
    weights = {-2: 1, -1: 2, 0: 1, 1: 4}
    mass = sum(weights.values())
    def moment(k):
        return Q(sum(a**k*w for a, w in weights.items()), mass)

    assert moment(1) == 0
    var, k3 = moment(2), moment(3)
    k4 = moment(4)-3*var**2
    real = 5*k3**2/(24*var**3) - k4/(8*var**2)
    table = {0: 1}
    errors = []
    for n in range(1, 513):
        new = Counter()
        for i, v in table.items():
            for a, w in weights.items():
                new[i+a] += w*v
        table = new
        if n not in (128, 256, 512):
            continue
        def integrand(y):
            v = sum(w*exp(a*y) for a, w in weights.items())/mass
            return exp(-n*log(v))
        # The omitted tails are bounded using 4 exp(y) and exp(-2y).
        tail = (2*exp(-8))**n/n + (8*exp(-16))**n/(2*n)
        assert tail < 1e-100
        val, err = quad(integrand, -8, 8, points=[-0.5,0,0.5],
                        epsabs=1e-13, epsrel=1e-13)
        assert err < 1e-11
        r = n*(val*sqrt(n*var/(2*pi))-1)
        c = n*(table[0]/mass**n*sqrt(2*pi*n*var)-1)
        errors.append(max(abs(r-float(real)), abs(c+float(real))))
        print(f"n={n}, relative correction times n: real {r:.8f}, torus {c:.8f}")
    print(f"Predicted limits: {real} and {-real}")
    assert errors[-1] < 0.001 and errors[-1] < errors[1] < errors[0]


def triangle_test():
    dist = Counter({(0,0):1})
    for n in range(31):
        m = n//3
        assert dist[0,0] == (0 if n%3 else factorial(n)//factorial(m)**3)
        new = Counter()
        for (x,y), count in dist.items():
            for dx,dy in ((2,0),(0,2),(-2,-2)):
                new[x+dx,y+dy] += count
        dist = new
    print("Doubled triangular support: all coefficients through n=30 passed.")


def graph_test():
    # K4. Count partitions of labeled copies recursively, independently of tree powers.
    edges = list(combinations(range(4),2))
    def rank(indices):
        comp = list(range(4))
        for e in indices:
            u,v = edges[e]
            comp = [comp[u] if i == comp[v] else i for i in comp]
        return 4-len(set(comp))
    trees = [t for t in combinations(range(6),3) if rank(t)==3]
    def partitions(rem):
        if not any(rem):
            return 1
        pivot = next(i for i in range(6) if rem[i])
        total = 0
        for tree in trees:
            if pivot in tree and all(rem[i] for i in tree):
                ways = prod(rem[i] for i in tree if i != pivot)
                total += ways*partitions(tuple(x-(i in tree) for i,x in enumerate(rem)))
        return total
    h = sum(prod(Q(1,2*rank(p[:j])-j) for j in range(1,6))
            for p in permutations(range(6)))
    assert h == 84
    for n in (1,2):
        c = sum(all(sum(i in t for t in ts)==n for i in range(6))
                for ts in product(trees,repeat=2*n))
        m = partitions((n,)*6)
        assert m*factorial(2*n) == c*factorial(n)**6
        print(f"K4: H={h}, n={n}, M={m}, CT={c}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    triangle_test()
    skew_test()
    graph_test()
