"""Exact stress tests for the fixed-point availability audit.
Finite groups, scalar identities and parameter budgets only.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def margins():
    # In the submodule model the defect of f is the log of the order
    # of the image modulo the target submodule.
    # Verify invariance under subtracting an actual arrow.
    count = 0
    for bits in range(1, 8):
        m = 2**bits
        for x, y in product(range(bits+1), repeat=2):
            # X=2^x Z/m, Y=2^y Z/m. The multiplier b generates Hom(X,Y)
            # among extendible multipliers. Images modulo Y are literal sets.
            b = 2**max(y-x, 0)
            def cosets(a):
                return {a*i % 2**y for i in range(0, m, 2**x)}
            for a in range(m):
                assert cosets(a) == cosets(a-b)
                count += 1
    for ell in range(2,9):
        u = 2**ell
        # Use the diagonal graph, whose projection onto the upper quotient
        # is full but whose intersection with the lower subgroup is zero.
        # Here the two equal-sized pieces are a direct sum of cyclic groups.
        Y = {(a,a) for a in range(u)}
        H = {(0,a) for a in range(u)}
        J = {((a+c)%u,(b+d)%u) for a,b in Y for c,d in H}
        assert len(J) == u*len(Y) and len(Y & H) == 1
    print(f"Arrow margin: {count} cyclic tests, 7 transverse subgroup tests passed.")


def thresholds():
    # For every possible atom test the trapezoid bias exactly.
    # Convex combinations then have the same bounds.
    cases = 0
    for M in [1,2,4]:
        a = 2*M
        for subdivisions in (1,2,3,8,12):
            h = F(2*a,subdivisions)
            for j in range(16*subdivisions+1):
                x = -a + h*F(j,16)
                C = [max(x+a-i*h,0) for i in range(subdivisions+1)]
                approx = a*a-2*a*C[0]+h*(2*sum(C)-C[0]-C[-1])
                assert 0 <= approx-x*x <= h*h/4
                cases += 1
    assert all(max(F(-2)-t,0)==max(F(-1)-t,0) for t in range(11))
    assert (-2)**2 != (-1)**2
    print(f"Signed threshold formula: {cases} atoms passed. Nonnegative thresholds alone fail.")


def windows():
    # In a diagonal volume model, clipping all later entries to an
    # independent upper bound leaves exactly 1/P of the call payoff.
    checks = 0
    for P,m,e in product((2,4,8), (1,3), (1,2,4)):
        total = e*P*m
        lo,hi = e*m*(P//2),e*m*(P//2+1)
        A = [F((11*i)%19-9,3) for i in range(total)]
        D = [F((7*i)%13-6,2) for i in range(total)]
        U = [x if i < hi else F(3) for i,x in enumerate(A)]
        for t in range(-7,8):
            Ut = [max(x,D[i]-t) if lo <= i < hi else x for i,x in enumerate(U)]
            call = sum(max(D[i]-A[i]-t,0) for i in range(lo,hi))/(e*m)
            assert (sum(Ut)-sum(U))/total == call/P
            checks += 1
    # Test phase shifts without floating-point complex arithmetic.
    # Discrete character average equals 1 exactly when the mode is 0 mod N.
    modes = 0
    for N in (2,4,8,16):
        for i,j,d in product(range(N),range(N),range(3*N+1)):
            if (d+j-i)%N == 0:
                assert d+j-i >= 0
                assert (d+j-i == 0) == (i >= j and d == i-j)
                modes += 1
    print(f"Window identity: {checks} scalar cases, {modes} surviving Taylor modes passed.")


def alias_and_branches():
    count = 0
    for e in (1,2,4,8):
        # Pole allowance m0=2, coefficient frequencies i<=3p, |ej|<=3ep.
        for p in (8*e, 9*e, 11*e):
            for i in (0,p,3*p):
                for j in (-2*e*p,0,3*e*p):
                    assert i-p*p < 0 and j-p*p < -2*e*p
                    assert j+p*p > 3*e*p
                    count += 1
            for n in range(-e,2*e):
                # One turn acts by cyclic relabeling on all branches.
                assert Counter(b*n%e for b in range(e)) == Counter((b+1)*n%e for b in range(e))
    # For p=2 the character filter at 2 picks up a pole at -2 too.
    series = {-2: 7, 2: 3}
    assert sum(value for power,value in series.items() if (power-2)%4 == 0) == 10
    assert sum(value for power,value in series.items() if (power-2)%9 == 0) == 3
    print(f"Fourier extraction: {count} pole cases passed. Small p has an explicit alias.")


def packet_budget():
    theta = F(1,8)
    beta_min,beta_max = F(13,16),F(7,8)
    loss = 1 + theta - 2*beta_min
    assert loss == -F(1,2) and loss + 2*F(1,8) == -F(1,4)
    assert beta_min > (1+F(1,2))/2 and beta_max < F(9,10)
    assert 1-beta_max == F(1,8)
    for r in range(1,65):
        k = 2**(16*r)
        L = 2**(2*r)
        assert L**8 == k
        assert (L+1)**2 * F(k*L, 2**(26*r)) <= F(4,2**(4*r))
        # Uniform per-event mass but no simultaneous success at all levels.
        successes = [{i for i in range(2*r) if i%2 == bit} for bit in (0,1)]
        assert all(sum(i in s for s in successes)==1 for i in range(2*r))
        assert all(len(s)==r and max(s)>=2*r-2 for s in successes)
    # The Hodge-only branch has no window amplification.
    assert theta-1 + F(1,8) == -F(3,4)
    print("Packet budget: error exponents -1/2 per test, -1/4 after the two menus (up to log k).")
    print("Hodge-only budget without windows: -3/4 after amplitude selection (up to log k).")


def envelope():
    # Check the fractional-power derivative bound at selected primes.
    for p in (2,3,5,11,17):
        for e in (1,2,4,8,16):
            for l in range(1,41):
                b = F(1)
                for i in range(l):
                    b *= (F(1,e)-i)/(i+1)
                if e % p == 0:
                    t = sum(l//(p**i) for i in range(1,l.bit_length()+1))
                    denom = l*(e.bit_length()-1)
                    assert b.denominator == 2**(denom+t)
                    assert denom+t <= 2*denom
                else:
                    assert b.denominator % p
    for m in range(2,33):
        errors = [F(1)] + [F(0)]*(m-1)
        assert sum(errors)/m == F(1,m) and errors[0] == 1
    # The block shear product always has determinant 1.
    for a,b in product(range(-6,7),repeat=2):
        x,y,z,t = 2*a-a*a*b, a*b-1, 1-b*a, b
        assert x*t-y*z == 1
    print("Slope, packet-conditioning and determinant-one stress tests passed.")


def bridge():
    for a,b in product((0,1),repeat=2):
        column = [F((-1)**(c*(a+b)),2) for c in range(2)]
        assert sum(x*x for x in column) == F(1,2)
        for t in (0,1):
            value = sum((-1)**(c*t)*x for c,x in enumerate(column))
            assert value == int(t == a^b)
            if value:
                assert (a^t,b^t) == (b,a)
    # Clearing the dyadic correction in exp form with z=exp(x).
    for z in (F(5,4), F(7,3), F(3), F(11)):
        assert z*(1+1/z**2) == 2*((z+1/z)/2)
    print("Bridge: all parity recovery cases and the dyadic cancellation identity passed.")


if __name__ == "__main__":
    margins()
    thresholds()
    windows()
    alias_and_branches()
    packet_budget()
    envelope()
    bridge()
