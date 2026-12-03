"""Exact finite checks used in RESULT.md. Only standard-library Python is needed."""

from fractions import Fraction
from itertools import combinations


def subset_data(values):
    """Count achievable sums and compute maximum dissociated size in each mask."""
    count = 1 << len(values)
    sums = [1] * count
    dimension = [0] * count
    for mask in range(1, count):
        bit = mask & -mask
        rest = sums[mask ^ bit]
        new = rest << values[bit.bit_length() - 1]
        sums[mask] = rest | new
        if sums[mask].bit_count() == 1 << mask.bit_count():
            dimension[mask] = mask.bit_count()
            continue
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            dimension[mask] = max(dimension[mask], dimension[mask ^ bit])
            remaining ^= bit
    return [s.bit_count() for s in sums], dimension


def check_seed():
    base = (2, 3, 6, 7, 9, 11, 12, 15, 16)
    tag = 1 << base.index(9)
    count, dim = subset_data(base)
    full = len(dim) - 1
    good = [c == 1 << m.bit_count() for m, c in enumerate(count)]
    gain = [dim[m & ~tag] + int(bool(m & tag)) - dim[m] for m in range(full + 1)]
    for mask in range(full + 1):
        n = mask.bit_count()
        assert gain[mask] in (0, 1)
        assert 9 * dim[mask] >= 5 * n
        assert 8 * dim[mask] + 5 * gain[mask] >= 5 * n
        assert not (good[mask] and good[full ^ mask])
    assert (dim[full], gain[full]) == (5, 1)
    colors = ((2,), (3, 6, 7, 11), (9, 12, 15, 16))
    assert sorted(x for group in colors for x in group) == list(base)
    assert all(good[sum(1 << base.index(x) for x in group)] for group in colors)
    for size in range(len(base) + 1):
        masks = [m for m in range(full + 1) if m.bit_count() == size]
        print(size, min(dim[m] for m in masks),
              min(8 * dim[m] + 5 * gain[m] for m in masks),
              sum(good[m] for m in masks))

    # Independent check with scalar subset sums, without bit-set shifts.
    scalar = [sum(a for i, a in enumerate(base) if m & (1 << i))
              for m in range(full + 1)]
    for mask in range(full + 1):
        seen = set()
        best = 0
        submask = mask
        while True:
            seen.add(scalar[submask])
            if good[submask]:
                best = max(best, submask.bit_count())
            if not submask:
                break
            submask = (submask - 1) & mask
        assert len(seen) == count[mask]
        assert best == dim[mask]
    unmarked = [m for m in range(full + 1) if not (m & tag)]
    assert min(Fraction(dim[m], m.bit_count()) for m in unmarked if m) == Fraction(5, 8)


def check_four_colors():
    base = tuple(x for x in range(1, 17) if x not in (4, 12))
    mark = 1 << base.index(8)
    count, dim = subset_data(base)
    full = len(dim) - 1
    five_sets = [m for m in range(full + 1) if m.bit_count() == 5 and dim[m] == 5]
    disjoint_pairs = [(a, b) for i, a in enumerate(five_sets)
                      for b in five_sets[i + 1:] if not a & b]
    assert (len(five_sets), len(disjoint_pairs)) == (27, 4)
    assert all(dim[full ^ a ^ b] == 3 for a, b in disjoint_pairs)
    assert dim[full] == dim[full ^ mark] == 5
    assert all(14 * dim[m] >= 5 * m.bit_count() for m in range(full + 1))
    assert all(13 * dim[m] >= 5 * m.bit_count()
               for m in range(full + 1) if not (m & mark))
    colors = ((5, 7, 10, 13, 14), (3, 6, 11, 15, 16), (1, 2, 8), (9,))
    assert sorted(x for group in colors for x in group) == list(base)
    for group in colors:
        mask = sum(1 << base.index(x) for x in group)
        assert count[mask] == 1 << len(group)
    # Enumerate ordinary integer sums for each set of at most six elements.
    # If every six-set collides, then every larger set collides as well.
    scalar_dim = [0] * (full + 1)
    for size in range(1, 7):
        for indices in combinations(range(len(base)), size):
            sums = [0]
            for i in indices:
                sums += [total + base[i] for total in sums]
            if len(set(sums)) == len(sums):
                assert size < 6
                mask = sum(1 << i for i in indices)
                scalar_dim[mask] = size
    # Maximum over all submasks via one propagation pass per coordinate.
    for i in range(len(base)):
        bit = 1 << i
        for mask in range(full + 1):
            if mask & bit:
                scalar_dim[mask] = max(scalar_dim[mask], scalar_dim[mask ^ bit])
    assert scalar_dim == dim
    print("Four-color seed: 27 independent five-sets, 4 disjoint pairs")


def check_grow_whicher():
    values = sorted(3**j + s * j for j in range(1, 6) for s in range(3))
    count, _ = subset_data(values)
    full = len(count) - 1
    best = max(c * count[full ^ m] for m, c in enumerate(count))
    assert best == 31616
    print("Grow–Whicher, optimal two-color decoding probability", Fraction(best, full + 1))


if __name__ == "__main__":
    check_seed()
    check_four_colors()
    check_grow_whicher()
