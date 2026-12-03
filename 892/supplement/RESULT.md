> 独立した数学的査読・主定理の Lean 検証は記録されていない。この後続草稿の主張は検証待ち。先の有限結果・帰着は [別稿](../finite/RESULT.md) に示す。


# Erdős #892 の gcd に関する問いへの肯定解

**原問の gcd に関する問いは Yes。絶対定数として $D=1024$ が使える。** (G) を満たすすべての有限非空集合 $F=\{f_1<\cdots<f_m\}$ について、原始的な $2\le a_1<\cdots<a_m$ を、全 $i$ で $a_i\le Df_i$ となるように取れる。ここで (G) は $d<b<c$ の三元が $\gcd(b,c)=d$ を満たすことを禁じる。同じ $D$ が無限列にも通用する。§4 前半は一様定数の存在を手計算で証明し、後半は整数演算で追試できる有限和を使って $1024$ を示す。

証明で効いたのは、素因数を一つ消した後の**符号による数え上げ**である。素数を $I_k=[k^3,(k+1)^3)$ に分ける。各区間に素因数が高々一つのとき、$I_k$ の素因数を消すのに必要なラベルは、区間番号 $k$ のほかには $k$ 通りしかない。同じラベルなら、圧縮後の整数は互いに割り合わない（補題 1）。一般の入力では同一区間の素因数対を先に割り出し、割り出した部分もラベルに含める。その費用は収束級数で抑えられ、全ラベルを一つの原始集合にまとめても各入力の締切を守れる（§§2–4）。

## 1. 素因数を一つ消して反鎖にする

素数 $p$ が属する $I_k$ の番号を $\lambda(p)=k$ とする。正整数 $u$ が各 $I_k$ から、**重複度込みで**高々一つの素因数しか持たないとき、以下では条件 (S) を満たすと言う。特に $u$ は平方因子を持たない。$1$ も (S) を満たす。$S(u)$ は $u$ の素因数集合とする。

**補題 1.** 有限集合 $E$ が (G) を満たし、その全元が (S) を満たすとする。各 $b\in E$ にラベルと整数 $x_b$ を割り当てて、同じラベルの相異なる入力に対して、一方の $x_b$ が他方を割ることを防げる。特に同じラベルの $x_b$ は重複なく反鎖をなす。ラベルは $*$ または $(k,j)$、$1\le j\le k$ でよく、$*$ では $x_b=b$、$(k,j)$ では $k^3x_b\le b$ となる。

1. $d\in E$ に真の倍数が $E$ 内にあれば一つ $e_d$ を固定し、$R_d=S(e_d/d)$ とする。$e_d$ は平方因子を持たないので $R_d$ は $S(d)$ と交わらず、(S) により各区間の素数を高々一つ含む。$d$ のどの真の倍数 $b\in E$ に対しても $R_d\cap S(b)$ は空でない。実際、$b=e_d$ なら明らかで、$b\ne e_d$ なら $\gcd(b/d,e_d/d)=1$ とすると $\gcd(b,e_d)=d$ が (G) に反する。
2. $E$ 内に真の約数を持たない $b$ にはラベル $*$ と $x_b=b$ を与える。これらは互いに割り合わない。残りの $b$ について

   $$
   t(d,b)=\min_{p\in R_d\cap S(b)}\lambda(p),\qquad
   k_b=\max_{\substack{d\in E,\ d\mid b\\d<b}}t(d,b)
   $$

   とおき、最大を実現する下位元を $d_b$ とする。$I_{k_b}$ に属する $b$ の素因数はただ一つあり、これを $p_b$ とする。$p_b\in R_{d_b}$ なので $p_b\nmid d_b$ である。
3. $x_b=b/p_b$、$j_b=|\{p\in S(b):\lambda(p)\le k_b\}|$ とし、ラベルを $(k_b,j_b)$ とする。(S) により $1\le j_b\le k_b$。また $p_b\ge k_b^3$ であり、$d_b\mid x_b$ である。
4. 同じラベル $(k,j)$ の二元が $b\mid c$、$b<c$ を満たすことはない。もしそうなら $t(b,c)\le k_c=k$ だから、$c$ は最初の $k$ 区間の中に $R_b$ の素数を持つ。この素数は $b$ に属さず、$b$ の全素因数は $c$ に残るので、$j_c\ge j_b+1$ となる。
5. 同じラベルで $x_b\mid x_c$ と仮定する。$x_b,x_c$ はいずれも最初の $k-1$ 区間にちょうど $j-1$ 個の素因数を持つ。整除によって一方の集合は他方の部分集合だから、この二つの素因数集合は等しい。
6. $d_b\mid x_b\mid x_c<c$ より、$d_b$ は $c$ の真の約数である。$t(d_b,c)\le k_c=k$ なので、$R_{d_b}\cap S(c)$ は最初の $k$ 区間のどこかに素数を持つ。最初の $k-1$ 区間にあれば、前項によりそれは $b$ の素因数でもあり、$t(d_b,b)=k$ に反する。従ってこの素数は $I_k$ にある。
7. $R_{d_b}$ の $I_k$ における素数は $p_b$ ただ一つで、$c$ の $I_k$ における素数は $p_c$ ただ一つである。ゆえに $p_b=p_c$。$x_b\mid x_c$ に掛け戻すと $b\mid c$ となり、項 4 により $b=c$。これは $x_b=x_c$ の場合の単射性も示す。以上で補題が従う。

復元用の素数は上位元 $b$ ごとに選べる。$t(d,b)$ を下位元ごとに最小化してから最大を取る順序により、項 6 では $b$ が選んだ $d_b$ を別の入力 $c$ に使える。

例えば $E=\{1,22,58,319\}$ で $22=2\cdot11$、$58=2\cdot29$、$319=11\cdot29$。$1$ の真の倍数は対ごとに素因数を共有するが、三元全体の gcd は $1$ である。$e_1=22$ を選ぶと、$22,58$ からは $2$ を、$319$ からは $11$ を消す。$58$ と $319$ の残りはいずれも $29$ だが、前者のラベルは $(1,1)$、後者は $(2,1)$ で区別できる。

$j$ の役割は $E=\{1,11,22\}$ に現れる。$e_1=11$、$e_{11}=22$ と選ぶと、$11$ と $22$ からはいずれも第 $2$ 区間の $11$ が消え、残りは $1$ と $2$ で割り合う。前者の $j$ は $1$、後者の $j$ は $2$ なので、補題では別のラベルを受け取る。

## 2. 同一区間の素因数対を外に出す費用

$\sigma=7/8$ とする。同じ $I_k$ に属する素数二つの積 $pq$ 全体を $\mathcal G$ とする。$p=q$ も許す。これらの積で生成される乗法半群を $\mathcal S$ とし、空積 $1$ を含める。

1. $I_k$ に属する整数の個数は $3k^2+3k+1\le7k^2$。各 $p\in I_k$ は $k^3$ 以上だから、

   $$
   \sum_{g\in\mathcal G}g^{-\sigma}
   \le\sum_{k\ge1}\left(\sum_{p\in I_k}p^{-\sigma}\right)^2
   \le49\sum_{k\ge1}k^{4-6\sigma}
   =49\sum_{k\ge1}k^{-5/4}<\infty .
   $$

   内側の和は素数について取る。
2. $\sum_{s\in\mathcal S}s^{-\sigma}\le\prod_{g\in\mathcal G}(1-g^{-\sigma})^{-1}<\infty$。各 $s$ は右辺の展開に少なくとも一度現れる。積の収束は項 1 と $g\ge4$ から従う。
3. 入力整数 $n$ から、現在の商を割る $g\in\mathcal G$ がある限り、最小のものを割り取る。整数が毎回小さくなるので停止し、$n=s u$、$s\in\mathcal S$ を得る。残った $u$ に同一区間の素因数が重複度込みで二つあれば、さらに割り取れたはずである。従って $u$ は (S) を満たす。
4. $s$ が等しい入力を集め、その商 $u$ の集合を $E_s$ とする。元の $F$ が (G) なら $E_s$ も (G) を満たす。相異なる三元の禁止関係があれば $\gcd(su,sv)=s\gcd(u,v)$ によって $F$ に戻る。この計算は $s$ と $u$ に共通因子があっても成り立つ。

## 3. ラベルを付けた反鎖を一つの原始集合にまとめる

**補題 2.** 可算個または有限個のラベル $i$ に正整数の費用 $v_i$ があり、ある $0<\sigma<1$ で $Z=\sum_i v_i^{-\sigma}<\infty$ とする。組 $(i,m)$、$m\ge1$ に整数 $T(i,m)\ge2$ を割り当てられ、

$$
 T(i,m)\le C v_i m,\qquad
 T(i,m)\mid T(i',m')\ \Longrightarrow\ i=i'\ \text{かつ}\ m\mid m'
$$

が成り立つ。この写像は単射で、$C$ は $\sigma,Z$ だけから選べる。従って各ラベル内から反鎖を入力すれば、合わせた像は原始的になる。材料 §4 命題 3 の素数割当てを、重み付きのラベルに拡張して証明する。

符号長で言えば、ラベル分布 $\mu(i)=v_i^{-\sigma}/Z$ での自己情報量は $\sigma\log_2 v_i+\log_2 Z$ ビットである。次の素数割当ては、この費用条件を整数上の識別に使い、ラベル用の素数が本文 $m$ の因数にも現れる場合を処理する。

1. $K=e^2Z$ とする。整数 $L$ を十分大きく取り、$L^{-\sigma}\le1/2$、$K L^{-\sigma}\le1$、かつ全整数 $x\ge1$ で $(Lx,2Lx]$ に $K x^\sigma$ 個を超える素数があるようにする。$\pi(y)$ を $y$ 以下の素数の個数とする。ここで用いる原典の形は、実数 $y\ge20.5$ に対して $\pi(2y)-\pi(y)>3y/(5\log y)$ である（$\log$ は自然対数）。十分大きいすべての $y$ で右辺は $y^\sigma$ を超えるから、その範囲に $L$ を取り、さらに $L^\sigma>K$ とすればよい。[Rosser–Schoenfeld (1962), p. 69, Corollary 3, (3.8)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6)
2. 登録済みの素数集合 $M$ を空から始める。全組 $(i,r)$、$r\ge1$ を $v_i r$ の小さい順に、同値なら固定した順に調べる。$v_i r\le x$ を満たす組は有限個である。実際、$v_i\le x$ なるラベルは $Zx^\sigma$ 個以下で、各ラベルで $r\le x$ である。$r$ の全素因数が現在の $M$ に入っていれば、未登録の素数 $q_{i,r}\in(Lv_i r,2Lv_i r]$ を一つ選び、$M$ に加える。$r=1$ は常にこの条件を満たす。
3. 各段階で $\sum_{q\in M}q^{-\sigma}\le1$ が保たれ、素数を実際に選べることを示す。追加直前にこの上界を仮定する。$M$ の素数だけで作れる整数を $V(M)$ とすると、

   $$
   \sum_i\sum_{r\in V(M)}(v_i r)^{-\sigma}
   =Z\prod_{q\in M}(1-q^{-\sigma})^{-1}\le K .
   $$

   最後は $q^{-\sigma}\le1/2$ と $-\log(1-z)\le2z$（$0\le z\le1/2$）による。
4. 今の重みを $x=v_i r$ とする。既登録の組はすべて今も $r'\in V(M)$ を満たし、重みは $x$ 以下だから、項 3 により個数は $Kx^\sigma$ 以下である。項 1 から新しい素数を確保できる。また過去の組と今回の組はすべて**追加前の**項 3 の和に含まれる。各 $q_{i',r'}>Lv_{i'} r'$ なので、追加後の素数の $-\sigma$ 乗和は $L^{-\sigma}K\le1$。空集合からの帰納法が閉じる。
5. 最終的な素数集合を $M_\infty$ とする。$r\in V(M_\infty)$ なら $(i,r)$ は処理時に登録された。実際、$q\mid r$ の各登録素数は、重みが $q/L$ 未満、従って $v_i r$ 未満の組で既に登録されていた。
6. $m=r z$ とし、$r$ に $M_\infty$ 内の素数べき部分をすべて集める。$T(i,m)=q_{i,r}z$ とおくと、$T(i,m)\le2L v_i m$。その素因数のうち $M_\infty$ に属するものは $q_{i,r}$ だけである。$T(i,m)\mid T(i',m')$ なら、左辺の登録素数が右辺を割るため、両者の登録素数は一致する。割当ての一意性から $(i,r)=(i',r')$。約して $z\mid z'$、従って $m\mid m'$ となる。像が等しければ $z=z'$ でもあり、単射性が従う。

## 4. 全締切に対する一様定数

1. §2 の各 $E_s$ に補題 1 を適用する。全体のラベルを $(s,*)$ または $(s,k,j)$ とする。その費用をそれぞれ $s$、$s k^3$ と定める。使用しないラベルも含めて、語彙全体は $F$ と独立に固定できる。
2. この全ラベルについて、補題 2 の仮定が同じ $\sigma=7/8$ で成立する。実際、

   $$
   \sum_i v_i^{-\sigma}
   =\left(\sum_{s\in\mathcal S}s^{-\sigma}\right)
     \left(1+\sum_{k\ge1}k(k^3)^{-\sigma}\right)<\infty .
   $$

   最初の因子は §2、次の級数の一般項は $k^{-13/8}$ である。
3. $n=su\in F$ に、$E_s$ における $u$ のラベルに対応する全体のラベル $i$ と整数 $x_u$ を割り当てる。補題 1 によって $v_i x_u\le n$。同じラベル内の $x_u$ は重複なく反鎖をなすから、補題 2 で得る $T(i,x_u)$ は、全入力を通じて相異なり、原始的であり、各々 $2Ln$ 以下である。$L$ は項 2 の固定された級数から選んだので絶対定数である。
4. $F$ の小さい順の最初の $r$ 項の像は相異なる $r$ 個で、すべて $2L f_r$ 以下である。像全体を昇順に並べれば第 $r$ 項は $2Lf_r$ 以下であり、$D(F)\le2L$。これがすべての締切を満たす一つの証人である。
5. 無限の (G) 列については、この同じ $D=2L$ を各初期部分に使う。締切を守る原始的な候補列を末尾の一項ずつつなぐ木は、各締切以下の整数が有限個なので有限分岐で、どの深さにも候補がある。任意に深い子孫を持つ頂点には同じ性質を持つ子がある。根からそのような子を選び続ければ、所要の無限原始列が得られる。

**手計算だけの上界。** §2 の和は $49(1+\int_1^\infty x^{-5/4}dx)=245$ 以下。$g^{-\sigma}<1/2$ なので $\sum_{s\in\mathcal S}s^{-\sigma}\le e^{490}$。また $1+\sum_{k\ge1} k^{-13/8}\le 2+8/5<4$ だから $K=e^2Z<e^{494}$ となる。$L=\lceil e^{600}\rceil$ なら $L^{7/8}\ge e^{525}>K$。$\log y=t\ge600$ で $e^{t/8}/t$ は増加し $3e^{75}/(5\cdot600)>1$ なので、§3 の素数の下界も $y^{7/8}$ を超える。これだけでも $D=2\lceil e^{600}\rceil$ が全入力に使える。

### 倍率を 1024 に下げる評価

同じ構成に $L=512$ を使える。以下の有限和は整数演算だけで上から評価した。得られる $1024$ は十分な倍率である。

1. $\log\sum_{s\in\mathcal S}s^{-\sigma}\le\sum_{g\in\mathcal G}-\log(1-g^{-\sigma})$ であり、各項は $g^{-\sigma}/(1-g^{-\sigma})$ 以下である。第 $1$ から第 $32$ 区間の後者の総和の有理上界は $176157035/10^8<1.77$ である。下のコードでは $a_p=\lceil 10^8p^{-7/8}\rceil$ を整数の八乗比較で求め、各項を $10^{-8}$ 刻みで上に丸めた。
2. $k\ge33$ では、区間内の素数はすべて $210$ と互いに素である。連続する $210$ 整数でこの条件を満たすものは $48$ 個なので、区間の素数の個数 $N_k$ は $N_k\le48\lceil(3k^2+3k+1)/210\rceil\le(4/5)k^2$ を満たす。最後は $\lceil y\rceil\le y+1$ で置き換え、$k^2$ で割った上界が $k=33$ で $4/5$ 未満、以後減少することによる。
3. $I_k$ の生成元は重複込みの二素数の組だから、その寄与の上界は

   $$
   \frac{N_k(N_k+1)}{2}\frac{k^{-6\sigma}}{1-k^{-6\sigma}}
   \le\frac{13}{40}k^{-5/4}\quad(k\ge33).
   $$

   実際、$k^{-5/4}$ の係数は $(16/25+4/(5k^2))/(2(1-k^{-21/4}))$ 以下である。従って残りの総和は $\frac{13}{40}\int_{32}^\infty x^{-5/4}dx<0.55$ で抑えられる。よって全ラベルの重みの和は $Z<(18/5)e^{1.77+0.55}<37$ となる。
4. 補題 2 の帰納法で登録素数の $-\sigma$ 乗和の上限を $1/5$ とする。$512^{7/8}>230$ なので各 $q^{-\sigma}<1/200$。このとき補題 2 の項 3 の積は $\log\prod_{q\in M}(1-q^{-\sigma})^{-1}\le\frac{200}{199}\sum_{q\in M}q^{-\sigma}\le40/199$ を満たす。従って同補題の $K$ は $37e^{40/199}<46$ で足りる。追加後も $46/L^\sigma<1/5$ なので帰納法が閉じる。
5. どの $x\ge1$ に対しても、原典の区間素数下界を $x^\sigma$ で割れば

   $$
   \frac{\pi(2Lx)-\pi(Lx)}{x^\sigma}>
   \frac35 L^\sigma\frac{(Lx)^{1/8}}{\log(Lx)}
   \ \ge\ \frac{3e}{40}L^\sigma>46 .
   $$

   中央は $e^{t/8}/t$ の $t>0$ での最小値 $e/8$ による。従って未登録素数も常に見つかり、$D=2L=1024$ が従う。

<details>
<summary>第 32 区間までの有理上界の再計算（標準 Python）</summary>

```python
from bisect import bisect_left
from itertools import combinations_with_replacement
from math import isqrt
M = 10**8
total = 0
pairs = 0
for k in range(1, 33):
    primes = [p for p in range(max(2, k**3), (k+1)**3)
              if all(p % a for a in range(2, isqrt(p)+1))]
    weights = [bisect_left(range(M+1), M**8,
                           key=lambda a: a**8 * p**7) for p in primes]
    for a, b in combinations_with_replacement(weights, 2):
        v = a * b
        den = M*M - v
        total += (M*v + den-1) // den
        pairs += 1
print(total, M, pairs)
assert 100*total < 177*M
```

</details>

## 5. Gilmer 型のエントロピー増加では何が残るか

こちらの対応は外れだった。(G) の有限集合族の補集合に対し、和集合のエントロピーを入力のエントロピー $+O(1)$ で抑える段階が失敗する。Gilmer の定理 1 は、有限な $[m]$ の部分集合の同じ分布から独立に $X,Y$ を抽出し、全 $i$ で $\Pr(i\in X)\le0.01$ とすれば $H(X\cup Y)\ge1.26H(X)$ と述べる。[Gilmer (2022), Theorem 1](https://arxiv.org/pdf/2211.09055#page=2)

$m\ge100$ 個の相異なる素数を取り、全積から一素数ずつ除いた $m$ 個の整数を $F$ とする。すでに原始的で $D(F)=1$。入力を一様に選ぶと、その素因数集合の補集合 $X$ は一様な一点集合であり、定理の周辺確率の仮定を満たす。独立な $Y$ との和集合は、各一点集合を確率 $1/m^2$、各二点集合を確率 $2/m^2$ で取る。そのため、ビット単位で

$$
 H(X)=\log_2 m,\qquad H(X\cup Y)=2\log_2 m-(1-1/m).
$$

増加量は無限に大きくなれる。確率 $1-1/m$ で結果が元の補集合族の外へ出るため、和閉族にある出力の支持サイズの上界が使えない。§1 で必要だったのは、一回の演算の平均エントロピーよりも、同じ符号で比較可能な入力を確実に区別することである。

## 6. 検算とその範囲

- $D=1024$ の評価に用いた第 $32$ 区間までの素数対は $363{,}206$ 組。別計算では、各積 $g$ について $M=10^8$、$u=1+\lfloor\sqrt[8]{\lfloor M^8/g^7\rfloor}\rfloor$ とおいた。$g^{-7/8}<u/M$ だから、$\lceil M u/(M-u)\rceil/M$ が調べる各項の上界になる。整数平方根を三度取って合計すると $176519872/10^8$ となり、こちらも $1.77$ 未満である。
- 素数 $2,5,11,17,29$ について、最初の二つの三次区間からはそれぞれ「選ばない・一方を選ぶ」の三択、第三区間からは二択として、(S) を満たす $18$ 個の整数を作った。その全部分集合のうち空でなく (G) であるものは $14{,}145$ 個。それぞれで $e_d$ の**すべての選択**を調べた（全体で $24{,}906$ 通り）。同じラベルに入った相異なる入力の対 $126{,}006$ 組はすべて、消去後にも互いに割り合わなかった。
- 一連の整数写像も別に検査した。重み $v_i r\le512$ の全組に対して §3 の割当てを小範囲検算用の $L=32$ で実行した。元のラベルは $239$ 個、入力組 $(i,m)$ は $2{,}823$ 個で、うち $122$ 個は $m$ 自体が登録素数を含んでいた。全像で単射性・整除の含意・費用を確認した。さらに $[1,18]$ 内の全 $33{,}965$ 個の非空な (G) 集合に、§2 の分解、最小の $e_d$ による §1 の消去、§3 の符号、昇順への並べ替えを順に適用し、各締切を検査した。この $L=32$ は検算範囲でのみ使用した値である。
- 補題 1 の組合せ論の核心は、任意の有限族を変数とする Lean の定理としても検査した。区間に素数が一つまでという条件を型で表し、gcd に当たる座標ごとの共通部分から、各下位元で使う規則の存在、最大・最小によるラベル選択、消去後の整除を逆にたどる含意までを証明した。付録にコード全文を収めた。Lean が報告した公理は標準の三つだけで、算術的な §§2–4 は本文での証明と有限検算による。

## 7. 原典、先行、未照合の引用

- 原問の比較不能な入力の約束は、指定材料 §1 の紙面照合に従った。Erdős–Sárközy–Szemerédi の報告の p. 42 で、すべての $k$ に対して原始列に $a_k<cb_k$ を要求する問いも確認した。この厳密不等号には、得られた $D$ を $D+1$ にすればよい。[原典 pp. 41–42](https://users.renyi.hu/~p_erdos/1970-09.pdf#page=7)
- 主証明に用いた数論の外部評価は §3 項 1 に正確な仮定を記した Rosser–Schoenfeld の (3.8) である。算術符号には指定材料 §4 の登録素数の着想を使い、必要な拡張を補題 2 で証明した。情報理論の先行からは Gilmer の定理 1 と、辞書に載せた離散射影不等式を本文で確認した。[指定材料 §4](../finite/RESULT.md)・[Gilmer](https://arxiv.org/pdf/2211.09055#page=2)・[Madiman–Tetali, Proposition I](https://arxiv.org/pdf/0901.0044#page=1)
- 問題番号、primitive sequence domination、gcd、entropy、coding の組合せで先行を調べた。公開の #892 作業報告は締切付き有限反鎖への帰着を記し、整除鎖に関する別のノートの §8 は必要条件を鎖の容量から見る方針を述べる。確認した範囲で §1 の消去符号や本問への同じ証明は見つからなかった。文献上の優先権は未確定である。[#892 作業報告](https://erdosproblemaday.com/report/892)・[整除鎖のノート §8](https://www.ulam.ai/research/markov-chain-erdos.pdf)
- **未照合の原典**。Kraft の 1949 年の学位論文は MIT の書誌を開けたが、本文 PDF の取得は拒まれた。辞書で触れた Han の不等式は、初出論文については未照合で、記載した式を Madiman–Tetali の原文で確認した。主証明で使うラベルの評価は §4 項 2 の級数を直接計算し、整数への変換も §3 で証明した。未照合の定理に依存する結論はない。[Kraft の書誌](https://dspace.mit.edu/handle/1721.1/12390)・[射影不等式の式 (3)](https://arxiv.org/pdf/0901.0044#page=1)

2026-11-29 の試行は日本時間 10:51:22 に開始した。ネットでの原典・先行照合は 10:58 頃から 11:06 頃まで。11:47 台に、このファイルから抜き出した Lean 証明と整数演算のコードをそれぞれ再実行して結果を確認した。最終稿の確認は 11:51:28。

## 8. もう数時間あれば試すこと

- **高**　登録素数を後から追加しても以前の割当てと衝突しないという補題 2 の帰納法を形式化し、付録の検査を整数上の有限一様評価まで延ばす。
- **中**　$1024$ を下げる際は、素数を割り当てる段階の重み $x$ で、過去の重みが $x/2$ 以下の組を個数上界から除く。それらの登録素数は $Lx$ 以下で、次の候補区間と交わらない。小さい $x$ での実際の個数と残りの重み和を接続できるかを試す。
- **低**　材料の小さい有限検査で見えた $D=2$ が全有限集合で働くかを調べる。本証明の別ラベル用の素数割当てには大きな余裕があり、そのままではこの値に届かない。

## 付録　補題 1 の Lean 検査

各区間に素数を一つまで持つ整数を、区間番号から素数への部分写像として表した。次の `deletion_code` は、有限族の共通部分禁止条件から復元規則を構成し、同じ消去位置・同じ接頭部の個数・比較可能な消去結果が元の一致を強制することを証明する。`prefixCount` は第 $k$ 区間より前を数えるので本文の $j-1$ に当たる。最小元の別扱いと数論的な費用評価は本文の証明による。

既設の Lean 4.36.0 で付録を再検査するコマンド。

```sh
awk '/^```lean$/ {code=1; next} code && /^```$/ {exit} code' RESULT.md | lean -j1 --stdin
```

<details>
<summary>Lean 4.36.0、標準ライブラリだけで検査したコード</summary>

```lean
import Std

namespace E892

-- A word has at most one prime (letter) in each interval (coordinate).
abbrev Word := Nat → Option Nat

def ExtendsTo (a b : Word) : Prop :=
  ∀ i p, a i = some p → b i = some p

def PrefixExtends (a b : Word) (k : Nat) : Prop :=
  ∀ i, i < k → ∀ p, a i = some p → b i = some p

def erase (b : Word) (k : Nat) : Word :=
  fun i => if i = k then none else b i

def used : Option Nat → Nat
  | none => 0
  | some _ => 1

def prefixCount (b : Word) : Nat → Nat
  | 0 => 0
  | k + 1 => prefixCount b k + used (b k)

theorem used_le {a b : Option Nat} (h : ∀ p, a = some p → b = some p) :
    used a ≤ used b := by
  cases a with
  | none => simp [used]
  | some p => simp [h p rfl]

theorem slot_eq {a b : Option Nat} (h : ∀ p, a = some p → b = some p)
    (hc : used a = used b) : a = b := by
  cases a with
  | none => cases b <;> simp_all [used]
  | some p => exact (h p rfl).symm

theorem prefix_count_le (a b : Word) (k : Nat) (h : PrefixExtends a b k) :
    prefixCount a k ≤ prefixCount b k := by
  induction k with
  | zero => exact Nat.le_refl _
  | succ k ih =>
    have h₀ : PrefixExtends a b k := fun i hi => h i (by omega)
    have h₁ := ih h₀
    have h₂ := used_le (h k (by omega))
    simp only [prefixCount]
    omega

theorem prefix_equal (a b : Word) (k : Nat) (h : PrefixExtends a b k)
    (hc : prefixCount a k = prefixCount b k) :
    ∀ i, i < k → a i = b i := by
  induction k with
  | zero => intro i hi; omega
  | succ k ih =>
    have h₀ : PrefixExtends a b k := fun i hi => h i (by omega)
    have h₁ := prefix_count_le a b k h₀
    have h₂ := used_le (h k (by omega))
    simp only [prefixCount] at hc
    intro i hi
    by_cases hik : i = k
    · subst i
      apply slot_eq (h k (by omega))
      omega
    · exact ih h₀ (by omega) i (by omega)

def Matches (palette b : Word) (i : Nat) : Prop :=
  ∃ p, palette i = some p ∧ b i = some p

-- The maximum of the first matching coordinates gives these two witnesses:
-- its own anchor first matches at k, and every lower word matches by k.
structure Certificate (F : Word → Prop) (rule : Word → Word) (b : Word) (k : Nat) : Prop where
  member : F b
  occupied : ∃ p, b k = some p
  anchor : ∃ d, F d ∧ ExtendsTo d (erase b k) ∧ Matches (rule d) b k ∧
    ∀ i, i < k → ¬ Matches (rule d) b i
  detects : ∀ d, F d → ExtendsTo d b → d ≠ b →
    ∃ i, i ≤ k ∧ Matches (rule d) b i

-- Equal prefix counts and comparable erasures force equality of the inputs.
theorem decoding {F : Word → Prop} {rule : Word → Word} {b c : Word} {k : Nat}
    (disj : ∀ d, F d → ∀ i, ¬ Matches (rule d) d i)
    (hb : Certificate F rule b k) (hc : Certificate F rule c k)
    (hcount : prefixCount b k = prefixCount c k)
    (hres : ExtendsTo (erase b k) (erase c k)) : b = c := by
  have hpref : PrefixExtends b c k := by
    intro i hi p h
    have hn : i ≠ k := by omega
    have h' := hres i p (by simpa [erase, hn] using h)
    simpa [erase, hn] using h'
  have heq := prefix_equal b c k hpref hcount
  obtain ⟨d, hd, hdsub, hm, hfirst⟩ := hb.anchor
  have hdc : ExtendsTo d c := by
    intro i p h
    have h' := hres i p (hdsub i p h)
    by_cases hik : i = k
    · simp [erase, hik] at h'
    · simpa [erase, hik] using h'
  have hdne : d ≠ c := by
    intro hh
    obtain ⟨p, hp⟩ := hc.occupied
    have h' := hdsub k p (hh ▸ hp)
    simp [erase] at h'
  obtain ⟨i, hi, q, hrq, hcq⟩ := hc.detects d hd hdc hdne
  have hik : i = k := by
    apply Classical.byContradiction
    intro hn
    have hit : i < k := by omega
    exact hfirst i hit ⟨q, hrq, (heq i hit).trans hcq⟩
  subst i
  obtain ⟨p, hrp, hbp⟩ := hm
  have hqp : p = q := Option.some.inj (hrp.symm.trans hrq)
  subst q
  have hslot : b k = c k := hbp.trans hcq.symm
  have hbc : ExtendsTo b c := by
    intro t p h
    by_cases htk : t = k
    · subst t
      exact hslot.symm.trans h
    · have h' := hres t p (by simpa [erase, htk] using h)
      simpa [erase, htk] using h'
  apply Classical.byContradiction
  intro hne
  obtain ⟨t, ht, z, hrz, hcz⟩ := hc.detects b hb.member hbc hne
  have he : b t = c t := by
    by_cases htk : t = k
    · simpa [htk] using hslot
    · exact heq t (by omega)
  exact disj b hb.member t ⟨z, hrz, he.trans hcz⟩

def Proper (d b : Word) : Prop := ExtendsTo d b ∧ d ≠ b

def meet (e b : Word) : Word :=
  fun i => if e i = b i then e i else none

def difference (e d : Word) : Word :=
  fun i => if d i = none then e i else none

-- For normalized integers the coordinatewise meet represents the gcd.
def MeetFree (F : List Word) : Prop :=
  ∀ d ∈ F, ∀ e ∈ F, ∀ b ∈ F, Proper d e → Proper d b → meet e b ≠ d

theorem matching_of_meet_ne {d e b : Word} (hde : ExtendsTo d e)
    (hdb : ExtendsTo d b) (hne : meet e b ≠ d) :
    ∃ i, Matches (difference e d) b i := by
  apply Classical.byContradiction
  intro no
  apply hne
  funext i
  cases hd : d i with
  | some p => simp [meet, hde i p hd, hdb i p hd]
  | none =>
    by_cases same : e i = b i
    · rw [meet, ite_eq_left same]
      cases he : e i with
      | none => rfl
      | some p =>
        exact False.elim (no ⟨i, p, by simpa [difference, hd] using he, same.symm.trans he⟩)
    · simp [meet, same]

theorem rule_exists (F : List Word) (hG : MeetFree F) :
    ∃ rule : Word → Word,
      (∀ d, d ∈ F → ∀ i, ¬ Matches (rule d) d i) ∧
      (∀ d ∈ F, ∀ b ∈ F, Proper d b → ∃ i, Matches (rule d) b i) := by
  classical
  let above (d : Word) := ∃ e, e ∈ F ∧ Proper d e
  let pick (d : Word) : Word := if h : above d then Classical.choose h else d
  refine ⟨fun d => difference (pick d) d, ?_, ?_⟩
  · intro d _ i m
    obtain ⟨p, hr, hd⟩ := m
    simp [difference, hd] at hr
  · intro d hd b hb db
    have has : above d := ⟨b, hb, db⟩
    have spec : pick d ∈ F ∧ Proper d (pick d) := by
      simpa [pick, has] using Classical.choose_spec has
    exact matching_of_meet_ne spec.2.1 db.1 (hG d hd (pick d) spec.1 b hb spec.2 db)

theorem first_exists {P : Nat → Prop} (ex : ∃ i, P i) :
    ∃ i, P i ∧ ∀ t, t < i → ¬ P t := by
  obtain ⟨n, hn⟩ := ex
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ t, t < n ∧ P t
    · obtain ⟨t, ht, hP⟩ := h
      exact ih t ht hP
    · exact ⟨n, hn, fun t ht hP => h ⟨t, ht, hP⟩⟩

-- The family is finite, so a largest first match is attained.
theorem make_certificate (F : List Word) (rule : Word → Word)
    (disj : ∀ d, d ∈ F → ∀ i, ¬ Matches (rule d) d i)
    (hit : ∀ d ∈ F, ∀ b ∈ F, Proper d b → ∃ i, Matches (rule d) b i)
    (b : Word) (hb : b ∈ F) (has : ∃ d ∈ F, Proper d b) :
    ∃ k, Certificate (fun w => w ∈ F) rule b k := by
  classical
  let lower := F.filter (fun d => decide (Proper d b))
  have in_lower (d : Word) : d ∈ lower ↔ d ∈ F ∧ Proper d b := by simp [lower]
  let first (d : Word) : Nat :=
    if h : ∃ i, Matches (rule d) b i then Classical.choose (first_exists h) else 0
  have spec (d : Word) (hd : d ∈ lower) :
      Matches (rule d) b (first d) ∧
      ∀ t, t < first d → ¬ Matches (rule d) b t := by
    obtain ⟨mem, db⟩ := (in_lower d).mp hd
    have h := hit d mem b hb db
    simpa [first, h] using Classical.choose_spec (first_exists h)
  let keys := lower.map first
  obtain ⟨a, ha, ab⟩ := has
  have hkeys : first a ∈ keys := List.mem_map.mpr ⟨a, (in_lower a).mpr ⟨ha, ab⟩, rfl⟩
  have hn : keys ≠ [] := List.ne_nil_of_mem hkeys
  let k := keys.max hn
  have hk : k ∈ keys := List.max_mem hn
  obtain ⟨d, hd, hdk⟩ := List.mem_map.mp hk
  have info := spec d hd
  rw [hdk] at info
  obtain ⟨hmem, hproper⟩ := (in_lower d).mp hd
  obtain ⟨p, hrp, hbp⟩ := info.1
  have erased : ExtendsTo d (erase b k) := by
    intro t q hq
    have hbq := hproper.1 t q hq
    by_cases htk : t = k
    · subst t
      have hpq := Option.some.inj (hbp.symm.trans hbq)
      subst q
      exact False.elim (disj d hmem k ⟨p, hrp, hq⟩)
    · simpa [erase, htk] using hbq
  refine ⟨k, hb, ⟨p, hbp⟩, ⟨d, hmem, erased, info.1, info.2⟩, ?_⟩
  intro d' mem sub ne
  have hd' := (in_lower d').mpr ⟨mem, sub, ne⟩
  have hval : first d' ∈ keys := List.mem_map.mpr ⟨d', hd', rfl⟩
  exact ⟨first d', List.le_max_of_mem hval, (spec d' hd').1⟩

theorem deletion_code (F : List Word) (hG : MeetFree F) :
    ∃ rule : Word → Word,
      (∀ b ∈ F, (∃ d ∈ F, Proper d b) →
        ∃ k, Certificate (fun w => w ∈ F) rule b k) ∧
      (∀ b c k, Certificate (fun w => w ∈ F) rule b k →
        Certificate (fun w => w ∈ F) rule c k →
        prefixCount b k = prefixCount c k →
        ExtendsTo (erase b k) (erase c k) → b = c) := by
  obtain ⟨rule, disj, hit⟩ := rule_exists F hG
  exact ⟨rule, make_certificate F rule disj hit, fun _ _ _ => decoding disj⟩

end E892

#print axioms E892.deletion_code
```

</details>
