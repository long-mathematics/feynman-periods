"""Finite stress cases for the point comparison audit. No analytic or period oracle."""
from fractions import Fraction as F
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def valuation(x):
    assert x
    return (x & -x).bit_length() - 1


def shifted_lines():
    # An odd unit times 2^ell kills exactly the low half of the band.
    tests = 0
    for ell in range(2, 9):
        half = 2**ell
        modulus = half**2
        for unit in (1, 3, -5, 17):
            image = {a * half * unit % modulus for a in range(modulus)}
            assert image == set(range(0, modulus, half))
            assert all((a * half * unit % modulus == 0) == (a % half == 0)
                       for a in range(modulus))
            for d in (-73, -2, 0, 3, 83):
                # Coordinates relative to the shifted generator. Include a lift.
                for a in (0, 1, half-1, modulus-1):
                    for delta in (0, 4*modulus):
                        x = F(2)**(-d-ell)*a*(1 + half*unit + delta)
                        assert x / F(2)**(-d-ell) % modulus == a*(1 + half*unit) % modulus
                tests += 1
    # Moving v=(0,1) for the action [[5,4],[0,1]].
    a, b = 5, 4
    for ell in range(2, 13):
        assert valuation(b) == ell
        a, b = a*a, (a+1)*b
    print(f"Shifted band tests: {tests} passed. Squaring gives valuations 2 through 12.")


def finite_lattices():
    for bits in range(1, 9):
        m = 2**bits
        # Rows (1,0),(1,4) from an integral shear. In the enlarged lattice
        # (1,0),(0,1/4) are the basis, so the second row becomes (1,1).
        kernel = sum(x == 0 and (x + 4*y) % m == 0
                     for x,y in product(range(m), repeat=2))
        assert kernel == min(4,m)
        assert all((x, (x+y) % m) != (0,0) for x,y in product(range(m),repeat=2)
                   if (x,y) != (0,0))
        # Orbit with a trivial third coordinate, Smith exponents 0,2.
        assert kernel*m == 2**(bits + min(bits,2))
        # A primitive relation may need division by its 2-content.
        for x in range(m):
            if 12*x % m == 0:
                assert 4*x % m == 0
    print("Orbit lattice: rank drops mod 2, index 4, joint kernel removed by enlargement.")
    # Fixed coordinates v=(1,0), F=(1,1). Squared cosecant in moving coordinates.
    for j in range(1, 16):
        k = 4**j
        t = F(1, 8**j)
        assert (1+t*t)/(t*t) == 1 + k**3
    print("Mixed frame: exact squared cosecant 1+k^3 at 15 scales.")


def activation():
    count = 0
    for h in range(1,7):
        s = F(1,2**h)
        for x in range(1024):
            v = F(x,32)
            assert (s*v)%1 - (s*int(v))%1 == s*(v%1)
            count += 1
    pairs = 0
    for j in range(1,7):
        m = 2**j
        for d in range(1,j+1):
            b = 2**d
            freqs = list(range(-b//2,b//2)) + list(range(-b//2+1,b//2+1))
            assert all(sum(mu%b == i for mu in freqs) == 2 for i in range(b))
            for y,J in product(range(m),repeat=2):
                assert ((y+J)%m-y-J)%b == 0
                pairs += 1
    print(f"Activation: {count} fractional-part identities, {pairs} carry cases passed.")


def exterior():
    # Check the two-layer exterior identity over Q[x]/(x^3), x=T-1.
    def mul(a,b):
        return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(3))
    def mon(e,v):
        return tuple(F(2)**e*c for c in (1,v,v*(v-1)//2))
    powers = [(0,1), (1,0), (2,2), (0,-2), (3,1)]
    signs = [1,-1,0,-1,1]
    r = len(powers)
    def add(out,s,a,sign):
        out[s] = tuple(x+sign*y for x,y in zip(out.get(s,(0,0,0)),a))
    def operator(z, wedge):
        out = {}
        for s,a in z.items():
            for i in range(r):
                bit = 1 << i
                if bool(s & bit) != wedge:
                    sign = (-1)**((s & (bit-1)).bit_count())
                    add(out,s^bit,a,sign*(1 if wedge else signs[i]))
        return out
    def diagonal(z,sign):
        def entry(s):
            e,v = (sum(pair[t] for i,pair in enumerate(powers) if s & (1<<i))
                   for t in (0,1))
            return mon(sign*e,sign*v)
        return {s:mul(a,entry(s)) for s,a in z.items()}
    def lift(z):
        return diagonal(operator(diagonal(z,-1),True),1)
    target = {}
    for sign,p in zip(signs,powers):
        add(target,0,mon(*p),sign)
    for s in range(2**r):
        z = {s:(1,0,0)}
        out = operator(lift(z),False)
        for t,a in lift(operator(z,False)).items():
            add(out,t,a,1)
        assert {i:a for i,a in out.items() if any(a)} == {s:target[0]}
    print("Exterior identity: all 32 columns passed in Q[x]/(x^3).")


def orders():
    checks = 0
    for h in range(1,9):
        for r0 in range(h):
            for d,A in product(range(1,21), (1,2,7,13)):
                n = d*A
                assert sum(comb(j+r0-1,r0) for j in range(1,n+1)) == comb(n+r0,r0+1)
                assert comb(n+r0,r0+1) <= comb(n+h-1,h) <= A**h*comb(d+h,h)
                checks += 1
    print(f"Jet inequalities: {checks} cases including rank zero passed.")
    for h in (4,6):
        # Illustrative C=1 and lambda=1/64. No estimate of actual input constants.
        A = 257
        d = A**h+1
        assert (A*d-256*d)*comb(d+h,h) > comb(A*d+h-1,h)
    print("Strict mean-order contradictions at h=4,6 with illustrative parameters.")


if __name__ == "__main__":
    shifted_lines()
    finite_lattices()
    activation()
    exterior()
    orders()
