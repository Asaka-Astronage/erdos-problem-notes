"""Exact finite checks for Erdos #317. Uses only the Python standard library."""

from bisect import bisect_left, bisect_right
from math import isqrt, lcm, prod
from time import process_time


def primes_through(limit):
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[:2] = b"\x00\x00"
    for d in range(2, isqrt(limit) + 1):
        if is_prime[d]:
            first = d * d
            count = (limit - first) // d + 1
            is_prime[first::d] = bytes(count)
    return [n for n, flag in enumerate(is_prime) if flag]


def lcm_changes(primes, limit):
    changes = []
    for p in primes:
        power = p
        while power <= limit:
            changes.append((power, p))
            power *= p
    return sorted(changes)


def exclude_one_before(stop, primes):
    denominator = 1
    for n in range(1, stop):
        denominator = lcm(denominator, n)
        if n < 5:
            continue
        for i in range(bisect_right(primes, n) - 1, -1, -1):
            p = primes[i]
            if 2 * p <= n:
                raise ArithmeticError(f"No obstruction found at {n=}")
            residue = (denominator % (p * p)) // p
            if residue not in (1, p - 1):
                break
        else:
            raise ArithmeticError(f"No obstruction found at {n=}")


def square_word(group, earlier_factors):
    modulus = prod(group)
    modulus_squared = modulus * modulus
    reduced_lcm = 1
    for factor in earlier_factors:
        reduced_lcm = reduced_lcm * factor % modulus_squared
    # reduced_lcm / modulus is L_a / modulus modulo modulus.
    if reduced_lcm % modulus:
        raise ArithmeticError("The common primes must divide L_a")
    word = (reduced_lcm // modulus) * sum(modulus // p for p in group)
    return modulus, pow(word, 2, modulus)


def check_interval(a, b, primes, positions, factors):
    # p in (b/2, a] occurs exactly once in every L_n for a <= n <= b.
    first = bisect_right(primes, b // 2)
    common = primes[first : first + 72]
    if len(common) != 72 or common[-1] > a:
        raise ValueError(f"Too few common primes in {a=}, {b=}")

    i = bisect_right(positions, a)
    j = bisect_right(positions, b)
    earlier_factors = factors[:i]
    groups = [common[k : k + 24] for k in range(0, 72, 24)]
    words = [square_word(group, earlier_factors) for group in groups]

    # Consecutive subintervals share their endpoint. The last one goes to b,
    # including the tail on which L_n is constant after its last change.
    ends = [*range(i + 8, j, 8), j]
    for end in ends:
        ratio = prod(factors[i:end])
        squared_bound = (ratio * b**2) ** 2
        for index, (modulus, word) in enumerate(words):
            word = word * ratio**2 % modulus
            if squared_bound >= modulus:
                raise ArithmeticError(f"Insufficient modulus at {a=}, {end=}")
            if word <= squared_bound and isqrt(word) ** 2 == word:
                raise ArithmeticError(f"Square candidate remains at {a=}, {end=}")
            words[index] = (modulus, word)
        i = end
    return len(ends)


def signed_residues(group, denominator, modulus):
    residues = [0]
    for p in group:
        weight = denominator // p
        residues = [
            (v + shift) % modulus
            for v in residues
            for shift in (-weight, 0, weight)
        ]
    return sorted(residues)


def exclude_constant_at_192(primes):
    n = 192
    large = [p for p in primes if n // 2 < p <= n]
    modulus = prod(large)
    denominator = lcm(*range(1, n + 1))
    bound = (2**40 * denominator) // 2**n
    if bound >= modulus:
        raise ArithmeticError("The search interval must fit in one period")
    middle = len(large) // 2
    first = signed_residues(large[:middle], denominator, modulus)
    second = signed_residues(large[middle:], denominator, modulus)
    checks = []
    for p in primes:
        if 2 * p <= n < 3 * p:
            unit = denominator // (2 * p)
            checks.append((p, {digit * unit % p for digit in range(-3, 4)}))

    # 1 <= center - b <= bound, with b from the symmetric second set.
    counts = [0] * (1 + len(checks))
    for a in first:
        centers = (a, a + modulus) if a < bound else (a,)
        for center in centers:
            low = bisect_left(second, center - bound)
            high = bisect_left(second, center)
            for i in range(low, high):
                x = center - second[i]
                counts[0] += 1
                for j, (p, allowed) in enumerate(checks, 1):
                    if x % p not in allowed:
                        break
                    counts[j] += 1
                else:
                    raise ArithmeticError(f"Surviving positive numerator {x}")
    return counts


def main():
    start = process_time()
    cutoff = 10_000
    limit = 1_000_000
    primes = primes_through(limit)
    changes = lcm_changes(primes, limit)
    positions = [power for power, _ in changes]
    factors = [prime for _, prime in changes]

    exclude_one_before(cutoff, primes)
    a = cutoff
    intervals = 0
    subintervals = 0
    while a <= limit:
        b = min(5 * a // 4, limit)
        subintervals += check_interval(a, b, primes, positions, factors)
        intervals += 1
        a = b + 1
    print(f"F(n) > 1 for 5 <= n < {cutoff}")
    print(f"F(n) > n^2 for {cutoff} <= n <= {limit}")
    print(f"{intervals} intervals, {subintervals} subintervals")
    counts = exclude_constant_at_192(primes)
    print(f"n = 192: c > 2^40, residue counts {counts}")
    print(f"CPU seconds: {process_time() - start:.3f}")


if __name__ == "__main__":
    main()
