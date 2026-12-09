#!/usr/bin/env python3
"""Bruck-Ryser で消える位数と、連続して消える対 (k,k+1) の数え上げ（厳密、整数計算）。
BR: k ≡ 1,2 (mod 4) かつ k が二平方和でない（= 3 mod 4 の素因数が奇数冪で現れる）なら位数 k の射影平面は無い。
位数 10 は Lam–Thiel–Swiercz により無い（BR では消えない）。素数冪の位数は存在する。"""

import sys
from math import isqrt

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def sum2sq(n):
    return all(not (p % 4 == 3 and e % 2 == 1) for p, e in factor(n).items())


def sum2sq_brute(n):
    a = 0
    while a * a <= n:
        b = isqrt(n - a * a)
        if a * a + b * b == n:
            return True
        a += 1
    return False


def br_dead(k):
    return k % 4 in (1, 2) and not sum2sq(k)


def prime_power(k):
    return len(factor(k)) == 1


assert all(sum2sq(n) == sum2sq_brute(n) for n in range(1, 5000))
dead = [k for k in range(2, N) if br_dead(k)]
assert not any(prime_power(k) for k in dead)  # BR は素数冪を消さない（整合の検査）
pairs = [k for k in range(2, N - 1) if br_dead(k) and br_dead(k + 1)]
assert all(k % 4 == 1 for k in pairs)
triples = [k for k in pairs if br_dead(k + 2)]
assert not triples  # k+2 ≡ 3 (mod 4) なので3連続は起きない
print(f"範囲 2 <= k < {N}")
print(
    f"BR で消える位数: {len(dead)} 個（うち k≡1: {sum(k % 4 == 1 for k in dead)}, k≡2: {sum(k % 4 == 2 for k in dead)}）"
)
print(
    f"位数10（Lam）: BR では消えない = {not br_dead(10)}。9 と 11 は素数冪なので Lam は連続対を増やさない"
)
print(f"連続対 (k,k+1) が両方 BR で消える k: {len(pairs)} 個")
print("一覧:", pairs)
for lo in range(0, N, 100):
    print(f"  {lo:4d}-{lo + 99:4d}: {sum(lo <= k < lo + 100 for k in pairs)} 個")
ap = [k for k in pairs if k % 1764 == 741]
print(
    "k ≡ 741 (mod 1764) の対:",
    ap,
    "（741: mod4=%d, mod9=%d, mod49=%d）" % (741 % 4, 741 % 9, 741 % 49),
)


# 素数冪でも BR 死でも 10 でもない「不明」の位数に挟まれない、確実に平面が無い長さ2の窓の後、次の確実な位数（素数冪）までの距離
def next_pp(k):
    while not prime_power(k):
        k += 1
    return k


print(
    "対 k について、k 以上で最小の素数冪 q と d=q-k（先頭20個）:",
    [(k, next_pp(k), next_pp(k) - k) for k in pairs[:20]],
)
for M in (10**4, 10**5, 10**6):
    c = sum(1 for k in range(1, M, 4) if br_dead(k) and br_dead(k + 1))
    print(f"k < {M}: 連続対 {c} 個（k≡1 mod 4 の中の割合 {c / (M / 4):.4f}）")
