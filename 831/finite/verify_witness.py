"""Five points from sallerk/p831. Compute every circle from perpendicular bisectors."""
from fractions import Fraction
from itertools import combinations

POINTS = ((0, 0), (0, 7), (2, 6), (4, 3), (6, 9))


def squared_norm(p):
    return p[0] ** 2 + p[1] ** 2


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def check(points):
    assert len(set(points)) == len(points)
    classes = {}
    for a, b, c in combinations(range(len(points)), 3):
        p = points[a]
        u, v = sub(points[b], p), sub(points[c], p)
        area2 = u[0] * v[1] - u[1] * v[0]
        assert area2 != 0, (a, b, c, "collinear")
        u2, v2 = squared_norm(u), squared_norm(v)
        # Offset from p to the centre solves 2 u.o = |u|^2, 2 v.o = |v|^2.
        o = (Fraction(u2 * v[1] - v2 * u[1], 2 * area2),
             Fraction(u[0] * v2 - v[0] * u2, 2 * area2))
        assert 2 * dot(u, o) == u2 and 2 * dot(v, o) == v2
        radius2 = squared_norm(o)
        for d, other in enumerate(points):
            offset = sub(sub(other, p), o)
            assert (squared_norm(offset) == radius2) == (d in (a, b, c))
        classes.setdefault(radius2, []).append((a, b, c))
    return classes


if __name__ == "__main__":
    radii = check(POINTS)
    for radius2, triples in sorted(radii.items()):
        print(radius2, " ".join("".join(map(str, t)) for t in triples))
    assert len(radii) == 4 and sum(map(len, radii.values())) == 10
