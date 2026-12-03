"""Finite checks accompanying PROOF.md. Standard library only, one process."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm, prod
from time import process_time


def subsets(items, largest):
    for size in range(min(largest, len(items)) + 1):
        yield from combinations(items, size)


def window_checks():
    # An upset is the union of the principal upsets of an antichain.
    cases = 0
    for length in range(1, 5):
        words = range(1 << length)
        top = len(words) - 1
        upsets = {0}
        for word in words:
            principal = sum(1 << v for v in words if v & word == word)
            upsets.update({u | principal for u in upsets})
        assert len(upsets) == (3, 6, 20, 168)[length - 1]
        upset_lists = [[v for v in words if u >> v & 1] for u in upsets]
        revcomp = [top ^ int(f"{v:0{length}b}"[::-1], 2) for v in words]
        for size in range(length, 10):
            for row in product((0, 1), repeat=size):
                overlap = sum(x * y for x, y in zip(row, reversed(row)))
                count = Counter(sum(row[i + j] << j for j in range(length))
                                for i in range(size - length + 1))
                windows = size - length + 1
                diff = [count[w] - count[revcomp[w]] for w in words]
                advantage = max(sum(diff[w] for w in u) for u in upset_lists)
                assert advantage <= min(windows, length) * overlap
                # exp(M I) is rational. I <= L*(#equal positions)*log(2)/M
                # is the original information inequality without rounding.
                numerator = prod((2 * a)**a for a in count.values())
                denominator = prod((a + count[revcomp[w]])**a for w, a in count.items())
                equal = size - 2 * sum(row) + 2 * overlap
                assert numerator <= (2**(length * equal)) * denominator
                cases += 1
    print("binary strings and window lengths:", cases)


def modular_checks():
    digits = (-4, 0, 1, 5)
    anchors = digits + (12, 14)
    sums = {a + b for a in digits for b in digits}
    missed = set(range(25)) - {(s + c) % 25 for s in sums for c in digits}
    pairs = {g: [(f, s) for f in anchors for s in sums if (f+s) % 25 == g]
             for g in missed}
    forced = {choices[0][1]: choices[0][0] for choices in pairs.values()
              if len(choices) == 1}
    assert all(pairs.values()) and {s % 25 for s in forced} == {0, 2, 5, 6, 10, 17, 21, 22}
    witnesses = (0, 5, 0, 6, 2, 0, 0, 2, 2, 17, 0, 5, 2, 17, 17, 5, 6, 0, 21, 2, 10, 0, 0, 2, 2)
    residues = {s % 25 for s in forced}
    assert all(v in residues and (i-v) % 25 in residues for i, v in enumerate(witnesses))
    for length, expected in ((2, 14), (3, 8)):
        # Windows that avoid the only undetermined residue, 1.
        fixed = Counter()
        for i in range(25):
            block = [(i+j) % 25 for j in range(length)]
            if 1 not in block:
                fixed[tuple(int(v in residues) for v in block)] += 1
        common = sum(min(freq, fixed[tuple(1-bit for bit in reversed(w))])
                     for w, freq in fixed.items())
        assert common == expected
        print("short windows: length, guaranteed common phases:", length, common)
    for d in (1, 2, 3):
        q = 25**d

        def value(word):
            return sum(x * 25**i for i, x in enumerate(word)) % q

        def expand(alphabet):
            return {value(word) for word in product(alphabet, repeat=d)}

        c, e, s, v = map(expand, (digits, anchors, sums, forced))
        g_counts = Counter((x+y) % q for x in e for y in s)
        triples = {(x+y+z) % q for x in c for y in c for z in c}
        assert len(s) == 9**d and len(v) == 8**d
        assert {(x+y) % q for x in c for y in c} == s
        assert len(g_counts) == q and len({(x+y) % q for x in v for y in v}) == q
        for word in product(forced, repeat=d):
            f = value([forced[x] for x in word])
            g = (f + value(word)) % q
            assert g not in triples and g_counts[g] == 1
        print("modulus, allowed and forced pair-sum residues:", q, len(s), len(v))
    for u4 in range(192, 384):
        u = Fraction(u4, 64)
        if u < Fraction(13, 4):
            i, h, lo, hi = -2, 1, Fraction(1, 4), Fraction(1, 2)
        elif u <= Fraction(23, 4):
            i, h, lo, hi = 0, 1, max(1, u-4), min(2, u-2)
        else:
            i, h, lo, hi = -1, 2, Fraction(1, 2), 1
        assert Fraction(2)**i <= lo <= hi <= Fraction(2)**(i+1)
        assert Fraction(2)**h <= u-hi <= u-lo <= Fraction(2)**(h+1)
        assert hi-lo >= Fraction(1, 4) and (h-i) % 2
    print("dyadic interval checks:", 192)
    crt_tests = 0
    for q, residues in ((1, (0,)), (25, tuple(x % 25 for x in digits)),
                         (625, tuple((x+25*y) % 625 for x in digits for y in digits))):
        def stride(j):
            prime = 2 if j % 2 == 0 else 3
            t = 1
            while 256*q*(prime*t)**2 <= 2**j:
                t *= prime
            return t

        for k in (30, 31, 40, 41):
            scale = 2**k
            edges = (3*scale, 13*scale//4-1, 13*scale//4, 23*scale//4,
                     23*scale//4+1, 6*scale-1)
            for edge, (r, s) in product(edges, product(residues, repeat=2)):
                n = edge + (r+s-edge) % q
                if n >= 6*scale:
                    n -= q
                i, h = k, k+1
                if 4*n < 13*scale:
                    i, h = k-2, k+1
                if 4*n > 23*scale:
                    i, h = k-1, k+2
                lo = max(2**i + i*i, n-2**(h+1) + h*h)
                hi = min(2**(i+1) - i*i, n-2**h - h*h)
                x, step = r, q
                for target, mod in ((0, stride(i)), (n, stride(h))):
                    x += step * ((target-x) * pow(step, -1, mod) % mod)
                    step *= mod
                x = lo + (x-lo) % step
                assert lo <= x <= hi and x % q == r and (n-x) % q == s
                assert x % stride(i) == 0 and (n-x) % stride(h) == 0
                crt_tests += 1
    print("dyadic CRT integer witnesses:", crt_tests)


def sidon_checks():
    sets = tests = 0
    moment_cases = 0
    local = []
    for a in subsets(tuple(range(10)), 10):
        if not a:
            continue
        pairs = list(combinations_with_replacement(a, 2))
        if len({sum(w) for w in pairs}) != len(pairs):
            continue
        sets += 1
        triple_groups = defaultdict(list)
        for triple in combinations_with_replacement(a, 3):
            triple_groups[sum(triple)].append(triple)
        for m in range(3*max(a)+2):
            support = [v for w in triple_groups[m] for v in set(w)]
            assert len(support) == len(set(support))
            prefix = [x for x in a if x <= m]
            deficit = m*len(prefix) - 3*sum(prefix)
            repeats = sum(3*x-m for x in a if m < 3*x and 2*x <= m)
            assert deficit <= repeats + m*(len(prefix)-len(support))
            moment_cases += 1
        groups = defaultdict(list)
        for w in combinations_with_replacement(a, 4):
            groups[sum(w)].append(w)
        for reps in groups.values():
            r = len(reps)
            occ = Counter(x for w in reps for x in w)
            for t in subsets(a, 3):
                survived = sum(all(x not in t for x in w) for w in reps)
                marked = sum(occ[x] for x in t)
                err = survived - (r - marked)
                assert 0 <= err <= 3 * len(t) * (len(t)+1) // 2
                if not survived:
                    assert r <= marked
                    assert all(occ[x] <= 4*len(t) for x in a if x not in t)
                tests += 1
        if a in ((0,), (0, 1, 3), (0, 1, 4, 6)):
            local.append(a)
    for kset in local:
        q = 11 * (1 + max(kset))
        offsets = [q * 10**i for i in range(1, len(kset)+1)]
        p = 100 * (offsets[-1] + q)
        new = [(p+off, p-off-s) for off, s in zip(offsets, kset)]
        full = tuple(kset) + tuple(x for pair in new for x in pair)
        all_pairs = list(combinations_with_replacement(full, 2))
        assert len({sum(w) for w in all_pairs}) == len(all_pairs)
        for b in kset:
            reps = [w for w in combinations_with_replacement(sorted(full), 4) if sum(w) == 2*p+b]
            expected = {tuple(sorted((b, s, *pair))) for s, pair in zip(kset, new)}
            assert set(reps) == expected
    print("Sidon sets, finite deletion tests, local examples:", sets, tests, len(local))
    assert Fraction(2,87) > Fraction(9,20*24)
    assert 3**11 < 2**20 and 2**31 < 3**20
    assert Fraction(2,177) > Fraction(5*19,216*40)
    print("Sidon point-sum moment tests:", moment_cases)


def unrestricted_checks():
    tests = entropy_tests = 0
    for a in subsets(tuple(range(7)), 7):
        if not a:
            continue
        pairs = {x+y for x in a for y in a}
        groups = defaultdict(list)
        for w in combinations_with_replacement(a, 4):
            groups[sum(w)].append(w)
        for n, reps in groups.items():
            eligible = tuple(x for x in a if x <= n)
            m, r = len(eligible), len(reps)
            overlap = {s for s in pairs if n-s in pairs}
            occurrences = Counter(x for w in reps for x in w)
            # exp(4*r*H(X)) has this numerator and denominator.
            numerator = (4*r)**(4*r)
            denominator = prod(v**v for v in occurrences.values())
            for removed in subsets(eligible, 2):
                remaining = set(eligible) - set(removed)
                pairs_after = {x+y for x in remaining for y in remaining}
                after = {s for s in pairs_after if n-s in pairs_after}
                t = len(removed)
                assert len(overlap-after) <= 2*t*m
                tests += 1
                if after:
                    continue
                assert numerator <= 2**(4*r) * t**r * m**(3*r) * denominator
                entropy_tests += 1
    print("unrestricted split-loss and hitting-set entropy tests:", tests, entropy_tests)


def phase_checks():
    """Check the rows and overlap assertions for the two constructed families."""
    five = (0, 1, 5, 25, 125)
    four = (0, 1, 5, 25)
    cases = ((10000, five, [(1000*i, {2*r}) for i, r in enumerate(five, 1)]),
             (1000, four, [(200, {1}), (400, {5}), (600, {50}), (800, {26, 30})]))
    for modulus, residues, special in cases:
        group = set(range(modulus))
        sums = {sum(w) % modulus for w in combinations_with_replacement(residues, 2)}
        triples = {sum(w) % modulus for w in combinations_with_replacement(residues, 3)}
        fourth = [sum(w) % modulus for w in combinations_with_replacement(residues, 4)]
        assert len(fourth) == len(set(fourth))
        core = {t for t in group if all((t-r) % modulus in triples for r in residues)}
        assert core == ({31} if len(residues) == 4 else set())
        anchors = group - {(g-s) % modulus for g, vs in special for s in sums-vs}
        rows = {g: {s for s in sums if (g-s) % modulus in anchors} for g in group-triples}
        assert all(rows.values()) and all(rows[g] == vs for g, vs in special)
        first = {next(iter(vs)) for vs in rows.values() if len(vs) == 1}
        if len(residues) == 4:
            assert first == {1, 5, 50}
            assert all((31-v) % modulus not in first for v in first)
            reflected = {(31-v) % modulus for v in first}
            assert rows[800] <= reflected
            assert max(len(sums & {x+d for x in sums}) for d in range(1, 51)) == 4
        print("phase model: modulus, pair classes, four classes, core:",
              modulus, len(sums), len(fourth), sorted(core))

    # Half-integral feasible vectors suffice. Compare the forced-coordinate
    # rule against direct enumeration for small residue systems.
    tests = 0
    for q in range(2, 6):
        group = tuple(range(q))
        for r in subsets(group, q):
            if not r:
                continue
            pair = {(x+y) % q for x in r for y in r}
            missing = set(group) - {(s+x) % q for s in pair for x in r}
            if not missing:
                continue
            for anchors in subsets(group, q):
                for t in group:
                    rows = [[(g-h) % q for h in anchors] for g in missing]
                    forced = set()
                    while True:
                        zero = (set(group)-pair) | {(t-x) % q for x in forced}
                        choices = [[v for v in vs if v not in zero] for vs in rows]
                        if forced & zero or not all(choices):
                            predicted = False
                            break
                        extra = {vs[0] for vs in choices if len(vs) == 1} - forced
                        if not extra:
                            predicted = True
                            break
                        forced.update(extra)
                    def feasible(values):
                        z = dict(zip(sorted(pair), values))
                        return (all(sum(z.get(v, 0) for v in vs) >= 2 for vs in rows)
                                and all(z.get(v, 0)+z.get((t-v) % q, 0) <= 2 for v in group))
                    exact = any(feasible(v) for v in product(range(3), repeat=len(pair)))
                    assert predicted == exact
                    tests += 1
    print("finite linear feasibility versus half-integral enumeration:", tests)

    modulus = 1000
    group = set(range(modulus))
    pair = {sum(w) for w in combinations_with_replacement(four, 2)}
    triple = {sum(w) for w in combinations_with_replacement(four, 3)}
    special = ((200, 1, 1), (400, 1, 2), (600, 30, 1), (800, 30, 2))
    protected = group - {(g-v) % modulus for g, s, d in special for v in pair-{s}}
    protected.update(g-s+d*modulus for g, s, d in special)
    by_residue = defaultdict(list)
    for h in protected:
        by_residue[h % modulus].append(h)
    options = {g: [h for s in pair for h in by_residue[(g-s) % modulus]]
               for g in group-triple}
    assert all(len(choices) >= 2 for choices in options.values())
    for g, s, d in special:
        assert sorted(options[g]) == [g-s, g-s+d*modulus]
    allowed = {w for w in product((0,1), repeat=3)
               if all(w[i] or w[j] for i,j in combinations(range(3), 2))}
    assert len(allowed) == 4 and min(map(sum, allowed)) == 2
    assert not any(tuple(1-x for x in reversed(w)) in allowed for w in allowed)
    print("two-anchor rows, admissible triple types:", len(special), sorted(allowed))
    period = 3*modulus
    mask = set()
    for k in range(3):
        mask.update((k*modulus, k*modulus+50))
        if k != 0:
            mask.add(k*modulus+1)
        if k != 1:
            mask.add(k*modulus+30)
    for j in range(period):
        if j % modulus in options:
            assert any((j-h) % period in mask for h in options[j % modulus])
    collisions = {i for i in mask if (31-i) % period in mask}
    assert len(collisions) == 2
    print("sharp periodic mask: collisions, period:", len(collisions), period)
    for q in (3, 4, 9):
        protected = {0}
        for g in range(1, q):
            protected.update((g, g+(2 if g == 2 else 1)*q))
        period = 3*q
        mask = {0, 2*q}
        assert all(any((m-h) % period in mask for h in protected)
                   for m in range(period) if m % q)
        assert sum((-x) % period in mask for x in mask) == 1
    # Edges at the prescribed distances must switch colour. Two times a
    # common multiple suffices to represent all compatible colourings here
    # for purposes of deciding whether any such colouring exists.
    for ds in subsets(tuple(range(1, 9)), 3):
        if not ds:
            continue
        period = 2*lcm(*ds)
        colours = {}
        compatible = True
        for start in range(period):
            if start in colours:
                continue
            colours[start] = 0
            pending = [start]
            while pending:
                j = pending.pop()
                for d in ds:
                    k = (j+d) % period
                    if k in colours:
                        if colours[k] == colours[j]:
                            compatible = False
                    else:
                        colours[k] = 1-colours[j]
                        pending.append(k)
        assert compatible == (len({d & -d for d in ds}) == 1)
    print("one-residue sharp masks and two-adic distance systems:", 3, 8+28+56)
    odd_cycles = 0
    for d, e in combinations(range(1, 13), 2):
        common = gcd(d, e)
        a, b = d//common, e//common
        length = a+b
        if length % 2 == 0:
            continue
        cycle = [j*d for j in range(b+1)] + [i*e for i in range(a-1, 0, -1)]
        assert len(set(cycle)) == len(cycle) == length
        assert all(abs(cycle[i-1]-cycle[i]) in (d, e) for i in range(length))
        period = common*length
        inv = pow(a, -1, length)
        keep = {k for k in range(period) if ((k//common)*inv % length) % 2 == 0}
        assert all(k in keep or (k-step) % period in keep
                   for k in range(period) for step in (d, e))
        assert sum((common-1-k) % period in keep for k in keep) == common
        odd_cycles += 1
    print("sharp odd-cycle coefficients:", odd_cycles)


def polynomial_digit_checks():
    """Local mixed-radix identities. Small parameters test arithmetic, not basis existence."""
    q, p = 3, 5
    # Encode F_3[t] coefficients as ternary digits.
    def coeffs(value):
        digits = []
        while value:
            digits.append(value % q)
            value //= q
        return digits

    def encode(digits):
        return sum((a % q)*q**i for i, a in enumerate(digits))

    def multiply(x, y):
        a, b = coeffs(x), coeffs(y)
        c = [0] * (len(a)+len(b))
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                c[i+j] += u*v
        return encode(c)

    def remainder(x, divisor):
        a, b = coeffs(x), coeffs(divisor)
        assert b[-1] == 1
        for i in range(len(a)-len(b), -1, -1):
            factor = a[i+len(b)-1] % q
            for j, u in enumerate(b):
                a[i+j] -= factor*u
        return encode(a[:len(b)-1])

    def monic(degree):
        return range(q**degree, 2*q**degree)

    def irreducible(f, degree):
        return all(remainder(f, h) for d in range(1, degree//2+1) for h in monic(d))

    moduli = (q, encode([1, 2, 0, 1]))
    assert irreducible(moduli[1], 3)
    logs = []
    for g in moduli:
        order = q**(len(coeffs(g))-1) - 1
        for root in range(1, order+1):
            log, v = {}, 1
            while v not in log:
                log[v] = len(log)
                v = remainder(multiply(v, root), g)
            if len(log) == order:
                logs.append(log)
                break
    assert len(logs) == 2
    bases = (q-1, p, q**3-1, p)
    labels = []
    for level, degree in ((1, 2), (2, 4)):
        for f in monic(degree):
            if not irreducible(f, degree):
                continue
            value, place, digits = 0, 1, []
            for i in range(level):
                digits.extend((logs[i][remainder(f, moduli[i])], (f+2*i) % p))
            for d, base in zip(digits, bases):
                value += d*place
                place *= base
            value += (1+f)*place  # An unnormalised top coefficient.
            labels.append((f, level, value, digits))
    products = set()
    carries = set()
    for words in combinations_with_replacement(labels, 3):
        n = sum(w[2] for w in words)
        j = min(w[1] for w in words)
        f = multiply(multiply(words[0][0], words[1][0]), words[2][0])
        assert f not in products
        products.add(f)
        carry = 0
        for column in range(2*j):
            base = bases[column]
            digit = n % base
            n //= base
            if column % 2 == 0:
                i = column//2
                assert logs[i][remainder(f, moduli[i])] == (digit-carry) % base
                carries.add(carry)
            total = carry + sum(w[3][column] for w in words)
            assert total % base == digit
            carry = total//base
            assert 0 <= carry <= 2
    assert carries == {0, 1, 2}
    print("polynomial labels, unordered triples, odd-column carries:",
          len(labels), len(products), sorted(carries))


if __name__ == "__main__":
    start = process_time()
    window_checks()
    modular_checks()
    sidon_checks()
    unrestricted_checks()
    phase_checks()
    polynomial_digit_checks()
    print(f"CPU seconds: {process_time()-start:.3f}")
