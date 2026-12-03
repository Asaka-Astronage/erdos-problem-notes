"""有限の証人と小窓を整数比較だけで検査する。外部パッケージは不要。"""

from itertools import permutations, product
from sys import argv
from time import process_time


CORE = (1, 0, 3, 2)
REPAIR = (-7, -5, -2, -57, -49, -27)


def avoids(word, length):
    positions = {value: i for i, value in enumerate(word)}
    assert len(positions) == len(word)
    for a in positions:
        for b in positions:
            if b <= a:
                continue
            step = b - a
            values = [a + j * step for j in range(length)]
            if all(value in positions for value in values):
                ranks = [positions[value] for value in values]
                if ranks == sorted(ranks) or ranks == sorted(ranks, reverse=True):
                    return False
    return True


def certificate(word):
    """有限語＋2進順の無限の尾。一致しない場合は None。"""
    position = {x: i for i, x in enumerate(word)}
    preference = {}
    triples = []
    unfinished = {}
    for i, a in enumerate(word):
        unfinished[a] = []
        for b in word[i + 1:]:
            h = b - a
            c, e = b + h, b + 2 * h
            if c in position:
                if position[c] > position[b]:
                    if position.get(e, len(word)) >= position[c]:
                        return None
                    triples.append((a, b, c, e))
            elif e not in position:
                power = abs(h) & -abs(h)
                node = (power, a % power)
                bit = (b // power) % 2
                if preference.setdefault(node, bit) != bit:
                    return None
                unfinished[a].append(b)
    return preference, triples, unfinished


def repair_candidates(word, fixed_size):
    """適合なら None、救済不能なら空組。ほかは必須候補の選言。"""
    position = {x: i for i, x in enumerate(word)}
    first_demand = {}
    conflict = None
    for i, a in enumerate(word):
        for b in word[i + 1:]:
            h = b - a
            c, e = b + h, b + 2 * h
            if c in position:
                if position[b] < position[c] <= position.get(e, len(word)):
                    if e in position or position[c] < fixed_size:
                        return ()
                    return (e,)
            elif e not in position:
                power = abs(h) & -abs(h)
                node = power, a % power
                bit = (b // power) % 2
                old_bit, old_c, old_e = first_demand.setdefault(node, (bit, c, e))
                if bit != old_bit and conflict is None:
                    conflict = tuple(sorted({c, e, old_c, old_e}))
    return conflict


def shortest_binary_repair(prefix, maximum):
    for budget in range(maximum + 1):
        seen = set()

        def search(word):
            if word in seen:
                return None
            seen.add(word)
            candidates = repair_candidates(word, len(prefix))
            if candidates is None:
                assert certificate(word) is not None
                return word
            if len(word) == len(prefix) + budget:
                return None
            for value in candidates:
                for i in range(len(prefix), len(word) + 1):
                    found = search(word[:i] + (value,) + word[i:])
                    if found is not None:
                        return found
            return None

        witness = search(prefix)
        print(f"2進末尾・追記上限 {budget}: {len(seen)} 語を検査、証人 {witness}")
        if witness is not None:
            return budget
    return None


def check_two_targets(maximum_length, cpu_limit=45):
    """指定資料の (0,1,-1) に ±2 を追加する問題。候補の絶対値は自由。"""
    if maximum_length < 5:
        print("固定した3点と両目標の5点が全長上限を超える", maximum_length)
        return
    fixed_size = 3
    seen = set()
    visits = 0
    start = process_time()

    def search(word):
        nonlocal visits
        if word in seen:
            return None
        if len(word) < maximum_length and len(seen) < 100000:
            seen.add(word)
        visits += 1
        if visits % 1024 == 0 and process_time() - start > cpu_limit:
            raise TimeoutError
        remaining = maximum_length - len(word)
        if remaining == 0:
            return word if certificate(word) is not None else None
        position = {x: i for i, x in enumerate(word)}
        deadlines = {}
        demands = {}
        for i, a in enumerate(word):
            for b in word[i + 1:]:
                h = b - a
                c, e = b + h, b + 2 * h
                if c in position:
                    if position[b] < position[c] <= position.get(e, len(word)):
                        if e in position or position[c] < fixed_size:
                            return None
                        deadlines[e] = min(deadlines.get(e, len(word)), position[c])
                        if len(deadlines) > remaining:
                            return None
                elif e not in position:
                    power = abs(h) & -abs(h)
                    node = power, a % power
                    bit = (b // power) % 2
                    demands.setdefault(node, ([], []))[bit].append((c, e))
        # 各衝突は四つの外挿点の少なくとも一つを必要とする。
        clauses = {frozenset((e,)) for e in deadlines}
        for left, right in demands.values():
            for pair in left:
                for other in right:
                    clauses.add(frozenset(pair + other))
        if not clauses:
            assert certificate(word) is not None
            return word
        ordered = sorted(clauses, key=lambda values: (len(values), tuple(sorted(values))))
        if remaining == 1:
            candidates = ordered[0].intersection(*ordered[1:])
        else:
            occupied = set()
            disjoint_count = 0
            for clause in ordered:
                if occupied.isdisjoint(clause):
                    disjoint_count += 1
                    occupied.update(clause)
            if disjoint_count > remaining:
                return None
            candidates = ordered[0]
        for x in sorted(candidates):
            for i in range(fixed_size, deadlines.get(x, len(word)) + 1):
                result = search(word[:i] + (x,) + word[i:])
                if result is not None:
                    return result
        return None

    prefix = (0, 1, -1)
    try:
        found = search(prefix + (2, -2)) or search(prefix + (-2, 2))
    except TimeoutError:
        print("時間上限で未判定", maximum_length, visits)
        return
    print("両目標・全長上限", maximum_length, "訪問数", visits, "証人", found,
          "CPU秒", round(process_time() - start, 3))


def dyadic_orders(values):
    if len(values) == 1:
        yield tuple(values)
        return
    for first, second in product(dyadic_orders(values[::2]), dyadic_orders(values[1::2])):
        yield first + second
        yield second + first


def check_matrix(n):
    left = list(dyadic_orders(tuple(range(n))))
    right = [tuple(n + x for x in w) for w in left]
    quads = [
        (a, a + h, a + 2 * h, a + 3 * h)
        for h in range(1, (2 * n - 1) // 3 + 1)
        for a in range(2 * n - 3 * h)
    ]
    rows = set()
    valid = 0
    for p in left:
        row = []
        for q in right:
            rank = {x: i for i, x in enumerate(p + q)}
            ok = all(
                not (rank[a] < rank[b] < rank[c] < rank[d]
                     or rank[d] < rank[c] < rank[b] < rank[a])
                for a, b, c, d in quads
            )
            row.append(ok)
            valid += ok
        rows.add(tuple(row))
    assert valid == 2 ** (n // 4 - 1) * 3 ** (3 * n // 4)
    assert len(rows) == 2 ** (n - 1)
    print(f"半区間長 {n}: 適合 {valid} 組、異なる行 {len(rows)}")


def reverse_bits(x, depth):
    return sum(((x >> j) & 1) << (depth - 1 - j) for j in range(depth))


def check_lift(m, reflection_mask, residue_order):
    # 窓を広げても既出同士の順序は不変。桁数はこの検査の点を区別するために使う。
    values = list(range(-60 * m, 12 * m))
    depth = (72).bit_length()
    residue_rank = {r: i for i, r in enumerate(residue_order)}

    def key(x):
        quotient, residue = divmod(x, m)
        if reflection_mask & (1 << residue):
            quotient = 3 - quotient
        outer = residue_rank[residue]
        if quotient in CORE:
            return (0, outer, CORE.index(quotient), 0)
        if quotient == -1:
            return (1, -outer, 1, 0)
        return (1, -outer, 0, -reverse_bits(quotient, depth))

    word = sorted(values, key=key)
    assert set(word[:4 * m]) == set(range(4 * m))
    assert avoids(word, 4)
    rest = [x for x in word[4 * m:] if key(x)[2] == 0]
    assert len(word) - 4 * m - len(rest) == m
    assert avoids(rest, 3)


def main():
    start = process_time()
    assert certificate(CORE) is None
    bits, triples, unfinished = certificate(CORE + REPAIR)
    assert all(bit == 1 for bit in bits.values())
    print("有限証人の順に現れる3項と保護する第4項", triples)
    print("両外挿点が未収録の各 a に対する b", unfinished)
    print("1の子を先にする節点 (法, 剰余)", sorted(bits))
    assert shortest_binary_repair(CORE, 6) == 6
    for n in range(3, 8):
        count_all = 0
        count_tail = 0
        for word in permutations(range(n)):
            count_all += avoids(word, 4)
            count_tail += certificate(word) is not None
        print(f"N={n}: A={count_all}, B(例外0)={count_tail}")
    for n in (4, 8):
        check_matrix(n)
    for m in (1, 2, 4):
        orders = list(dyadic_orders(tuple(range(m))))
        masks = sorted({0, (1 << m) - 1, ((1 << m) - 1) // 3})
        for order in orders:
            for mask in masks:
                check_lift(m, mask, order)
        print(f"{m} 重化：剰余順 {len(orders)} 通り、反射 {len(masks)} 通りを確認")
    print(f"CPU {process_time() - start:.3f} 秒")


if __name__ == "__main__":
    if len(argv) == 3 and argv[1] == "--targets":
        check_two_targets(int(argv[2]))
    else:
        main()
