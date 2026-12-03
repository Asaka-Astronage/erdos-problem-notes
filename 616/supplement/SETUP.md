# Erdős #616 の設定と出発点


## 量化子

各整数 $r\ge3$ ごとに、次を満たす最小の整数 $t=t(r)$ を求める。すべての $n\ge0$ とすべての $G\subseteq\binom{[n]}r$ に対して、

$$
\left[\ \forall W\subseteq[n],\ |W|\le 3r-3
  \Longrightarrow \exists T_W\subseteq W,\ |T_W|\le1\ \land
  \forall E\in G\ (E\subseteq W\Rightarrow E\cap T_W\ne\varnothing)\ \right]
\Longrightarrow
\left[\ \exists T\subseteq[n],\ |T|\le t\ \land
  \forall E\in G\ (E\cap T\ne\varnothing)\ \right].
$$

$G$ が空なら $\tau(G)=0$。非空の部分辺族 $\mathcal A$ の頂点和をその台と呼ぶ。局所仮定は次と同値である。

$$
(L)\qquad \forall\varnothing\ne\mathcal A\subseteq G,\quad
\bigcap\mathcal A=\varnothing\quad\Longrightarrow\quad
\left|\bigcup\mathcal A\right|\ge3r-2 .
$$

一方向は $W=\bigcup\mathcal A$ とすればよい。逆に、$W$ に丸ごと入る全辺を $\mathcal A$ に取る。非空なら共通点を選び、空なら $T_W=\varnothing$ とする。窓ごとに共通点を選べてよい。頂点で辺を切り詰める操作は含まない。Lean の定義も有限な $[n]$ 上で、この条件から従う大域界の下限を $\mathbb N\cup\{\infty\}$ で取る。[問題ファイル](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/616.lean)・[定義](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjecturesForMathlib/Combinatorics/Hypergraph/Extremal.lean)

自然言語の問題で無限の頂点集合まで許しても、固定した有限値 $t$ の判定は同じになる。$t$ 点で横断できない族から、根 $S=\varnothing$ に始め、各 $|S|\le t$ で $S$ を避ける辺 $E_S$ を一つ選び、$v\in E_S$ ごとに $S\cup\{v\}$ へ分岐する。深さ $t$ までに記録する辺は有限個。それらを高々 $t$ 点の $T$ で横断できたとすると、各段で $T\cap E_S$ の点を一つ選んで下降し、$T$ から $t+1$ 個の相異なる点を取れてしまう。従って有限な反例が残り、(L) も部分族に引き継がれる。

## 先行の到達点

指定の `pool.json`（$n=616$）、`CANDIDATES.md` の両該当行、`priorb0.md` の表と #616 節を照合した。`priorb1.md` と `priorb2.md` は別の問題を扱い、616 の記載はない。

- Erdős–Hajnal–Tuza (1991) の一般界は $\lfloor 3r/16+7/8\rfloor\le t(r)\le\lceil r/5\rceil$。両端が同じ階数は $3\le r\le70$ に38個ある。小さい階数では、下の構成を正確に数えると $3\le r\le20$ のすべてで上端と一致する。原著の書誌・要旨は照合、定理掲載頁の本文は未照合。次節ではこの試行に必要な上下界を直接導く。[EHT の出版社記録](https://doi.org/10.1016/0097-3165(91)90074-Q)・[構成の既報の精算](https://api.scinet.pub/f/e18b081e-6e0d-4664-a08e-3f2013f0897a)
- Yong (2026) は、有限な21一様族が (L) を満たせば $\tau\le4$、かつ等号例があることを計算機支援で示した。著者の原稿、最終 Lean 定理と、SAT 証明書の一部の検査に `native_decide` を使う旨を確認した。今回は証明書を再実行していない。[原稿](https://github.com/jerryj6/erdos-616-t21/blob/main/paper/erdos616-t21.tex)・[最終定理](https://github.com/jerryj6/erdos-616-t21/blob/main/lean/Erdos616/Final.lean)・[検証範囲](https://github.com/jerryj6/erdos-616-t21#status-and-caveats)

## 比較基準を与える二つの計算

**上界。** (L) のもとで任意の二辺は交わる（$2r\le3r-3$）。三辺の共通点がなければ各二辺の共通部分は非空で互いに素なので、包除によりその台は高々 $3r-3$。従って三辺にも共通点があり、任意の二辺の共通部分が横断集合になる。

$s=\lceil r/5\rceil$ として $\tau>s$ と仮定する。辺は二本以上ある。交わりが最小の異なる二辺 $E_1,E_2$ を取り、$M=E_1\cap E_2$、$a=|M|\ge s+1$ とする。$M$ を $k=\lceil a/s\rceil$ 個の $s$ 点集合 $S_j\subset M$ で覆う。各 $S_j$ を避ける辺 $F_j$ があり、$|F_j\cap(E_1\cup E_2)|\ge2a-(a-s)=a+s$。よって $a\le r-s\le4s$。これら全辺の交わりは空で、台は高々 $2r-a+k(r-a-s)$。この値から $3r-3$ を引き、$r\le5s$ と $a\ge(k-1)s+1$ を代入すると、$k=2,3,4$ に応じてそれぞれ高々 $0,-s-1,-4s-2$。いずれも (L) と矛盾する。これは既知上界の確認である。

**下界。** $s\ge1$、$n=3s+1$、$q=2s+1$、$h=\lfloor(s-1)/3\rfloor$ とし、$n$ 点の核 $K$ を取る。$K$ の全 $s$ 点集合 $B$ につき一辺を置き、$K\setminus B$ にその辺だけの $r-q$ 点を足す。横断数は $s+1$。核内の任意の $s$ 点をちょうど避ける辺があり、私有点を選んだ横断集合では、その点を所属辺の核内の任意の点に置換できる。一方、核内の任意の $s+1$ 点はすべての辺と交わる。

$r_0(s)=5s+1+h$ とする。$r\ge r_0(s)$ で (L) が成立する。実際、空交差には $B$ が $K$ を覆う必要があり、三辺以下では不可能。四辺なら $c=|\bigcap_{i=1}^4 B_i|$ として $4s\ge n+3c$ より $c\le h$。台は $n-c+4(r-q)\ge3r-2$。五辺以上なら台は $q+5(r-q)\ge3r-2$。逆に $q\le r<r_0(s)$ なら、$h$ 点を共通に残し、他の $n-h$ 点を四分して各組を $s-h$ 点以下にできる。それぞれを共通の $h$ 点と合わせて $s$ 点まで補えば、四つの $B_i$ は核を覆う。三つでは覆えないので相異なる。その四辺の台は高々 $n-h+4(r-q)\le3r-3$。この構成の正確な閾値は既報である。特に $s=\lfloor(3r-2)/16\rfloor\ge1$ なら $r\ge r_0(s)$（$r_0(s)\le(16s+2)/3$）。$s=0$ には単一辺を使えば、上記の一般下界も従う。

## 今回狙う障害

指定調査の範囲で、次に上下界が分かれる具体例は $5\le t(26)\le6$。$s=5$ では既知構成が必要とする階数は27であり、一つ足りない。漸近的には $3/16$ と $1/5$ の差が残る。下界構成を変えるには「任意の $s$ 点を避ける辺がある」と「すべての空交差部分族の台が十分大きい」を同時に維持する必要がある。情報理論を試す際には、この二つの全称条件を基準にする。
