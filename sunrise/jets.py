"""Exact tests for the full derivative ideal in the equal-mass paper.

Run in SageMath's Python environment. The symbolic differential tests use a
free jet, before imposing the differential equation. Independence of the
first two entries is a theorem of the paper and is not a computational test.
"""
from sage.all import QQ, PolynomialRing, QuadraticField, factorial, matrix, vector

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def coefficients(a, r):
    """Coefficients of X[r+2], X[r+1], X[r], X[r-1] and the unit."""
    return (a*(a-1)*(a-9), (r+1)*(3*a**2-20*a+9),
            r*(r+1)*(3*a-10)+a-3, r**3, 6*int(r == 0))


def differentiate(limit):
    # Maps jet indices to polynomials in s. Index -1 denotes the unit.
    R = PolynomialRing(QQ, 's')
    s = R.gen()
    p = s*(s-1)*(s-9)
    values = {2: p, 1: p.derivative(), 0: s-3, -1: R(6)}
    for r in range(limit+1):
        expected = {}
        for i, c in zip([r+2, r+1, r, r-1, -1], coefficients(s, r)):
            expected[i] = expected.get(i, 0) + c
        assert values == {i: c for i, c in expected.items() if c}
        # d( f(s) X_i ) = f'(s) X_i + f(s) X_(i+1).
        nxt = {}
        for i, f in values.items():
            if f.derivative():
                nxt[i] = nxt.get(i, 0) + f.derivative()
            if i >= 0:
                nxt[i+1] = nxt.get(i+1, 0) + f
        values = {i: c for i, c in nxt.items() if c}
    print(f"PASS: independently differentiated the inhomogeneous equation through r={limit}")


def series(a, n):
    # Work in the three-dimensional space with coordinates (1, X0, X1).
    F = a.parent()
    v = [vector(F, [1,0,0]), vector(F, [0,1,0]), vector(F, [0,0,1])]
    jets = [v[1], v[2]]
    rows = []
    for r in range(n-1):
        p, q, h, k, b = coefficients(a, r)
        row = [F(0)]*(n+1)
        row[r:r+3] = [h,q,p]
        if r > 0:
            row[r-1] = k
        rows.append(row)
        prev = jets[r-1] if r else v[0]
        jets.append(-(q*jets[r+1]+h*jets[r]+k*prev+b*v[0])/p)
    M = matrix(F, rows)
    assert M.rank() == n-1
    assert M[:,2:].det() == (a*(a-1)*(a-9))**(n-1)
    assert (M*matrix(F,jets)).rows() == [-6*v[0]]+[0*v[0]]*(n-2)
    # Independently substitute each coordinate as a formal Taylor series.
    R = PolynomialRing(F, 't')
    t = R.gen()
    s = t+a
    p = s*(s-1)*(s-9)
    for j in range(3):
        f = R([value[j]/factorial(i) for i, value in enumerate(jets)])
        residual = (p*f.derivative()).derivative() + (s-3)*f + 6*int(j == 0)
        assert residual % t**(n-1) == 0
    return jets


def specializations():
    K = QuadraticField(-7, 'w')
    cases = [QQ(a) for a in [-5, QQ(1)/2, 2, 3, 4, 10]] + [(7+K.gen())/2]
    for a in cases:
        jets = series(a, 32)
        if a == 2:
            assert 14*jets[2]+19*jets[1]+jets[0] == vector(QQ,[6,0,0])
    assert all(coefficients(QQ(a),r)[0] == 0 for a in [0,1,9] for r in range(31))
    print("PASS: order 32 at 7 algebraic parameters, including CM, a cut point and a nonreal point")
    print("PASS: full triangular minor, all three Taylor residuals, relation at 2 and excluded pivots")


def comparison():
    # Matrix convention under a pure translation. M is inverse comparison.
    R = PolynomialRing(QQ, names='u,v,x,y,b,c,d,e')
    u,v,x,y,b,c,d,e = R.gens()
    M = matrix(R, [[1,x,y],[0,b,c],[0,d,e]])
    X = matrix(R, [[0,u,v],[0,0,0],[0,0,0]])
    assert X*X == 0
    assert (-X*M).row(0) == vector(R,[0, -u*b-v*d, -u*c-v*e])
    assert (-X*M)[1:,:] == 0
    J = matrix(R, [[f.derivative(t) for t in (u,v)] for f in (-X*M).row(0)[1:]])
    assert J.det() == M.det() == b*e-c*d
    print("PASS: inverse-frame derivative has full translation determinant and fixed lower rows")


if __name__ == '__main__':
    differentiate(80)
    specializations()
    comparison()
