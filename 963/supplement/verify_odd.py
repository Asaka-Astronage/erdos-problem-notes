"""Exact verifier for the positive-odd-integers lemmas in RESULT.md.

Run with Python 3.10 or later. An optional argument selects 15 or 17 points.
Hints choose six columns to test and have no mathematical authority.
"""

from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from pathlib import Path


DIM = 5
UNIT = tuple(tuple(int(i == j) for i in range(DIM)) for j in range(DIM))
PAIRS = tuple(combinations(range(DIM), 2))
TRIPLES = tuple(combinations(range(DIM), 3))


def add(x, y, sign=1):
    return tuple(a + sign * b for a, b in zip(x, y))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def primitive(x, orient=False):
    divisor = gcd(*x)
    if not divisor:
        return tuple(x)
    if orient and next(a for a in x if a) < 0:
        divisor = -divisor
    return tuple(a // divisor for a in x)


def gap_form(x):
    # Each weight is the sum of its gap and all gaps to its right.
    return tuple(sum(x[:j + 1]) for j in range(len(x)))


@lru_cache(maxsize=100_000)
def determinant(rows):
    if not rows:
        return 1
    return sum((-1) ** j * x * determinant(
        tuple(r[:j] + r[j + 1:] for r in rows[1:])
    ) for j, x in enumerate(rows[0]) if x)


@lru_cache(maxsize=100_000)
def perpendicular(active_rows):
    # Signed maximal minors of d-1 homogeneous equations in d unknowns.
    return primitive(tuple(
        (-1) ** j * determinant(tuple(r[:j] + r[j + 1:] for r in active_rows))
        for j in range(len(active_rows) + 1)
    ), orient=True)


def guards_and_rays(guards):
    # On the strictly positive gap orthant, a nonzero nonnegative guard
    # is automatic. A componentwise smaller strict guard implies a larger one.
    extras = set(primitive(g) for g in guards if min(g) < 0)
    dim = len(guards[0])
    if (0,) * dim in guards or any(max(g) <= 0 for g in extras):
        return (), ()
    extras = tuple(sorted(g for g in extras if not any(
        f != g and all(x <= y for x, y in zip(f, g)) for f in extras
    )))
    guards = tuple(tuple(int(i == j) for i in range(dim)) for j in range(dim)) + extras
    rays = set()
    for active in combinations(guards, dim - 1):
        ray = perpendicular(tuple(sorted(active)))
        # The first nonzero entry has positive sign, as required in the orthant.
        if any(ray) and min(ray) >= 0 and all(dot(g, ray) >= 0 for g in extras):
            rays.add(ray)
    return guards, tuple(sorted(rays))


def section(rays, values):
    # All generators on the cutting plane, and all positive/negative pairs.
    # Interior generators may be retained. This needs no adjacency test.
    pos = [(r, z) for r, z in zip(rays, values) if z > 0]
    neg = [(r, -z) for r, z in zip(rays, values) if z < 0]
    result = {r for r, z in zip(rays, values) if z == 0}
    for a, p in pos:
        for b, q in neg:
            result.add(primitive(tuple(q * x + p * y for x, y in zip(a, b))))
    return tuple(sorted(result))


def template(edges, omitted, size):
    forms = list(UNIT)
    guards = []
    for t, (i, j, l) in enumerate(TRIPLES):
        if t not in omitted:
            v = add(add(UNIT[i], UNIT[j], -1), UNIT[l], -1)
            forms.append(v)
            guards.extend((add(UNIT[l], v), add(UNIT[l], v, -1)))
    for e in edges:
        v = tuple(1 if i in PAIRS[e] else -1 for i in range(DIM))
        forms.append(v)
        guards.extend((add(UNIT[-1], v), add(UNIT[-1], v, -1)))
    if len(forms) != size:
        raise ValueError("wrong template length")
    return tuple(map(gap_form, forms)), tuple(map(gap_form, guards))


def forbidden_normals(forms):
    # Every evaluated form is nonzero and their absolute values are distinct.
    # The initial unit columns form the selected dissociated basis.
    normals = set(forms)
    for a, b in combinations(forms, 2):
        normals.update((add(a, b), add(a, b, -1)))
    for w in product((-1, 0, 1), repeat=len(forms[0])):
        if any(w):
            normals.add(gap_form(w))
    return {primitive(w, orient=True) for w in normals}


def witness_relations(forms, mask, width, all_odd):
    if mask < 0 or mask >> len(forms) or mask.bit_count() != width:
        raise ValueError("wrong index set in witness data")
    selected = [v for i, v in enumerate(forms) if mask & (1 << i)]
    normals = set()
    support_sizes = range(4, width + 1, 2) if all_odd else range(3, width + 1)
    for size in support_sizes:
        for support in combinations(selected, size):
            # Negating a relation makes its first sign positive.
            for tail in product((-1, 1), repeat=size - 1):
                w = support[0]
                for sign, v in zip(tail, support[1:]):
                    w = add(w, v, sign)
                normals.add(primitive(w, orient=True))
    return normals


def verify_template(forms, guard_forms, hints, width=6, all_odd=True, use_parity_on_ray=False):
    guards, root = guards_and_rays(guard_forms)
    forbidden = forbidden_normals(forms)
    candidates = [witness_relations(forms, code, width, all_odd) - forbidden for code in hints]
    nodes = 0

    @lru_cache(maxsize=None)
    def visit(rays):
        nonlocal nodes
        if not rays or any(all(dot(g, r) == 0 for r in rays) for g in guards):
            return
        if use_parity_on_ray and len(rays) == 1:
            r = rays[0]
            weights = primitive(tuple(sum(r[i:]) for i in range(len(r))))
            if any(a % 2 == 0 for a in weights):
                return

        @lru_cache(maxsize=None)
        def signature(w):
            return primitive(tuple(dot(w, r) for r in rays), orient=True)

        excluded = {signature(w) for w in forbidden}
        zero = (0,) * len(rays)
        if zero in excluded:
            return
        nodes += 1
        best = None
        for family in candidates:
            restricted = {signature(w) for w in family}
            if zero in restricted:
                continue
            # On the relative interior a nonzero form of one sign cannot
            # vanish. Proportional restrictions cut out the same section.
            cuts = [v for v in restricted - excluded if min(v) < 0 < max(v)]
            if best is None or len(cuts) < len(best):
                best = cuts
            if not best:
                break
        if best is None:
            raise ValueError("no usable witness on a feasible section")
        for values in best:
            visit(section(rays, values))

    visit(root)
    return nodes


def bit_mask(indices):
    return sum(1 << i for i in indices)


def check_seven_positive():
    # A three-point greedy basis for seven positive points uses all three
    # smaller pair differences and the one smaller absolute triple sum.
    unit = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    forms, guards = list(unit), []
    for i, j in combinations(range(3), 2):
        w = add(unit[i], unit[j], -1)
        forms.append(w)
        guards.extend((add(unit[j], w), add(unit[j], w, -1)))
    w = add(add(unit[0], unit[1], -1), unit[2], -1)
    forms.append(w)
    guards.extend((add(unit[2], w), add(unit[2], w, -1)))
    hints = [bit_mask(b) for b in combinations(range(7), 4)]
    return verify_template(tuple(map(gap_form, forms)), tuple(map(gap_form, guards)),
                           hints, width=4, all_odd=False)


def check_eight():
    # Eight odd points of dimension at most four use all four triple codes.
    unit = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    forms, guards = list(unit), []
    for i, j, k in combinations(range(4), 3):
        w = add(add(unit[i], unit[j], -1), unit[k], -1)
        forms.append(w)
        guards.extend((add(unit[k], w), add(unit[k], w, -1)))
    hints = [bit_mask(b) for b in combinations(range(8), 5)]
    return verify_template(tuple(map(gap_form, forms)), tuple(map(gap_form, guards)),
                           hints, width=5, use_parity_on_ray=True)


def check_lower_example():
    points = tuple(x for x in range(1, 30, 2) if x != 25)

    def is_dissociated(selected):
        sums = {0}
        for x in selected:
            translated = {s + x for s in sums}
            if sums & translated:
                return False
            sums.update(translated)
        return True

    if not is_dissociated((11, 19, 23, 27, 29)):
        raise ValueError("the five-point lower witness failed")
    if any(is_dissociated(b) for b in combinations(points, 6)):
        raise ValueError("the fourteen-point lower example failed")
    odd_seven = tuple(range(1, 14, 2))
    if any(is_dissociated(b) for b in combinations(odd_seven, 5)):
        raise ValueError("the seven-odd-point lower example failed")
    positive_thirteen = tuple(range(1, 11)) + (12, 13, 15)
    if any(is_dissociated(b) for b in combinations(positive_thirteen, 5)):
        raise ValueError("the thirteen-positive-point lower example failed")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("points", type=int, choices=(15, 17), nargs="?", default=17)
    points = parser.parse_args().points
    seven_nodes = check_seven_positive()
    eight_nodes = check_eight()
    print(f"Small cases: seven positive ({seven_nodes} nodes), "
          f"eight positive odd ({eight_nodes} nodes).", flush=True)
    check_lower_example()
    hints = {}
    data = Path(__file__).with_name(f"odd{points}_hints.txt")
    for line in data.read_text().splitlines():
        edges, omitted, *witnesses = map(int, line.split())
        key = (edges, omitted)
        if key in hints:
            raise ValueError("duplicate hint row")
        hints[key] = witnesses
    total = 0
    for size in range(points - 15, 5):
        cases = live = nodes = 0
        for edges in combinations(range(len(PAIRS)), size):
            if any(set(PAIRS[i]).isdisjoint(PAIRS[j]) for i, j in combinations(edges, 2)):
                continue
            for omitted in combinations(range(len(TRIPLES)), 15 + size - points):
                forms, guards = template(edges, omitted, points)
                key = (bit_mask(edges), bit_mask(omitted))
                count = verify_template(forms, guards, hints.pop(key, []))
                cases += 1
                live += count > 0
                nodes += count
        total += cases
        print(f"full-support pairs {size}: {cases} cases, {live} feasible roots, "
              f"{nodes} witness nodes", flush=True)
    if hints:
        raise ValueError("hints for nonexistent templates")
    print(f"All {total} templates excluded. The fourteen-point example passed.")


if __name__ == "__main__":
    main()
