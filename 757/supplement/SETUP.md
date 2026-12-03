# Erdős #757 の対象と比較基準


## 求める定数

実数 $c$ を一つ固定する。次が成立するとき $c$ を admissible とする。

$$
\forall A\subseteq\mathbb R,\quad
A\text{ が有限}\ \Longrightarrow\
\left[
 \bigl(\forall B\subseteq A,\ |B|=4\ \Longrightarrow\ |B-B|\ge11\bigr)
 \ \Longrightarrow\
 \bigl(\exists S\subseteq A,\ S\text{ が Sidon},\ |S|\ge c|A|\bigr)
\right].
$$

Sidon は $x,y,u,v\in S,\ x\le y,\ u\le v,\ x+y=u+v$ なら $(x,y)=(u,v)$ を意味する。特に $x+x$ も比較に入る。四点集合では、正の距離の種類数を $d(B)$ とすると $|B-B|=1+2d(B)$ だから、仮定は六つの距離のうち少なくとも五つが異なること。この性質をもつ集合を $(4,5)$-集合と書く。4点未満では局所条件は空虚である。[Lean の定義と設問](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/757.lean)

設問は $c_*=\sup\{c\in\mathbb R:c\text{ は admissible}\}$ の値である。$h(A)=\max\{|S|:S\subseteq A,\ S\text{ は Sidon}\}$ とおくと、量化順序から $c_*=\inf_{A\ne\varnothing}h(A)/|A|$ となる。ここで下限は有限の $(4,5)$-集合を動かす。空集合はどの $c$ にも制約を課さない。この下限そのものも admissible である。

## 局所条件が与える構造

四つの相異なる点の和が衝突するなら、順に $a<b<c<d$ と書いて $a+d=b+c$。すると $b-a=d-c$ と $c-a=d-b$ の二組が同時に重複し、仮定に反する。従って異なる二点の和はすべて異なる。残る衝突は $a+c=2b$ の形だけである。そこで $A$ を頂点、非自明な三項等差数列（以下 AP）の三点を辺とする超グラフを $H_A$ とする。Sidon 部分集合はちょうど独立集合であり、全辺に触れるための最少削除点数を $\tau$ とすると $h(A)=|A|-\tau(H_A)$。各中点には高々一辺が対応する。最小・最大の点は中点になれないので、$n=|A|\ge2,\ m=|E(H_A)|$ に対して $m\le n-2$。また二辺が二頂点を共有することもない。[Ma–Tang, §2.1–2.2](https://arxiv.org/html/2602.23282v2#S2)

## どの障害を越えればよいか

- **下界**　Ma–Tang の定理1.5、1.6によれば、$f(n)$ を $n$ 点の $(4,5)$-集合にわたる $h(A)$ の最小値とすると $\lim f(n)/n=c_*$ かつ $9/17\le c_*\le4/7$。証明では、3一様・線形で指定の $F_7$ を部分超グラフにもたない有限超グラフに対する $17\tau\le5n+3m$ を使う。$F_7$ の五辺は $012,034,056,135,246$。したがって $n\ge2$ なら $h(A)\ge(12n-3m)/17\ge(9n+6)/17$。定数を上げるには、特に $m/n$ が1に近い領域で新しい情報がいる。[Ma–Tang, 定理1.5・1.6、§5.2](https://arxiv.org/html/2602.23282v2) ／ [Henning–Yeo の原著要旨](https://link.springer.com/article/10.1007/s00373-021-02285-x)
- **上界**　匿名読者の構成は、11点の整数集合 $O$ を縮小し、隣のコピーと二点を共有する鎖 $S_K$ を作る。各整数 $K\ge0$ で $|S_K|=11+9K,\ h(S_K)=7+5K$ との主張を原投稿と掲載サイトの検証文で確認した。ここから $c_*\le5/9$。サイトは計算を含む全深さの論証と、人間による査読を経ていないことを明示している。新しい一般上界には、実数上の $(4,5)$-集合の証拠と $5/9$ より小さい比が要る。[原投稿](https://www.erdosproblemaday.com/submission/7bkzb8) ／ [検証文](https://www.erdosproblemaday.com/day/757-reader-five-ninths-refereed)
- **実現可能性**　任意の線形3一様超グラフを数直線上の AP とみなすことはできない。中点を指定すると $2x_b=x_a+x_c$ が座標を拘束し、その線形関係から四点の和の衝突が強制されることがある。Salavatov は、指定しない AP や点の一致も含めて、禁止した線形形式が AP 方程式の行空間に入るかを検査している。これは先行する実現判定である。[Salavatov の原投稿](https://einsteinarena.com/problems/sidon-45-set/threads/282)

候補表の初期採点での比較先 $3/5$ は更新されている。また Ma–Tang の弱 Sidon 集合全般に対する $g(n)=\lceil(n+1)/2\rceil$ は、量化する集合族が異なる。比較に使う区間は $[9/17,5/9]$ である。

指定調査が報告する Gill の30点での厳密値17と直径の改善、Salavatov の「$4/7$ 未満には25点以上」、Dayan の $56/101$ の抽象例の実現不能性については、指定の原稿・検証記録を今回の閲覧経路で取得できず、**未照合**。これらは以下の推論の前提に使わない。[Gill](https://zenodo.org/records/24521014) ／ [Salavatov の Zenodo 記録](https://zenodo.org/records/23544792) ／ [Dayan の検証記録](https://github.com/elder-plinius/V3R1T4S/blob/0275a5cad67695986f880918b9dd80022d4402c2/known-knowns/erdos757-sidon-in-45-sets/2026-10-24-abshalom-dayan-6034e6cf/panel/gate.md)

文献閲覧は開始後8分以内に終了した。検索語は “(4,5)-sets”, “five distinct differences”, “Sidon subsets” と “entropy”, “conditional”, “gluing” の組合せ。今回開いた資料で確認できた直接の先行は、11点鎖の共有二点を使う四状態計算、および14点ブロックの端点一つを共有する場合の境界条件別計算である。検索範囲から情報理論による先行研究の不存在は結論できない。[11点鎖の検証文](https://www.erdosproblemaday.com/day/757-reader-five-ninths-refereed) ／ [14点の端点での接合に関する著者の記録](https://github.com/the-omega-institute/trureturing/issues/8450)
