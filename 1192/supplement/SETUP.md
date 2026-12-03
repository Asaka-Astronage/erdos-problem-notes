# Erdős #1192 の出発点


## 問題の量化

$\mathbb N=\{0,1,2,\ldots\}$ とする。$f_{r,A}(n)=\#\{(a_1,\ldots,a_r)\in A^r:\sum_i a_i=n\}$。順序を区別し、同じ元を何度でも使い、項数はちょうど $r$ とする。問われているのは次の主張の真偽である。

$$
\forall r\in\mathbb N,\ r\ge2\quad \Longrightarrow\quad
\exists A\subseteq\mathbb N,\ \exists N_0,X_0\in\mathbb N,\ \exists C\in\mathbb R_{>0}:
\quad
\begin{cases}
\forall n\ge N_0,&f_{r,A}(n)>0,\\
\forall x\in\mathbb N,\ x\ge X_0,&\displaystyle\sum_{n=0}^{x}f_{r,A}(n)^2\le Cx .
\end{cases}
$$

$A,N_0,X_0,C$ は $r$ の選択後に決める。一つの $A$ で両条件を同時に満たす。Lean は `=O[atTop]`。問題文の “for all $x$” は正整数 $x$ なら有限個の例外を定数に吸収できる。$x=0$ の等式を別に要求してはいない。ローカルの `pool.json` の `n=1192` と上流の定義・定理宣言を照合した。[上流の 1192.lean](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1192.lean)

## 到達点

- Ruzsa は $r=2$ で非負整数の基底を構成し、順序つき表現数の二乗和を $O(x)$ に抑えた。出版社にある著者要旨の主張を確認した。Cannold の位数 2 の別証明では、各素数 $p\ge5$ に対し $\mathbf F_p^2$ の三本の放物線の和集合が全点を二項和で覆い、二重エネルギーが $333p^2$ 以下となる。[Ruzsa, *A just basis*](https://link.springer.com/article/10.1007/BF01302934)・[Cannold の証明と構成の説明](https://github.com/charliehcannold-ui/ruzsa-just-basis-lean)
- 上流が Erdős–Rényi に帰している命題は、各 $r\ge2$ で二乗和 $O(x)$ と $|A\cap[1,x]|\gg x^{1/r}$ を両立する、というもの。後者から全十分大数の被覆は出ない。原論文は未照合で、この結果は以下の証明に使わない。[上流の variants.renyi](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1192.lean)
- $G_m=\mathbb Z/m\mathbb Z$、$R_{r,B}(s)=\#\{\mathbf b\in B^r:\sum b_i=s\text{ in }G_m\}$、$E_r(B)=\sum_s R_{r,B}(s)^2$ とおく。Cannold の `erdos_at_iff_zmod` は、固定した整数 $r\ge1$ について、自然数上の二条件と **$\exists C_r\in\mathbb N\ \forall m\ge1\ \exists B_m\subseteq G_m:\ rB_m=G_m,\ E_r(B_m)\le C_r m$** の同値である。定理宣言と両向きに呼んでいる補題を原文で確認した。[Descent.lean](https://github.com/charliehcannold-ui/ruzsa-just-basis-lean/blob/main/Erdos1192/Descent.lean)
- 7 月の Day 報告は $2\le m\le41$ の三基底の最小エネルギーを全探索し、整数のブロックを貼る展開で、平行移動しても変わらない二つの混合相関を指摘した。11 月の形式化は $E_r(S\cup T)^{1/(2r)}\le E_r(S)^{1/(2r)}+E_r(T)^{1/(2r)}$ を任意の有限な非負整数集合と $r\ge1$ に対して証明している。既に純粋エネルギーの制御から混合項ごとの評価を回避できる。有限ブロック自身での被覆とエネルギーの両立が残る。[Day 報告 §§3–4](https://www.erdosproblemaday.com/report/1192)・[Minkowski.lean](https://github.com/charliehcannold-ui/ruzsa-just-basis-lean/blob/main/Erdos1192/Minkowski.lean)

指定の `CANDIDATES.md` の二つの #1192 行と `priorb0.md` の該当節を確認した。 `priorb1.md`、`priorb2.md` は別問題を担当し、#1192 の記載はない。11 月 28 日の PR を直接読むと、二仮定は位数 2 と全位数 $r\ge3$ に分けたものだった。[当該 PR の差分](https://github.com/lefttosolve2/open-math-agents/pull/17520/files)

## 情報理論で調べる障害

有限群で $k=|B|$ とすると、被覆には $m\le\binom{k+r-1}{r}\le k^r$、エネルギーには $k^{2r}=(\sum_sR_{r,B}(s))^2\le mE_r(B)$ が必要になる。従って欲しい $k$ は $\Theta_r(m^{1/r})$。一様に独立な $r$ 個の元の和の衝突確率は $E_r(B)/k^{2r}$ である。全点に少なくとも一つの表現を割り当てる符号を先に作り、その符号が用いた元から許される **全ての順序つき組** の衝突がどれだけ増えるかを調べる。
