"""Exact coordinate checks for the nested 6-, 7-, and 8-point sets in PROOF6.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod


# Univariate polynomials, constant coefficient first.
def add(a, b):
    return tuple((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b))))


def scale(a, c):
    return tuple(c * x for x in a)


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return tuple(out)


def evaluate(poly, x):
    v = 0
    for c in reversed(poly):
        v = v * x + c
    return v


P = (8, 52, 26, -484, -290, -49, 224, 112, 32)
N = (0, 0, 15, 0, 15)
D = (-2, -8, 8, 109, 2, -8, -8)


def zero_at_root(poly):
    rem = list(poly)
    while len(rem) >= len(P):
        lead = F(rem[-1], P[-1])
        offset = len(rem) - len(P)
        for j, c in enumerate(P):
            rem[offset + j] -= lead * c
        rem.pop()
    return not any(rem)


class Box:
    """Closed rational interval, outward square-root enclosure with integer square root."""
    def __init__(self, lo, hi=None):
        self.lo, self.hi = F(lo), F(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        if not isinstance(other, Box):
            other = Box(other)
        return Box(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if not isinstance(other, Box):
            other = Box(other)
        terms = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Box(min(terms), max(terms))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo * self.hi > 0
        return Box(1/self.hi, 1/self.lo)

    def sqrt(self):
        assert self.lo > 0
        scale = 2 ** 64
        def floor_scaled(x):
            return isqrt((x.numerator * scale**2) // x.denominator)
        return Box(F(floor_scaled(self.lo), scale), F(floor_scaled(self.hi)+1, scale))

    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0


def parameter_box():
    lo, hi = F(376530, 10**6), F(376531, 10**6)
    assert F(14, 10**5) < evaluate(P, lo) < F(15, 10**5)
    assert F(-5, 10**5) < evaluate(P, hi) < F(-4, 10**5)
    deriv = tuple(i * P[i] for i in range(1, len(P)))
    full = Box(lo, hi)
    slope, denom = evaluate(deriv, full), evaluate(D, full)
    assert -189 < slope.lo <= slope.hi < -188
    assert F(1897, 1000) < denom.lo <= denom.hi < F(1898, 1000)
    z_full = evaluate(N, full) * denom.inv()
    assert F(1279, 1000) < z_full.lo <= z_full.hi < F(1281, 1000)
    for _ in range(45):
        mid = (lo + hi) / 2
        if evaluate(P, mid) > 0:
            lo = mid
        else:
            hi = mid
    y = Box(lo, hi)
    z = evaluate(N, y) * evaluate(D, y).inv()
    assert F(1279, 1000) < z.lo <= z.hi < F(1281, 1000)
    return y, z


def check_position(params, size):
    points = []
    for s in params:
        p = s.sqrt()
        points.extend(((p, p.inv()), (-p, -p.inv())))
    points = points[:size]
    for a, b in combinations(points, 2):
        assert (a[0] - b[0]).excludes_zero()
    for p, q, r in combinations(points, 3):
        area2 = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        assert area2.excludes_zero()
    for o, p, q, r in combinations(points, 4):
        # Translate o to the origin, then test the lifted 3-by-3 determinant.
        rows = []
        for x, y in (p, q, r):
            x, y = x-o[0], y-o[1]
            rows.append((x, y, x*x + y*y))
        a, b, c = rows
        det = sum(a[i] * (b[(i+1)%3]*c[(i+2)%3] - b[(i+2)%3]*c[(i+1)%3])
                  for i in range(3))
        assert det.excludes_zero()


def radius_terms():
    # For generic nonzero parameters p,q,r use Laurent monomials in that order.
    # The proposed 2*centre is (p+q+r+1/(pqr), 1/p+1/q+1/r+pqr).
    unit = [(1,0,0), (0,1,0), (0,0,1)]
    form = unit + [(-1,-1,-1)]
    squared = []
    for point in unit:
        terms = Counter()
        for sign in (1, -1):
            # 2*(centre - vertex) in x (sign +) or y (sign -), then square.
            for a in form:
                for b in form:
                    key = tuple(sign*(i+j) for i, j in zip(a,b))
                    terms[key] += (-1 if a == point else 1) * (-1 if b == point else 1)
        squared.append(dict((k, v) for k, v in terms.items() if v))
    assert squared[0] == squared[1] == squared[2]  # equidistant from all three vertices
    assert all(e in (-2,0,2) for powers in squared[0] for e in powers)
    return {tuple(e//2 for e in powers): c for powers, c in squared[0].items()}


def squared_radius(triple, terms, boxes):
    # Write 4*R^2 as an interval and a rational function of y and the fourth parameter s.
    # At index 3 the y coefficient of s is 1. Its s exponent is tracked separately.
    fractions = [((2,), (1,)), ((0,1), (1,)), (N,D), ((1,), (1,))]
    params = [fractions[j//2] for j in triple]
    denominator = (1,)
    for a, b in params:
        denominator = mul(denominator, mul(a, b))
    degree = sum(j >= 6 for j in triple)
    numerator, interval = [(0,)] * (2*degree + 1), Box(0)
    for powers, coefficient in terms.items():
        term, bound = (coefficient,), Box(coefficient)
        for j, e, (a, b) in zip(triple, powers, params):
            # (a/b)^e * a*b, for e = -1, 0, 1.
            term = mul(term, mul(a if e >= 0 else b, a if e > 0 else b))
            v = boxes[j//2]
            bound = bound * (v.inv() if e < 0 else v if e > 0 else Box(1))
        power_s = sum(1+e for j,e in zip(triple,powers) if j >= 6)
        numerator[power_s] = add(numerator[power_s], term)
        interval = interval + bound
    return numerator, (denominator, degree), interval


def equal_values(a, b, c, d):
    # Cross-multiply, then pseudo-divide by L*s^2 + M*s + K.
    # Each coefficient is an integer polynomial in y.
    bcoef, bpower = b
    dcoef, dpower = d
    rem = [(0,)] * max(len(a) + dpower, len(c) + bpower)
    for i, coef in enumerate(a):
        rem[i + dpower] = mul(coef, dcoef)
    for i, coef in enumerate(c):
        rem[i + bpower] = add(rem[i + bpower], scale(mul(coef, bcoef), -1))
    K, M, L = (-2,-1), (0,-4,8), (0,0,8,4)
    while len(rem) >= 3:
        top = rem.pop()
        rem = [mul(v, L) for v in rem]
        rem[-1] = add(rem[-1], scale(mul(top, M), -1))
        rem[-2] = add(rem[-2], scale(mul(top, K), -1))
    return all(zero_at_root(v) for v in rem)


def check_radii(size, expected, terms, boxes):
    groups = []
    for triple in combinations(range(size), 3):
        num, den, interval = squared_radius(triple, terms, boxes)
        for a, b, span, members in groups:
            if interval.hi < span.lo or span.hi < interval.lo:
                continue  # disjoint rational bounds certify inequality
            assert equal_values(num, den, a, b)
            members.append(triple)
            break
        else:
            groups.append((num, den, interval, [triple]))
    assert len(groups) == expected
    print(f"n={size}: {len(groups)} exact radii; all triples and quadruples passed")
    for _, _, span, members in sorted(groups, key=lambda g: g[2].lo):
        lo = (1000*span.lo)//4
        hi = -((-1000*span.hi)//4)
        print(f"  R^2 in [{lo}/1000,{hi}/1000]:", " ".join("".join(map(str,t)) for t in members))


def main():
    lhs = add(scale(mul((1, 0, 1), add(mul(D,D), mul(N,N))), 4),
              scale(mul((0, 1), mul(N,D)), -25))
    rhs = P
    for factor in ((1,0,1), (-1,2), (-2,1), (1,2), (1,2)):
        rhs = mul(rhs, factor)
    assert lhs == rhs
    y, z = parameter_box()
    b = (Box(1)-2*y)*(Box(2)+y).inv()
    s = (b+(Box(1)+b*b).sqrt())*(2*y).inv()
    assert F(1473, 1000) < s.lo <= s.hi < F(1474, 1000)
    coarse = (Box(2), Box(F(376530, 10**6), F(376531, 10**6)),
              Box(F(1279, 1000), F(1281, 1000)), Box(F(1473, 1000), F(1474, 1000)))
    for four in combinations(coarse * 2, 4):
        bound = prod(four)
        assert bound.hi < F(92, 100) or bound.lo > F(104, 100)
    boxes = (Box(2), y, z, s)
    terms = radius_terms()
    for size, expected in ((6,5), (7,10), (8,13)):
        check_position(boxes, size)
        check_radii(size, expected, terms, boxes)


if __name__ == "__main__":
    main()
