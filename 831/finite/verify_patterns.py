"""Exhaustive check of the finite case split in RESULT.md. Uses only Python integers."""
from collections import Counter
from itertools import combinations, permutations, product

V = tuple(range(5))
PAIRS = tuple(combinations(V, 2))
TRIPLES = tuple(combinations(V, 3))
QUADS = tuple(combinations(V, 4))
INDEX = {t: i for i, t in enumerate(TRIPLES)}

# Used only at the end to cross-reference sallerk's numbering.
PUBLISHED = {
    "0010120211": 0,
    "0010120212": 1,
    "0011001122": 2,
    "0011011202": 5,
    "0011021202": 7,
    "0011021210": 8,
    "0011021212": 9,
    "0011021220": 10,
    "0011022201": 11,
    "0011122002": 12,
    "0011122010": 13,
    "0011221220": 14,
}


def colour(word, *vertices):
    return word[INDEX[tuple(sorted(vertices))]]


def normalize(word):
    names = {}
    return "".join(names.setdefault(c, str(len(names))) for c in word)


def possible(word):
    if max(Counter(word).values()) > 4:  # Harborth--Mengersen, f(5) = 4.
        return False
    for a, b in PAIRS:
        if len({colour(word, a, b, c) for c in V if c not in (a, b)}) == 1:
            return False
    for q in QUADS:
        if 3 in Counter(colour(word, *t) for t in combinations(q, 3)).values():
            return False
    return True


def census():
    words = set()
    for letters in product("012", repeat=10):
        word = "".join(letters)
        if len(set(word)) == 3 and normalize(word) == word and possible(word):
            words.add(word)
    labelled = len(words)
    permutations_of_triples = [
        [INDEX[tuple(sorted((p[a], p[b], p[c])))] for a, b, c in TRIPLES]
        for p in permutations(V)
    ]
    representatives = []
    while words:
        word = min(words)
        orbit = {normalize(word[i] for i in perm) for perm in permutations_of_triples}
        assert orbit <= words
        representatives.append(word)
        words.difference_update(orbit)
    return labelled, representatives


def obstruction(word):
    def r(*pts):
        return colour(word, *pts)

    for c, d in PAIRS:
        others = tuple(i for i in V if i not in (c, d))
        equal = [(a, b) for a, b in combinations(others, 2) if r(a, b, c) == r(a, b, d)]
        if len(equal) == 2:
            return "T", (c, d), equal

    diagonals = []
    for q in QUADS:
        triangles = list(combinations(q, 3))
        counts = Counter(r(*t) for t in triangles)
        if sorted(counts.values()) == [2, 2]:
            pairs = [sorted(set.intersection(*(set(t) for t in triangles if r(*t) == col)))
                     for col in sorted(counts)]
            diagonals.append(tuple(pairs[0] + pairs[1]))
    if len(diagonals) >= 2:
        return "P", diagonals

    # Four equal circles through w along a four-cycle imply a parallelogram.
    for a, b, c, d, w in permutations(V):
        if (r(w, a, c) == r(w, b, c) == r(w, a, d) == r(w, b, d)
                and len({r(*t) for t in combinations((a, b, c, d), 3)}) == 1):
            return "O", (a, b, c, d, w)

    for diag in diagonals:
        w, = set(V) - set(diag)
        for a, b, c, d in permutations(diag):
            if {a, b} not in (set(diag[:2]), set(diag[2:])):
                continue
            if r(w, c, d) == r(w, a, d) == r(w, b, c):
                return "L", (a, b, c, d, w)
            if (r(a, b, c) == r(w, a, c) == r(w, b, d)
                    and r(c, d, a) == r(w, a, d) == r(w, b, c)):
                return "S", (a, b, c, d, w)
            if (r(w, a, c) == r(w, b, c) == r(w, a, d) == r(w, b, d)
                    and r(w, a, b) == r(a, c, d) and r(w, c, d) == r(c, a, b)):
                return "H", (a, b, c, d, w)
    raise AssertionError(("unresolved pattern", word))


if __name__ == "__main__":
    labelled, representatives = census()
    print("labelled partitions:", labelled, "orbits:", len(representatives))
    for word in representatives:
        print(f"{PUBLISHED.get(word, '?'):>2} {word}", *obstruction(word))
    assert set(representatives) == set(PUBLISHED)
