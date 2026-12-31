"""Small exact tests of example.md, using only the standard library."""
from fractions import Fraction as F

R, Y, L = F(3, 2), F(1, 32), F(9, 8)


def require(test):
    if not test:
        raise ValueError("failed certificate")


def add(*args):
    out = [F(0)] * max(map(len, args))
    for p in args:
        for i, x in enumerate(p):
            out[i] += x
    return out


def mul(*args):
    p = [F(1)]
    for q in args:
        out = [F(0)] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i+j] += a*b
        p = out
    return p


def scale(c, p):
    return [c*a for a in p]


def diff(p):
    return [i*p[i] for i in range(1, len(p))]


def integral(p, a, b):
    return sum(x*(b**i - a**i)/i for i, x in enumerate(p, 1))


def geometry(y=Y, mass=F(99, 64), bounds=(F(1, 8), F(1, 6),
                                         F(9, 10), F(1), F(11, 10))):
    a0, a1, b0, b1, c1 = bounds
    require(0 < a0 < a1 and 3*a1*a1 < 1 < 3*b0*b0 and b0 < b1 < c1 < R)
    require(2*integral([0, F(5, 4), 0, F(-1, 2)], F(0), R) == mass)
    phi = lambda r: (r*r-1)**2/16 - F(25, 256)
    ap = lambda r: (r**3-r)/4 + y
    require(phi(R) == 0 and F(5, 4)-R*R/2 > 0)
    require(ap(a0) > 0 > ap(a1) and ap(b0) < 0 < ap(b1))
    require(b1 == 1 and ap(b1)-2*y < 0 < ap(c1)-2*y)
    require(phi(c1)+y*c1 < phi(F(0)))


def derivatives():
    g = F(1, 100)
    require((F(3, 32))**2 < g)
    require(2*F(3, 16) < 1 and 2*2**2+8*F(3, 16) <= 10)
    require(6*2*8 <= 96)
    require(5*g**4 < F(1, 10**6))
    pmin, pmax = F(99, 100), F(101, 100)
    a, b = F(1, 10000), F(1, 100)
    require(20*g**3+50*g**4 < a)
    require(60*g**2+600*g**3+480*g**4 < b)
    require(1/(2*pmax**2)-a/(8*pmin**3) > F(48, 100))
    require((3*a/2+b/8)/pmin**4+3*a*a/(8*pmin**5) < F(1, 100))
    require(F(7, 10)**2 < F(1, 2) and F(7, 10)/(16*pmax) > Y)


def residual(sign=1, jacobian=True, cubic_factor=3):
    # On the two intervals use the polynomial without the positive part.
    s = [0, 1]
    centered = [F(-1, 2), 1]
    u = mul([-1, 2], [-1, 2])
    phi = add(scale(F(1, 16), u), [F(-25, 256)])
    g = mul(add(u, [F(-1, 16)]), add([F(1, 4)], scale(-1, u)))
    h = mul(g, g, g, g, g)
    z = add(s, h)
    dz = diff(z) if jacobian else [F(1)]
    left = (F(1, 4), F(3, 8))
    right = (F(5, 8), F(3, 4))

    def both(p):
        return integral(p, *left) + integral(p, *right)

    phi_k = [F(1)]
    for _ in range(4):
        require(both(mul(phi_k, add(dz, [-1]))) == 0)
        phi_k = mul(phi_k, phi)

    angular = scale(cubic_factor*Y**2, mul(phi, add(mul(z, dz), scale(-1, s))))
    direct = both(angular)
    expected = -sign*3*Y**2/2*both(mul(centered, centered, h))
    require(direct == expected < 0)
    return direct


if __name__ == "__main__":
    geometry()
    derivatives()
    print("PASS mass, three roots, overlap, derivative bounds")
    answer = residual()
    print("PASS aligned moment differences through degree 3")
    print("off-axis third moment difference / (2 pi) =", answer)
    cases = [lambda: geometry(mass=F(100, 64)), lambda: geometry(y=F(1, 8)),
             lambda: residual(jacobian=False), lambda: residual(sign=-1),
             lambda: residual(cubic_factor=2)]
    for case in cases:
        try:
            case()
        except ValueError:
            continue
        raise RuntimeError("negative control accepted")
    print("PASS rejected", len(cases), "negative controls")
