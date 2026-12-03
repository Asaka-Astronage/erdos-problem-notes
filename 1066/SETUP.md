# Erdős #1066 の平面版

2026年11月29日 12:11:48 JST に `date` で開始を確認した。

## 量化子と極限

$d,n\in\mathbb N$ とする。$\mathcal X_d(n)$ を、要素数がちょうど $n$ で、異なる二点間のユークリッド距離がすべて $1$ 以上の $\mathbb R^d$ の有限部分集合全体とする。$d\ge1$ に対して

$$
g_d(n)=\max\bigl\{m\in\mathbb N:
  \forall X\in\mathcal X_d(n)\ \exists Y\subseteq X,\quad
  |Y|\ge m\ \land
  \bigl(\forall x,y\in Y,\ x\ne y\Rightarrow \|x-y\|>1\bigr)
\bigr\}.
$$

平面で $G_X$ を、頂点が $X$、辺が距離ちょうど $1$ の対であるグラフとし、$\alpha(G_X)$ を最大独立集合の大きさとする。中心を $X$、半径を $1/2$ とする閉円板は内部が互いに交わらず、接する対が辺になる。すると

$$
g(n)=g_2(n)=\min_{X\in\mathcal X_2(n)}\alpha(G_X).
$$

最小値は取れる。許容配置は存在し、独立数の候補は $0,\ldots,n$ の有限個である。平面の主問は実数 $L$ を特定して、任意の $\varepsilon>0$ に対し、ある $N$ 以降のすべての $n$ で $|g(n)/n-L|<\varepsilon$ を示すこと。[formal-conjectures の定義と主定理（39–77行）](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1066.lean#L39)

極限の存在は次で足りる。最小値を達成する二配置を互いの距離がすべて $1$ より大きくなるよう平行移動すると、独立数は加算され、$g(a+b)\le g(a)+g(b)$。固定した $k\ge1$ について $n=qk+r,\ 0\le r<k$ と書けば $g(n)\le qg(k)+r$。したがって $\limsup g(n)/n\le g(k)/k$ であり、下極限は $\inf_{k\ge1}g(k)/k$ 以上である。ゆえに

$$
L=\inf_{n\ge1}\inf_{X\in\mathcal X_2(n)}\frac{\alpha(G_X)}n .
$$

## 既知の両端と今回の標的

- **下端**　Swanepoel の円板の場合の主張は、任意の平面上の合同円板 $n$ 個の充填について接触グラフの独立数が $8n/31$ 以上。原著の出版社要旨で定数と仮定を照合した。半径は拡大縮小で上の定義に合う。一様改善には、ある $\delta>0$ が存在し、すべての非空許容配置で独立数が $(8/31+\delta)|X|$ 以上になることが必要である。[Swanepoel, *Independence Numbers of Planar Contact Graphs* (2002)](https://link.springer.com/article/10.1007/s00454-002-2897-y)
- **上端**　Pach–Tóth の主定理は、十分大きいすべての $n$ で $g(n)\le\lceil5n/16\rceil$。原論文で確認した。16頂点のブロックを閉じた鎖に並べ、独立集合があるブロックから6頂点を取ると、次は高々4頂点に落ちる。全ブロックの平均は高々5頂点になる。上端を改善するには、上の下限表示により、独立比が厳密に $5/16$ を下回る有限の許容配置が一つあればよい。[Pach–Tóth, *On the independence number of coin graphs* (1996), 定理・図2](https://cims.nyu.edu/~pach/publications/coincikk.pdf)
- **別の量化**　高次元の併記問題は $\exists c>0\ \forall d\ge1\ \forall n\in\mathbb N,\ g_d(n)\ge cn/d$。公開された Lean ファイルの `gDim_upper` と末尾の否定命題を照合した。$A=2^m$ に対し $g_{6A^2}(4A^4)\le2A+2$ で、右辺を $n/d=(2/3)A^2$ で割った比は0に収束する。次元も変化する。今回の標的は固定した $d=2$ の区間 $[8/31,5/16]$ である。[Cameron-Lyons の最終ソース](https://github.com/Cameron-Lyons/formal-math-lab/blob/main/erdos/1066-higher-dimensions/Erdos1066.lean)

硬核模型を使う下端側では、外部の占有で近傍のうちどこが空くかが問題になる。上端側では、ブロック内の選択肢が少ないという個数の情報から、鎖全体で取れる頂点数の最大値を厳密に下げられるかを調べる。

Lean の既知上界の文は $\forall\varepsilon>0\ \forall N\in\mathbb N\ \exists n\ge N,\ g(n)\le(5/16+\varepsilon)n$ である。原論文の十分大きい $n$ に対する天井付き評価からこの量化が従う。例えば $g(1)=1$ なので、すべての $n\ge1$ で $g(n)/n\le5/16$ とする読み方はできない。[formal-conjectures の上界（93–103行）](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1066.lean#L93)

## 読んだ資料

指定の `pool.json` の `n=1066`、`CANDIDATES.md` の採点行と調査行、`priorb0.md` の表と「#1066 接触グラフの独立数」を照合した。`priorb1.md` と `priorb2.md` も対象番号を検索したが、両ファイルには #1066 の節も言及もない。
