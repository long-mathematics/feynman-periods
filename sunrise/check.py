"""Exact algebra checks for the equal-mass, two-dimensional sunrise draft."""
from sage.all import QQ, PolynomialRing, binomial, prime_range

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def geometry():
    R = PolynomialRing(QQ, names=('s', 'x', 'y'))
    s, x, y = R.gens()
    a = x+y
    t = (a+1-s)/a
    Y = t*(1-t)*(x-y)/2
    F = (1+a)*(a+x*y)-s*x*y
    P = t**3+(s*s-6*s-3)*t*t/4+s*t
    jac = t.derivative(x)*Y.derivative(y)-t.derivative(y)*Y.derivative(x)
    assert jac*F == Y**2-P
    assert (s-1+2*Y/t)/(2*(1-t)) == x
    assert (s-1-2*Y/t)/(2*(1-t)) == y
    # Blow-up at (0,0), strict transform on exceptional line x=0.
    assert (F(x=x, y=x*y)//x)(x=0) == 1+y
    print("PASS: blow-up chart, inverse map and two-form Jacobian")


def operator():
    R = PolynomialRing(QQ, names=('s', 'x'))
    s, x = R.gens()
    p = s*(s-1)*(s-9)
    A = (s*s-6*s-3)/4
    P = x**3+A*x*x+s*x
    disc = 16*s*s*(A*A-4*s)
    assert disc == s*s*(s-1)**3*(s-9)
    assert (16*(A**2-3*s))**3 == ((s-3)*(s**3-9*s**2+3*s-3))**3
    B = ((s*s-2*s+9)*x*x-(s*s-6*s+21)*x**3)/2-2*(s-3)*x**4
    Ps = P.derivative(s)
    assert (3*p*Ps**2/4-(p*Ps).derivative(s)*P/2+(s-3)*P**2
            == B.derivative(x)*P-3*B*P.derivative(x)/2)
    # L_s[h(s) f(t(s))] = h(s) (L_t f)(t(s)).
    h, t = -9/s, 9/s
    assert p*t.derivative(s)**2 == p(s=t)
    assert ((p*h*t.derivative(s)).derivative(s)+p*h.derivative(s)*t.derivative(s)
            == h*p.derivative(s)(s=t))
    assert (p*h.derivative(s)).derivative(s)+(s-3)*h == h*(t-3)
    print("PASS: discriminant, j, exact differential and reciprocal operator")


def boundary():
    R = PolynomialRing(QQ, names=('t', 'K', 'V'))
    t, K, V = R.gens()

    def D(f):
        return t*f.derivative(t)+V*f.derivative(K)+t*t*K*f.derivative(V)

    Y = K**3
    assert D(D(D(D(Y)))) == t*t*(10*D(D(Y))+20*D(Y)+12*Y)-9*t**4*Y
    assert D(D(D(Y)))(t=0,V=-1) == -6
    n = PolynomialRing(QQ, 'n').gen()
    assert 10*(2*n+2)**2-20*(2*n+2)+12 == 4*(10*n*n+10*n+3)
    print("PASS: symmetric cube relation and endpoint term -6")


def recurrences():
    # u(s) = average of (1-s*T/9)^(-1) over the two-torus.
    a = [sum(binomial(n,j)**2*binomial(2*j,j) for j in range(n+1))/QQ(9)**n
         for n in range(81)]
    assert a[0] == 1 and 9*a[1] == 3
    for n in range(1,80):
        assert 9*(n+1)**2*a[n+1]-(10*n*n+10*n+3)*a[n]+n*n*a[n-1] == 0
    # S = S(0)*u + v. Check the constant source and Wronskian.
    v = [QQ(0), -QQ(2)/3]
    for n in range(1,80):
        v.append(((10*n*n+10*n+3)*v[n]-n*n*v[n-1])/(9*(n+1)**2))
    assert 9*v[1] == -6
    R = PolynomialRing(QQ, 'z')
    z = R.gen()
    U, V = R(a), R(v)
    p = z*(z-1)*(z-9)
    W = p*(U*V.derivative()-V*U.derivative())
    assert (W.derivative()+6*U) % (z**80) == 0
    print("PASS: torus moments and Wronskian through degree 79")


def examples():
    def j(t):
        return QQ(((t-3)*(t**3-9*t*t+3*t-3))**3)/((t-9)*(t-1)**3*t*t)
    assert j(2) == -QQ(15625)/28 and j(4) == QQ(357911)/2160
    assert j(2).valuation(7) < 0 <= j(4).valuation(7)
    assert j(3) == 0
    ps = list(prime_range(11,1000))
    for p in ps:
        d = j(9-p).denominator()
        assert j(9-p).valuation(p) == -1 and d.prime_divisors()[-1] == p
    print(f"PASS: j(2)={j(2)}, j(4)={j(4)}, j(3)=0 and {len(ps)} primes")


def zero_bounds():
    # Rational lower sums on [0,1] for both factors at zero momentum.
    R = PolynomialRing(QQ, 'x')
    x = R.gen()
    M, N = 470, 80
    h = (2-x-x*x)/3
    # Geometric sum by exact polynomial division.
    D = (1-h**(M+1)) // (1+x+x*x)
    assert D*(1+x+x*x) == 1-h**(M+1)
    P = R.zero()
    for j in range(M,0,-1):
        P = (P+QQ(1)/j)*(1-x)/2
    L = P(0)-P
    # 2 * integral D*(2*L - log x), with exact logarithmic moments.
    lo = 4*(D*L).integral()(1)+2*sum(c/QQ(i+1)**2 for i,c in enumerate(D.list()))
    hi = lo+6*(QQ(2)/3)**(M+1)+4*QQ(2)**(-M)
    assert 0 < lo < hi < 6
    return lo, hi, N


def enclosures():
    lo, hi, N = zero_bounds()
    # Evaluate truncated Taylor sums at the endpoints. All coefficients
    # of the dependence on c_0 are positive by the torus formula.
    def sums(c0):
        c = [c0, (c0-2)/3]
        for j in range(1,N):
            c.append(((10*j*j+10*j+3)*c[j]-j*j*c[j-1])/(9*(j+1)**2))
        return (sum(c[j]*2**j for j in range(N+1)),
                sum(j*c[j]*2**(j-1) for j in range(1,N+1)))
    a, b = sums(lo)
    A, B = sums(hi)
    r = QQ(2)/9
    A += 6*r**(N+1)/(1-r)
    B += QQ(6)/9*r**N*((N+1)/(1-r)+r/(1-r)**2)
    for name, lower, upper in [('S(2)',a,A), ("S'(2)",b,B)]:
        unit = 10**45
        z = (lower*unit).floor()
        assert 0 < lower < upper < QQ(z+1)/unit
        print(f"{name} in [{z}, {z+1}] * 10^-45")


if __name__ == '__main__':
    geometry()
    operator()
    boundary()
    recurrences()
    examples()
    enclosures()
