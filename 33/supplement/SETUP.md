# Erdős #33 と平方数の加法的補集合


## 求める定数

$\mathbb N_0=\{0,1,2,\ldots\}$、$S=\{s^2:s\in\mathbb N_0\}$ とする。許容される集合は

$$
\mathcal C=\{A\subseteq\mathbb N_0:\quad
  \forall k\in\mathbb N_0\ \exists s\in\mathbb N_0\ \exists a\in A,\ k=a+s^2\}.
$$

$A(N)=|A\cap\{1,\ldots,N\}|$ として、問題は

$$
L=\inf_{A\in\mathcal C}\left(\limsup_{N\to\infty}\frac{A(N)}{\sqrt N}\right)
$$

の値を決めること。$k=0$ のため $0\in A$ が必要で、分子では $0$ を数えない。$N$ ごとに最適な有限集合を選び直すことはできない。下限の達成は形式化の仮定に入っていない。十分大きい全整数を被覆する一つの集合があれば、有限個の未被覆点をそのまま集合に加え、$s=0$ を使える。これで分子は $O(1)$ しか変わらない。指定の pool.json の文面と Lean の下限・limsup の順序を照合した。[正式な定義と主命題](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/33.lean)

## 到達点と障害

- Cilleruelo (1993) の定理 1 は、固定した整数 $d\ge2$ について、$1,\ldots,N$ を $a+b^d$（$a\in A_N\subseteq\mathbb N_0,\ b\ge1$）で被覆する任意の集合に $|A_N|\ge N^{1-1/d}((\Gamma(2-1/d)\Gamma(1+1/d))^{-1}+o(1))$ を与える。$d=2$ の係数は $4/\pi$。原文は正の平方を使う。今回の $s=0$ を含む規約でも任意の一つの補集合について $\liminf A(N)/\sqrt N\ge4/\pi$ となることは、下記の重み付き計数で直接検証する。[著者の原稿、定理 1](https://matematicas.uam.es/~franciscojavier.cilleruelo/Papers/cuad.pdf)
- van Doorn の上界は $2\varphi^{5/2}$、$\varphi=(1+\sqrt5)/2$。指定資料にある中間の上界 $13\sqrt2/4$ は LeanMeanBean の原稿に帰されている（当該 PDF 本文は未照合）。Plasma AI の L3 は特定の一つの集合で全正整数を被覆し、$\liminf=3\sqrt2,\ \limsup=9/2$ とする。$q=3^j$ ごとに半径の違う二区間で法 $2q$ または $q$ の $0,1,2$ の剰余類を採用する。著者の証明本文と独立審査前との表示を確認した。$0$ を加えれば今回の規約になる。この構成を採用した比較範囲は $4/\pi\le L\le9/2$。[van Doorn 上界の Lean ソース](https://raw.githubusercontent.com/linrock/math-proofs/8c9a8ab727c1f06935b48a5ab4db145572cab9e9/erdos-33/Solution.lean)・[中間上界の原稿の所在](https://github.com/LeanMeanBean/erdos-33/blob/132f71eeb57427f18b8050e780ed49bcf5d68917/erdos33_limsup_4_596.pdf)・[L3 の命題と審査状況](https://erdosproblems.ai/wiki/theory/additive_bases/L3_square_complement_nine_halves)・[L3 の証明](https://erdosproblems.ai/wiki/theory/additive_bases/L3_square_complement_nine_halves/_proof)
- 表現数 $r_A(k)=\sum_{s^2\le k}1_A(k-s^2)$ は各点で $1$ 以上を要する。平均が $1$ でも $0$ 回の点と複数回の点が相殺し得る。Ding–Krause–Sándor–Sun–Zhang の v6、定理 2 は、**正の平方**の漸近的補集合 $W$ とその表現数 $f$ について、十分大きい $N$ で $\sum_{n=1}^N f(n)-N\gg_W N^{3/4}/\sqrt{\max_{h\le N}\tau(h)}$ とする。$\tau$ は約数個数。これを $N$ で割った下界は正の定数に届かない。旧版の線形超過の検索要約は使わない。[v6 の定理 2 と系 2](https://arxiv.org/html/2512.15407v6)
- 初回採点の「上界に余地」と先行調査を合わせると、意味のある数値改善は全 $A$ に一様な $4/\pi+\varepsilon$ の下界、または単一の $A$ での $9/2$ 未満の構成である。特定の $A$ ごとの正の改善量だけでは下限の改善にならない。指定された priorb0・priorb1 に #33 の独立した節はなく、priorb2 の該当節と CANDIDATES の両方の #33 行を読んだ。

## 今回追う問い

有限窓で $F_n=\{n-s^2:0\le s^2\le n,\ s\in\mathbb N_0\}$ と置く。どの $F_n$ にも少なくとも一つ $A$ の要素が要る。各 $a$ の採用確率だけでこの条件を表したときに失うものは何か。さらに、独立に選んだ候補の穴をすべて観察してから追加点を選ぶと、当初の候補は必要な追加点数をどこまで節約できるか。後者では追加点が穴の位置に依存するので、固定した追加点の平均効果だけでは判断できない。
