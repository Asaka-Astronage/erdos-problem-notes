# #539 で何を情報として数えるか

$F\subset\mathbb Z^d$ は非空有限、$N=|F|$、$D(F)=(F-F)^+$、$q=|D(F)|$。対象は $\log q-\tfrac12\log N$ である。全座標を通じて同じ実際の二点 $A,X\in F$ を使い、$U=(X-A)^+$ を観測する。$H$ は自然対数による Shannon エントロピー、$\mathcal L$ は確率法則を表す。

| 道具 | この問題での変数・符号と、得たい不等式 |
|---|---|
| 1. 相互情報量と KL | $A,X$ を独立一様、$V=(A-X)^+,\ Z=X-A$ とする。$Z\leftrightarrow (U,V)$ は一対一、$U,V$ は同分布で $H(Z\mid A)=\log N$。従って $2\log q-\log N=2D_{\rm KL}(\mathcal L(U)\Vert{\rm Unif}(D(F)))+I(U;V)+I(Z;A)$。片側差の分布の偏り、正負の依存、平行移動の情報の三つに余剰を正確に分けられる。非負性だけではせいぜい平方根下界である。 |
| 2. 定常結合と条件つきエントロピー | 両端に同じ有限分布 $\mu$ を指定して $C(F,\mu)=\max H(U\mid A)$ をとる。最大はすべての結合にわたり、独立性も交換可能性も課さない。基点一つから出る片側差の最大種類数を $M(F)$ とすると $\log q\ge\log M(F)\ge C(F,\mu)$。一次元では各基点でそれより上の行き先を全部区別できる。この順序から $H(\mu)-C(F,\mu)$ の最良の対数損失を求める。 |
| 3. 最大エントロピーと符号長 | 正の重み $g(x)$ に対し、基点 $a$ の各出力の逆像から最大重みを一つずつ取り、総和を $W_a(g)$ とする。$\ell_a=\log(W_a(g)/g(a))$ は定常容量の双対変数から得る費用である。$\sum_a e^{-s\ell_a}$ を一様に抑えられれば、KL の非負性から $H(\mu)\le s\sum_a\mu(a)\ell_a+\log\sum_a e^{-s\ell_a}$。$g$ の下限を取って 2 に戻せる。 |
| 4. 座標の条件つきエントロピー | 一つの座標 $i$ だけを同じファイバー内で定常に動かし、これを各座標につき一度行う。始点を知る受信者には、途中で動いた各座標の片側差が終点の片側差のその成分として残る。各段階の一次元容量のファイバー平均を合計できる。任意の元の座標射影 $\pi_I F$ にも適用可能。相関があると $H(X_i\mid X_{I\setminus\{i\}})$ が小さくなる。 |
| 5. 誤りを許さない符号、受信側の補助情報 | 既知の層構成で基点 $A$ の層を受信側が知るとする。終点を別の層に送ると $(X-A)^+$ から移った層と片方のブロックの終点を正確に復号できる。この結合で一度に多座標を動かす利得を、4 が得られる最大の値と同じ集合・同じ分布で比べる。 |
| 6. 分数被覆版 Shearer | 座標集合 $I$ の重み $w_I\ge0$ が各座標を総重み 1 以上で覆えば $H(X)\le\sum_I w_I H(X_I)$。座標を順に展開すると、各射影の条件つきエントロピーは全先行座標で条件づけた値以上なので従う。比較対象は $H(X_I)$ を $\log q$ から割り引いて評価できる射影。Sarfraz–Ahmed の既存の被覆条件ではこの割引を実現する幾何学的な入れ替えが必要である。 |
| 7. 型の方法 | $F$ 上の有理分布 $\mu$ に対し $F^t$ 内で各記号の出現回数を $t\mu(x)$ に固定する。二語の結合型 $\gamma$ の両周辺は $\mu$。対の経験分布に片側差を作用させた $U_\ast\gamma$ が出力型である。基点の語を固定して数えれば対応する量は $H_\gamma(U\mid A)$、全基点の和集合なら $H_\gamma(U)$。独立結合は可能な型の一つにすぎず、全出力の上界には足りない。 |
| 8. 加法的なエントロピー、Gilmer 型増加 | 加法群上の差は $Z=X-A$ であり、正負の二出力の組まで保持すれば通常の差集合に戻る。単独の片側差へ和・差の定理を運ぶ群準同型は作れない。例えば $1+(-1)=0$ だが $1^++(-1)^+=1$。平方自由のとき $U$ の台は $\operatorname{supp}X\setminus\operatorname{supp}A$。Gilmer の独立な二集合の和集合に関する増加を、この差集合または一般の整数指数に移す対応は得られなかった。 |

## 実際に検証する二つの対応

**一つ目は定常結合の双対（2、3）。** 一般の有限全順序上で、出力が基点以上の行き先を識別するという仮定だけを使う。先行の下界 $C\ge H-2\log(H+2)-3$ から、対数損失を一つ節約できるかを問う。上から抑える例も必要である。[Sarfraz–Ahmed、既知のスカラー評価](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/Erdos539/ScalarStationaryBounds.lean)・[重みによる双対](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/Erdos539/ChannelMaxWeights.lean)

**二つ目は片側差から層を復号する結合（4、5）。** 上界を与える平衡二分木の整数点集合で、全端点を一様にしたまま層を変える。任意の座標射影を選んでから各ファイバーの最適容量を加算する方法と比較する。評価が分かれれば、実例のどの情報が一座標ずつの議論から落ちたかを特定できる。[Sarfraz–Ahmed、既知の座標ごとの容量の加算](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/Erdos539/StationaryCoordinateSweep.lean)・[層構成と点数公式](https://github.com/sarimsarfraz/erdos539-results/blob/782930f5f0025558a2e6a6ecb1e5555d3337ed2f/paper/main.tex#L199-L218)

検証中に 5 を重なった層へ拡張した。層番号を一意に復号できないときは、1 の二つの出力 $U,V$ からそれぞれ重みつき和の区間を読み、区間番号が高々 1 しか違わないことを相互情報量に変える。4 で使う参照分布は全点集合上一様、間引き後も点上一様で、二者の KL は対数密度損失 $\log(N/n)$ に等しい。この組合せが [RESULT.md の定理 3](RESULT.md) を与えた。

## 道具の照合

有限分布の恒等式 $H(X,Y)=H(X)+H(Y\mid X)$ と $H(Y\mid X)\le H(Y)$ は Shannon の原文 §6。有限確率分布 $p,r$ で $r>0$ が $p$ の台を覆うとき $D_{\rm KL}(p\Vert r)=\sum_{p_i>0}p_i\log(p_i/r_i)\ge0$ は $\log u\le u-1$ を $u=r_i/p_i$ に適用しても従う。[Shannon (1948)](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)

6 の分数被覆は有限離散変数に対するもの。7 で背景となる型の計数は、有限アルファベットの長さ $t$ の任意の型 $P$ に対し $e^{tH(P)}/|\mathcal P_t|\le |T_P|\le e^{tH(P)}$（$\mathcal P_t$ は全型）である。8 で比較した Gilmer の定理は、有限台集合上の部分集合 $A,B$ が独立同分布で、すべての $i$ で $\Pr(i\in A)<0.01$、かつ $H(A)>0$ なら $H(A\cup B)>H(A)$ というもの。いずれも成果の証明に仮説としては要らない。[Madiman–Tetali](https://arxiv.org/pdf/0901.0044)・[Csiszár、補題 II.2](https://iest2.ie.cuhk.edu.hk/~whyeung/post/manuscript/06_SAEP/method%20of%20types.pdf)・[Gilmer](https://arxiv.org/pdf/2211.09055)
