"""Small exhaustive checks for RESULT.md, using only the Python standard library."""

import argparse
from itertools import combinations
from math import gcd, isqrt, prod


def satisfies_g(values):
    members = set(values)
    for x, y in combinations(values, 2):
        d = gcd(x, y)
        if d != x and d != y and d in members:
            return False
    return True


def is_primitive(values):
    return all(y % x != 0 for x, y in combinations(sorted(values), 2))


def is_prime(value):
    return value >= 2 and all(value % d for d in range(2, isqrt(value) + 1))


def gcd_free_subsets(limit):
    """Append only larger elements. A new forbidden triple must end at that element."""
    gcds = [[gcd(a, b) for b in range(limit + 1)] for a in range(limit + 1)]

    def extend(prefix, members):
        yield prefix
        for new in range(prefix[-1] + 1 if prefix else 1, limit + 1):
            if any(gcds[new][old] < old and gcds[new][old] in members for old in prefix):
                continue
            yield from extend(prefix + (new,), members | {new})

    yield from extend((), set())


def meets_deadlines(witness, values):
    return len(witness) >= len(values) and all(a <= 2 * b for a, b in zip(witness, values))


def find_witness(values):
    """Exhaust all increasing primitive tuples with the requested deadlines, if necessary."""
    def search(prefix):
        if len(prefix) == len(values):
            return prefix
        start = prefix[-1] + 1 if prefix else 2
        for a in range(start, 2 * values[len(prefix)] + 1):
            if any(a % d == 0 for d in prefix):
                continue
            found = search(prefix + (a,))
            if found is not None:
                return found
        return None

    return search(())


def check_dilation(limit):
    primes = tuple(p for p in range(2, 2 * limit + 1) if is_prime(p))
    witnesses = [primes]
    count = 0
    largest = 0
    for values in gcd_free_subsets(limit):
        if not values:
            continue
        count += 1
        largest = max(largest, len(values))
        for witness in witnesses:
            if meets_deadlines(witness, values):
                break
        else:
            witness = find_witness(values)
            if witness is None:
                raise AssertionError(f"No dilation-2 witness for {values}")
            assert is_primitive(witness) and meets_deadlines(witness, values)
            witnesses.append(witness)
    assert all(is_primitive(w) for w in witnesses)
    # {1} is in the enumeration. Its image must be at least 2 in the definition of D.
    print(f"[1,{limit}]: {count} nonempty (G) sets, largest size {largest}, max D(F) = 2")


def check_enumeration(limit):
    numbers = range(1, limit + 1)
    expected = {subset for size in range(limit + 1) for subset in combinations(numbers, size)
                if satisfies_g(subset)}
    assert set(gcd_free_subsets(limit)) == expected


def check_ramsey_construction():
    vertices = range(5)
    pairs = list(combinations(vertices, 2))
    primes = [p for p in range(2, 30) if is_prime(p)]
    assert len(pairs) == len(primes)
    values = {}
    for size in range(2, len(vertices) + 1):
        for subset in combinations(vertices, size):
            values[subset] = prod(p for (i, j), p in zip(pairs, primes)
                                  if i not in subset or j not in subset)
    assert len(set(values.values())) == len(values) and satisfies_g(values.values())
    for subset, value in values.items():
        for size in range(2, len(subset)):
            multiples = [values[part] for part in combinations(subset, size)]
            assert all(b > value and b % value == 0 for b in multiples)
            assert gcd(*multiples) == value


def check_examples(limit=512):
    powers = set()
    for p in range(2, limit + 1):
        if is_prime(p):
            power = p
            while power <= limit:
                powers.add(power)
                power *= p
    assert satisfies_g(sorted(powers))
    assert not is_primitive(powers)
    for p in range(2, isqrt(limit) + 1):
        if is_prime(p):
            assert p in powers and p * p in powers

    blocks = []
    previous_bound = 1
    for n in (4, 19, 97, 401):
        small_primes = [p for p in range(2, previous_bound + 1) if is_prime(p)]
        blocks.extend(b for b in range(n + 1, 2 * n + 1)
                      if all(b % p for p in small_primes))
        previous_bound = 2 * n
    assert satisfies_g(blocks) and is_primitive(blocks)
    assert satisfies_g((1, 6, 10, 15)) and gcd(6, 10, 15) == 1
    assert not satisfies_g((6, 12, 18))  # gcd(12, 18) = 6
    assert satisfies_g((6, 12, 24)) and not is_primitive((6, 12, 24))
    print(f"prime powers up to {limit}: {len(powers)}, (G) holds")
    print(f"rough blocks with N = 4, 19, 97, 401: {len(blocks)} terms, primitive")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=18, choices=range(1, 23),
                        metavar="N", help="exhaust subsets of [1,N], 1 <= N <= 22")
    args = parser.parse_args()
    check_examples()
    check_enumeration(min(args.limit, 14))
    check_ramsey_construction()
    check_dilation(args.limit)
