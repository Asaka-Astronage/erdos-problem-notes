#!/usr/bin/env python3
"""(P3) の構成の検査：PG(2,q)（q 奇素数）で、円錐曲線 A と、A に乗らない点 O、O を通り A と交わらない直線 r 本を使う。
O と r 本の直線の残りの点と、A の s 点を抜く。残り n = q^2+q-rq-s 点。全ての直線の跡の大きさを数え、
最小の区画 >= n/q - 3、PBD であること（平面の直線の跡なので自動）を整数で確かめる。"""

import sys, itertools


def plane(q):
    pts = (
        [(1, y, z) for y in range(q) for z in range(q)]
        + [(0, 1, z) for z in range(q)]
        + [(0, 0, 1)]
    )

    lines = [
        [i for i, p in enumerate(pts) if (a * p[0] + b * p[1] + c * p[2]) % q == 0]
        for (a, b, c) in pts
    ]
    return pts, lines


def run(q):
    pts, lines = plane(q)
    # Verify the ambient plane incidence before taking traces.
    pairs = [0] * (len(pts) ** 2)
    for line in lines:
        for i, j in itertools.combinations(line, 2):
            pairs[i * len(pts) + j] += 1
    assert all(
        pairs[i * len(pts) + j] == 1
        for i, j in itertools.combinations(range(len(pts)), 2)
    )
    A = {
        i for i, (x, y, z) in enumerate(pts) if (y * y - x * z) % q == 0
    }  # 円錐曲線 y^2 = xz
    assert len(A) == q + 1 and all(len(A & set(L)) <= 2 for L in lines)
    through = [[] for _ in pts]
    for L in lines:
        for i in L:
            through[i].append(L)
    ext = lambda i: [L for L in through[i] if not (A & set(L))]
    O = max(range(len(pts)), key=lambda i: len(ext(i)))
    E = ext(O)
    assert O not in A and len(E) >= (q - 2) / 2
    worst = None
    sizes_max = 0
    Alist = sorted(A)
    for r in range(0, len(E) + 1):
        for s in range(0, q):
            dele = {O} | {i for L in E[:r] for i in L} | set(Alist[:s])
            n = len(pts) - len(dele)
            assert n == q * q + q - r * q - s
            tr = [len([i for i in L if i not in dele]) for L in lines]
            blocks = [t for t in tr if t >= 2]
            assert (
                sum(t * (t - 1) // 2 for t in blocks) == n * (n - 1) // 2
            )  # 全点対がちょうど1区画
            assert max(blocks) < n and len(set(blocks)) <= 6
            mn = min(blocks)
            assert mn * q >= n - 3 * q, (q, r, s, mn, n)  # mn >= n/q - 3
            sizes_max = max(sizes_max, len(set(blocks)))
            d = n / q - mn
            if worst is None or d > worst[0]:
                worst = (d, r, s, n, mn)
    return len(E), worst, sizes_max


for q in (5, 7, 11, 13, 17, 19, 23):
    e, w, sm = run(q)
    print(
        f"q={q}: O を通る外線 {e} 本（(q+1)/2={(q + 1) // 2}）, 全 (r,s) で min区画 >= n/q-3 成立, 最悪の n/q-min={w[0]:.3f} (r={w[1]},s={w[2]},n={w[3]},min={w[4]}), 区画の大きさの種類の最大={sm}"
    )
