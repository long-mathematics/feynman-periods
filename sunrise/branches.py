"""Enclose continuation of the three scalar Picard--Fuchs solutions.

No torus integrations, elliptic period formulae or sign predictions enter
the propagation. Values are complex balls. Only display is rounded.
"""
from sage.all import QQ, RealBallField, ComplexBallField
from check import zero_bounds

if not __debug__:
    raise RuntimeError("assertions required")

C = ComplexBallField(448)
R = RealBallField(448)
I = C(0, 1)
HALF = C(1)/2
DEG = 320


def evaluate(coeff, step, radius, bound):
    """Sum a jet and its derivative with |a_j| <= bound / radius^j."""
    val, deriv = coeff[-1], C(0)
    for a in reversed(coeff[:-1]):
        deriv = step*deriv + val
        val = step*val + a
    m = len(coeff)
    t = abs(step)/radius
    assert t < 1
    tail = bound*t**m/(1-t)
    dtail = bound/radius*t**(m-1)*(m/(1-t)+t/(1-t)**2)

    def widen(z, err):
        e = R(0).add_error(err)
        return z+C(e,e)
    return widen(val,tail), widen(deriv,dtail)


def start(base, initial, rhs):
    # At 0 and 1 the leading coefficient vanishes simply. For n>=1
    # the sum of the absolute recurrence multipliers is <= 11/9 at
    # zero, <= 1 at one. The first two coefficients satisfy the
    # same geometric majorant |a_n| <= 6*(5/4)^n in all three calls.
    p1, p2 = (9,-10) if base == 0 else (-8,-7)
    a = [initial, (rhs-(base-3)*initial)/p1]
    assert abs(a[0]) < 6 and abs(a[1]) < 6
    for n in range(1,DEG):
        a.append(-((p2*n*(n+1)+base-3)*a[-1]+n*n*a[-2])/(p1*(n+1)**2))
    return evaluate(a, HALF-base, R(4)/5, R(6))


def advance(z, h, data):
    p = z*(z-1)*(z-9)
    b, d = 3*z*z-20*z+9, 3*z-10
    radius = 2*abs(h)
    # For n>=1 the ODE recurrence preserves |a_n| <= M/radius^n.
    test = abs(b)*radius+(abs(d)+abs(z-3)/6)*radius**2+radius**3
    if not test < abs(p):
        assert radius > R(2)**(-12)
        half = advance(z, h/2, data)
        return advance(z+h/2, h/2, half)
    out = []
    for (v,w), rhs in zip(data, (0,0,-6)):
        a = [v,w,(rhs-b*w-(z-3)*v)/(2*p)]
        bound = sum(abs(a[j])*radius**j for j in range(3))
        for n in range(1,DEG-1):
            a.append(-(b*(n+1)**2*a[-1]+(d*(n*(n+1))+z-3)*a[-2]
                       +n*n*a[-3])/(p*((n+1)*(n+2))))
        out.append(evaluate(a,h,radius,bound))
    return out


def follow(data, *vertices):
    z = HALF
    for point in vertices:
        end = C(point)
        data = advance(z, end-z, data)
        z = end
    return data


def close(a,b):
    # Interval consistency, never a proof of exact equality.
    assert a.overlaps(b) and abs(a-b) < R(10)**(-24), (a,b)


def tests(point,data):
    z = C(point)
    p = z*(z-1)*(z-9)
    (u,du),(f,df),(S,dS) = data
    W = p*(u*df-du*f)
    close(W, C(-6*R(3).sqrt()/R.pi()))
    U, F = p*(u*dS-du*S), p*(f*dS-df*S)
    assert R(U.rad()) < R(10)**(-24) and R(F.rad()) < R(10)**(-24)
    return U.imag(), F.real()


def interval_cycles(data):
    # Construct u and f from the two intervals on Y^2=t(t-e_-)(t-e_+)
    # at 1/2. F(q) below is the normalized complete elliptic integral.
    def series(q):
        assert q > 0 and q < 1
        # Coefficients binomial(2j,j)^2/16^j are at most 1.
        a = [C(1)]
        for j in range(1,DEG+1):
            a.append(a[-1]*(2*j-1)**2/(4*j*j))
        return evaluate(a,C(q),R(1),R(1))

    s = R(1)/2
    A, dA = (s*s-6*s-3)/4, (s-3)/2
    d = (A*A-4*s).sqrt()
    e = (d-A)/2
    de = ((A*dA-2)/d-dA)/2
    m = s/e**2
    dm = (1-2*s*de/e)/e**2
    for (v,w), q, dq, k in [(data[0],m,dm,R(3).sqrt()/2),
                            (data[1],1-m,-dm,R(1))]:
        F,dF = series(q)
        close(v,k*F/e.sqrt())
        close(w,k*(dF*dq-F*de/(2*e))/e.sqrt())
    print("PASS: both value/derivative pairs match the real-interval integrals")


def loop_check(base, center):
    x = C(center)
    d = HALF-x
    result = follow(base, x+I*d, x-d, x-I*d, HALF)
    root = R(3).sqrt()
    for j in range(2):
        u,f,S = (row[j] for row in base)
        a,b,c = (row[j] for row in result)
        close(c,S)
        if center == 0:
            close(a,u)
            close(b,f-4*I*u/root)
        else:
            close(b,f)
            close(a,u-3*I*root*f/2)
    print(f"PASS: positive loop around {center}, both jets consistent")


def run():
    lo,hi,_ = zero_bounds()
    base = [start(0,C(1),0), start(1,C(1),0),
            start(0,C(R(lo).union(R(hi))),-6)]
    interval_cycles(base)
    pos = [HALF+I, 2+I]
    def display(ball):
        return 'zero in ball' if ball.contains_zero() else f'{float(ball):.8f}'

    for label, vertices in [('1/2',[]), ('-1',[HALF+I,-1+I,-1]),
                            ('2+i',pos), ('2',pos+[2]), ('10',pos+[10+I,10])]:
        point = vertices[-1] if vertices else HALF
        data = follow(base,*vertices)
        lower = follow(base,*(C(z).conjugate() for z in vertices))
        for row, other in zip(data,lower):
            for v,w in zip(row,other):
                close(v.conjugate(),w)
        U,F = tests(point,data)
        L,G = tests(C(point).conjugate(),lower)
        if label in ('1/2','-1'):
            assert F > 0 and G > 0
        else:
            assert U < 0 and L > 0
        if label == '2':
            assert U < -3*R.pi()/8
            # Match a separate evaluation in the disk of radius 9.
            for value,integer in zip(data[2],(2612149086665525718110138001958250970398258547,
                                               157530804329488880455845509922387053151122316)):
                close(value,C(R(QQ(integer)/10**45).union(R(QQ(integer+1)/10**45))))
        print(f"PASS: {label:>3}  Im[u,S]={display(U)}  Re[f,S]={display(F)}")
    for center in (0,1):
        loop_check(base,center)


if __name__ == "__main__":
    run()
