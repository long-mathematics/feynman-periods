"""Finite independent checks of the polynomial obstruction. Standard Python 3."""
from math import comb, factorial, prod


def valuation(n):
    assert n > 0
    v = 0
    while n % 3 == 0:
        v += 1
        n //= 3
    return v


def triples(n):
    for a in range(n + 1):
        for b in range(n + 1 - a):
            yield a, b, n - a - b


def coefficients(n):
    fac = [factorial(i) for i in range(2*n + 1)]
    for t in triples(n):
        multi = fac[2*n] // prod(fac[n-i] for i in t)
        yield t, multi*prod(comb(n+i, i) for i in t)


def direct(n):
    return comb(2*n, n)*sum(comb(n, j)**2 * 4**(n-j) * comb(2*j, j)
                            for j in range(n+1))


def cubic(n):
    return sum((-1)**(b+c)*comb(n, a)*comb(n-a, b)
               for a,b,c in triples(n) if (3*a+b, 2*c, 2*b+c) == (n,n,n))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    assert cubic(2) == 0 and cubic(8) == 420
    minimum = {}
    for n in range(91):
        total = 0
        for (a, b, c), coeff in coefficients(n):
            assert coeff % (n+1)**2 == 0
            total += coeff * 2**(a+b) * (-1)**c
            minimum[n] = min(minimum.get(n, 10**6), valuation(coeff))
        assert total == direct(n)
        j = n // 4
        assert cubic(n) == (0 if n % 4 else (-1)**j * comb(n, 2*j)*comb(2*j, j))
    print("Coefficient divisibility and both diagonal identities passed for n = 0 to 90.")
    for n in range(2, 273, 3):
        r = valuation(n+1)
        k = (n+1)//3**r
        bound = 3*r + minimum[k-1] + valuation(2*k-1) + 1
        assert valuation(direct(n)) >= bound
    print("Orbit bound passed for all 91 eligible indices through n = 272.")
