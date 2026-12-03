# Erdős #539 で残っている量


## 何を推定するか

非負整数の有限集合 $A$ に対し
$$
 Q(A)=\{a/\gcd(a,b):(a,b)\in A\times A\}.
$$
順序つき対で、同じ元を二度使ってよい。Lean の自然数除算では $0/0=0$。各 $n\in\mathbb N$ について
$$
 h(n)=\max\{m\in\mathbb N:\ \forall A\subseteq\mathbb N\text{ 有限},\
                       |A|=n\ \Longrightarrow\ |Q(A)|\ge m\}
     =\min_{|A|=n}|Q(A)|.
$$
右の候補集合は空でなく、各値は $0$ から $n^2$ の整数なので極値は達成される。主問は比較関数 $g(n)$ を具体化して $h(n)=\Theta(g(n))$ を得ること。漸近次数では絶対値を取るので、以下 $g$ は非負と書く。ある $c,C>0,n_0$ が存在し、すべての $n\ge n_0$ で、すべての $n$ 元集合が $|Q(A)|\ge c g(n)$ を満たし、かつ $|Q(A)|\le Cg(n)$ を満たす $n$ 元集合が少なくとも一つある、という量化である。素数の種類数や最大の元に一様な制限はない。入力は指定の `pool.json` の $n=539$ と照合した。[Formal Conjectures の定義と主問](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/539.lean#L43-L60)

**零の扱い。** 正整数に限った最小値を $h_+(n)$ と書く。$h(0)=0,\ h(1)=1$。$n\ge2$ では
$$
 h(n)=\min\{h_+(n),1+h_+(n-1)\}.
$$
実際、非空の正整数集合 $B$ に $0$ を加えると、第一成分が $0$ の対は $0$、第二成分だけが $0$ の対は $1$ を返す。$1\in Q(B)$ で $0\notin Q(B)$ だから新しい値はちょうど一個である。

**指数ベクトル。** 正整数集合 $B$ の素因数ごとの付値を並べた像を $F$ とする。$z^+$ は各座標で $\max(z_i,0)$ をとる操作とする。一意分解より $v(a/\gcd(a,b))=(v(a)-v(b))^+$。したがって $|Q(B)|=q(F)$ で、$D(F)=\{(x-y)^+:x,y\in F\},\ q(F)=|D(F)|$。逆に任意の有限な $F\subset\mathbb Z^d$ を平行移動して非負座標にし、異なる $d$ 個の素数の指数にすればよい。よって $h_+(n)$ は**すべての次元とすべての $n$ 点集合**でとる $q(F)$ の最小値である。[Schmitt ほか、付録 A.1.1](https://arxiv.org/html/2607.09474v1#A1.SS1.SSS1)

## 比較する既知結果

| 結果と仮定 | 原文を照合した箇所 |
|---|---|
| 正整数版で絶対定数 $C>0$ が存在し、すべての $n\ge2$ に対し $(1+\sqrt{8n-7})/2\le h_+(n)\le\sqrt n\exp(C\sqrt{\log n})$。上界は $h\le h_+$ で移る。| [Schmitt ほか、定理 A.1 と証明](https://arxiv.org/html/2607.09474v1#A1) |
| 非負整数版で $h(n)/\sqrt n\to\infty$。$\sqrt n$ に対する $O$ と $\Theta$ の両候補は棄却済み。| [Kitamura、証明プロジェクトの定理文](https://github.com/KitaKen1/erdos-539-sqrt-disproof/tree/f4b14f9ef32c111162d3fd587e1c65b27a1524d5) |
| 正整数版・非負整数版の双方で、十分大きい全 $n$ に対し $h_\bullet(n)\ge\sqrt n\exp\!\big(\frac1{16000}\sqrt{\log n/\log\log n}\big)$。| [Sarfraz–Ahmed 原稿、無制限定理](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/paper/main.tex#L89-L104)・[非負整数版の明示定数](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/Erdos539/SuperSqrt.lean) |
| 指定した $d\ge1$ 個の相異なる素数のみを許す正整数版では $h_d(n)=\Theta_d(n^{u_d})$。$u_1=1,\ u_d=\min_{p+s=d,\ p,s\ge1}(u_p+u_s)/(1+u_p+u_s)$。例えば $u_3=5/8,\ u_4=4/7$。| [Sarfraz–Ahmed、固定次元定理](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/paper/main.tex#L106-L133) |

試行の標的を $L(n)=\log(h(n)/\sqrt n)$ とすると、既知の範囲は
$$
 \frac1{16000}\sqrt{\frac{\log n}{\log\log n}}\ \le L(n)\le C\sqrt{\log n}.
$$
両側から $L(n)\asymp\sqrt{\log n}$ が言えたとしても、$h(n)$ 自体を定数倍まで決定する主問にはなお精度の差がある。

## なぜ下界で対数を失うか

$N=|F|,\ K=q(F)^2/N$ と置く。$(z^+,(-z)^+)$ が $z\in F-F$ を復号するため、$|F-F|\le KN$。Sarfraz–Ahmed は元の座標への射影を使い、$N/(1024K^{10})$ 点以上を、単射のまま $d\le\lceil\log_2(2K^2)\rceil$ 座標に残す。その像 $S$ で $P_I=|\pi_I S|$、$\Delta_I$ を最大の $I$-射影ファイバーの点数、$R=\max_I P_I\Delta_I/|S|$ とする。任意の非空有限 $S\subset\mathbb R^d$ で、ある一つの基点から出る片側差の最大種類数 $M(S)=\max_{a\in S}|\{(x-a)^+:x\in S\}|$ は
$$
 M(S)\ge 256^{-d} R^{-\alpha_d}|S|^{u_d},\quad
 \alpha_1=0,\quad\alpha_d=(1+\log_2 d)/2\ (d\ge2).
$$
最悪のファイバー不均一性を再帰的な座標分割で払う。$T=\log(2K)$ とすると $d=O(T)$、$\log R=O(T)$ で、最終式は $\log N=O(T^2(1+\log(T+1)))$。ここで最後の対数を節約できれば、上記の隔たりに届く。[原稿、ファイバー評価と抽出・最適化](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/paper/main.tex#L305-L417)

同著者はすでに最大エネルギーの分布、KL、分数被覆版 Shearer、定常結合による片側差のエントロピーも扱っている。単にそれらを導入することは今回の新規部分にならない。比較するのは、公開された個々の不等式と、それらが一般の集合に対して払う損失である。[原稿、エントロピーと被覆条件](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/paper/main.tex#L477-L616)・[定常片側差容量の定義](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/Erdos539/StationaryFanCapacity.lean)

指定の `CANDIDATES.md` の #539 行は歴史的な指数 $2/3$ を挙げる。`priorb0.md` から `priorb2.md` を確認し、#539 の行・節が実際にあるのは `priorb1.md`。上記はその先行調査を原文に戻って照合した値である。
