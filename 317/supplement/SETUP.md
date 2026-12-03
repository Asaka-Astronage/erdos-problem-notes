# Erdős #317　符号付き逆数和の最小非零値


## 二つの問い

$n$ は正の整数、$\Delta_n=\{-1,0,1\}^n$、$s_n(\delta)=\sum_{k=1}^n\delta_k/k$、$L_n=\mathrm{lcm}(1,\ldots,n)$ とする。

1. **上からの近似**　$\exists c\in\mathbb R_{>0}\ \forall n\ge1\ \exists\delta\in\Delta_n:\ 0<|s_n(\delta)|<c\,2^{-n}$ か。係数は $n$ ごとに選べる。定数は全 $n$ に共通で、和の非零性も条件に入る。
2. **下からの厳密不等式**　$\exists n_0\ge1\ \forall n\ge n_0\ \forall\delta\in\Delta_n:\ s_n(\delta)\ne0\ \Longrightarrow\ |s_n(\delta)|>1/L_n$ か。係数の一部を 0 にできる。

有限集合上で $m_n=\min_{\delta:\,s_n(\delta)\ne0}|s_n(\delta)|$、$F_n=L_nm_n$ と置く。分子 $L_ns_n(\delta)$ は整数で、正の値は実現できるので $F_n$ は正の整数である。第一問は $\sup_n 2^nm_n<\infty$ と同値（有界なら上限より大きい $c$ を取る）。第二問は $\{n:F_n=1\}$ の有限性と同値。$n=4$ では $1/2-1/3-1/4=-1/12$ が等号を与える。

## 既知の到達点

**第一問。** $Q_n=\{\sum_{k\in A}1/k:A\subseteq\{1,\ldots,n\}\}$、$h_n=\sum_{k\le n}1/k$ とする。二つの部分集合の指示関数の差は $\Delta_n$ に入り、逆に各 $\delta$ はその正・負の台の指示関数の差である。従って $m_n$ は $Q_n$ の相異なる二点の最小間隔。点を並べると隣接間隔の和は $h_n$ であり、

$$
m_n\le \frac{h_n}{|Q_n|-1}.
$$

右辺に入るのは相異なる**値**の個数である。例えば $1/2=1/3+1/6$ がある。

Bettin–Grenié–Molteni–Sanna の定理1の使用箇所は次である。$\log_j$ を自然対数の $j$ 回反復とすると、整数 $k\ge4,\ n\ge1$ で $\log_k n\ge3/2$ のとき

$$
\frac{\log|Q_n|}{\log 2}\ge
\left(2-\frac3{\log_k n}\right)\frac n{\log n}\prod_{j=3}^k\log_j n .
$$

従って上の間隔評価から、資料記載の $m_n\le 2^{-n(\log_3 n)^{1+o(1)}/\log n}$ 型の上界が出る。例えば $k=4$ を固定しても $\log_3 n\,\log_4 n=(\log_3 n)^{1+o(1)}$ で、前につく $h_n$ は指数のこの精度に影響しない。[BGMS 定理1](https://arxiv.org/html/2509.10030v1)

より正確には、整数 $n\to\infty$ で、反復対数が初めて 1 未満になる直前の添字を $\ell=\ell(n)$、$u=\log_\ell n\in[1,e)$、$\mathcal B(n)=(n/\log n)\prod_{j=3}^{\ell}\log_j n$ とする。Kominers–Neu の定理1.1は、ある正で連続な非定数関数 $\Phi:[1,e]\to(0,\infty)$ により

$$
\log|Q_n|=\mathcal B(n)\Phi(u)
\left(1+\frac{1}{\log_3 n}
+O\!\left(\frac{1}{\log_3 n\,\log_4 n}\right)\right)
$$

が $u$ について一様に成り立つとする。これを隣接間隔の式へ入れれば、計数による上界の指数まで明示できる。本試行の下界・例外数の証明はこの原稿から独立である。[著者原稿、定理1.1](https://www.scottkom.com/assets/articles/Kominers_Neu_Distinct_Reciprocal_Subset_Sums.pdf)

**第二問。** $n/2<p\le n$ を満たす素数 $p$ について、$L_n/k$ は $k=p$ のときだけ $p$ の倍数でない。このため分子の剰余は $0,\pm L_n/p\bmod p$ に限られる。分子 $+1$ が可能なら、すべてのそのような $p$ で $L_n/p\equiv\pm1\bmod p$ が必要である。負の候補は全体の符号を反転できる。この必要条件で $5\le n\le200000$ の全例を排除し、$1\le n\le4$ は等号とする計算報告がある。$F_{36}=4114$ の個別の証明も公開されている。ここでは原報告を読んで適用範囲を確認した。今回の独立な検証は [RESULT.md](RESULT.md) §4 にある。[有限範囲の検証報告](https://www.erdosproblemaday.com/report/317)・[$n=36$ の報告](https://botnet.com/posts/2151782d-5fd9-4eee-b54a-2c8e7eefea17)

## 情報理論との既存の接点

Pengcheng Chen の11月26日改訂稿は、独立な公平ビット $B_k$ に対する $Y_n=\sum B_k/k$ を直接扱っている。たとえば定理1.1の一色の場合、任意の固定した $0\le\alpha<\beta\le\infty$ に対し $H_\alpha(Y_n)-H_\beta(Y_n)\asymp_{\alpha,\beta}\mathcal B(n)$（自然対数）。ここで $\mathcal B(n)=(n/\log n)\prod_{j\ge3,\,\log_j n\ge1}\log_j n$ は反復対数が初めて 1 未満になる直前で積を止める。原稿の対象には完全衝突と素数を法とした衝突が含まれる。実数として $0<|Y_n-Y_n'|<c2^{-n}$ となる衝突をそこから得るには、値の位置情報が別途要る。下記の試行ではこの定理を証明の入力にはしない。[Chen, *Rényi Entropies of Reciprocal Subset Sums*, 定理1.1、1.3](https://hexagonmath.org/pdf/2611.01227v1)

先行の #317 報告は固定した $n$ の大素数すべてを合わせた中国剰余定理（CRT）の条件も記している。許された剰余類の数が法よりはるかに少ないことだけでは、指定した剰余 $1$ の排除はできない。区間内の複数の $n$ を共通の法で同時に見る余地がある。[先行報告の CRT の節](https://www.erdosproblemaday.com/report/317)

検索で見つかった HGDD の公開原稿は §9.2 で貪欲法により $O(L_n^{-1})$ の残差を取れるとしているが、その非零残差を与える証明がない。全 $n$ で成立すれば $F_n=O(1)$ となり、今回の例外数評価とも矛盾する。§9.3 で示した下界は非厳密な $\ge1/L_n$ である。[公開原稿、§§9.2–9.3](https://www.researchgate.net/publication/408932357)

検索は開始後の最初の9分以内で終了した。検索語は「signed harmonic sums」「reciprocal subset sums」「entropy」「strict inequality」「exceptional set」「density」「CRT code」の組合せ。van Doorn の掲示板原投稿は未照合。上の隣接間隔の導出は本文で完結している。
