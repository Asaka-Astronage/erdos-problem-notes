
# Erdős #377　定数で抑えるべき範囲を $p\le\log n$ まで縮める

$B_n=\binom{2n}{n}$、$G(n)=\{p\le n:p\text{ は素数},\ p\nmid B_n\}$、$f(n)=\sum_{p\in G(n)}1/p$ とする。今回得た点ごとの評価は

$$
\boxed{\quad \sum_{\substack{p\in G(n)\\p>\log n}}\frac1p=O(1),\qquad
 f(n)\le \log\log\log n+O(1).\quad} \tag{1}
$$

いずれも十分大きい**全ての**整数 $n$ に対し、定数は絶対的である。従って #377 は $p\le\log n$ の寄与の一様有界性と同値である。既存の初等的な還元が残す範囲は $p\le n^\alpha$ で、$0<\alpha<1$ は固定する。今回も $f(n)=O(1)$ と非有界列の存在のいずれが正しいかは残る。[既存の還元、§2.3](https://www.erdosproblemaday.com/report/377)

「当たり」とした根拠は、指定資料で最良とされた Mori v2 の著者要旨が掲げる $5\log\log\log n+O(1)$ に対し、同じ量、同じ量化子で係数 $1$ を導いたことにある。上界篩と van der Corput の指数和評価は Mori の要旨にも挙がる。本文は未照合であり、証明の重複範囲や文献上の優先権は確定していない。以下の証明は同稿の定理を使用しない。[Mori v2 の掲載要旨](https://aixiv.online/abs/2611.01536)・[Zenodo の原記録](https://zenodo.org/records/24242760)

## 最も効いた対応　許容桁が続くと増える尤度（辞書の試行 B）

$e(t)=\exp(2\pi i t)$、$\{t\}=t-\lfloor t\rfloor$、$\log_b x=\log x/\log b$ とする。底を書かない対数は自然対数である。階乗内の $p^j$ の倍数を数えると

$$
v_p\binom{2n}{n}=\sum_{j\ge1}\lfloor2\{n/p^j\}\rfloor .
$$

よって寄与する素数は全ての $j\ge1$ で $\{n/p^j\}<1/2$ を満たす。円周上の一様分布に対する確率密度を

$$
w(t)=1+\tfrac12\sin(2\pi t)+\tfrac14\cos(4\pi t)
$$

と置く。積分は $1$。$s=\sin(2\pi t)$ とすると $w=5/4+(s-s^2)/2$ だから、全域で $w\ge1/4$、許容側 $\{t\}\in[0,1/2]$ で $w\ge5/4$ となる。補助的な一様積分布に対し、$k$ 個の観測の尤度比を $W=\prod_{i=1}^k w(t_i)$ とする。寄与素数は検査した素数冪一つにつき少なくとも $\log(5/4)$ の対数尤度を得る。観測する $\{n/p^j\}$ は下位 $j$ 桁から決まる一つの実数である。

実際の素数で桁が独立だと置く必要はない。ある区間の素数に質量 $\tau(p)=W(p)/Z$、$Z=\sum_pW(p)$ を与え、寄与素数 $g$ 個の一様分布を $\nu$ とする。$g>0$ なら

$$
0\le D(\nu\Vert\tau)=\log(Z/g)-\mathbb E_\nu\log W
\quad\Longrightarrow\quad g\le(5/4)^{-k}Z. \tag{2}
$$

ここで有限分布の $D(u\Vert v)=\sum_{u_i>0}u_i\log(u_i/v_i)$（$u_i>0$ なら $v_i>0$）の非負性は $\log x\le x-1$ を $x=v_i/u_i$ に適用すれば従う。(2) の個数評価は $W(p)\ge(5/4)^k$ を寄与素数上で足しても得られ、$g=0$ を含む。情報理論が担うのは、桁ごとの対数尤度を足し、正規化に必要な一つの積の平均を切り出す部分である。算術的な仕事は、実際の $Z$ が大きくなりすぎないことを示す点にある。[有限分布の対数比の式、Rényi (1961), (4.4)](https://courses.grainger.illinois.edu/ece563/fa2025/HWs/Renyi-HW1-P1-IT2025.pdf)

**一桁の多項式には先行がある。** 指定資料で挙げられた 11 月 28 日の Lean の還元を開くと、単位桁に $T(t)=1-\cos(4\pi t)-2\sin(2\pi t)$ を使っており、今回の密度はちょうど $w=5/4-T/4$ である。この多項式自体は成果に数えない。同提出は単位桁の素数上の二つの Fourier モードに仮定を置く。以下では上位付近の複数の剰余に正の密度を掛け、桁数を区間ごとに選び、その積の平均を無条件に評価する。[先行の実装と仮定 H2](https://github.com/lefttosolve2/open-math-agents/pull/12622/files)

## 素数の一区間での主補題

$L=\log n$ とする。十分大きい $P\ge L^8$ で $R=L/\log P\ge64$ とし、

$$
B=P/R,\qquad
k=\min\left(\lfloor R/16\rfloor,\ \left\lceil16\log(2+\log\log P)\right\rceil\right).
$$

このとき

$$
\#\{p\in G(n):P\le p<2P\}
 \ll (5/4)^{-k}\frac{P}{\log P}, \tag{3}
$$

定数は $n,P,k$ に依存しない。$R$ は基数 $P$ での桁深さで、$n$ とともにいくらでも大きくなる。上位付近の素数冪を選ぶと、長さ $P/R$ 程度の区間で各非零 Fourier 項を処理するための微分次数は $O(k)$ で済む。さらに $k$ を $P$ ごとに選んだので、指数和の損失 $2^{O(k)}$ と、逆数和を足すときの節約 $(5/4)^{-k}$ を両立できる。

### 1　同じ桁位置を使える区間に分ける

$x\in[P,2P)$ に対し $r=\lfloor L/\log x\rfloor$ とし、$r$ および $v=\lfloor\log_2(n/x^r)\rfloor$ がともに一定の区間 $I$ に分ける。$R/3\le r\le R$、$U=2^v$ とすれば $1\le U\le n/x^r<2U$ かつ $U\le2P$ である。$r$ が一定の間の $\log(n/x^r)$ の導関数は $-r/x$。従って $|I|\le6B\log2<5B$。区間数は $O(R)$ である。実際 $r$ が一定の区間は $O(R)$ 個で、その各々での $\log(n/x^r)$ の変動の和は $\int_P^{2P}(R/x)\,dx=R\log2$ 以下なので、追加する二進の境界も合わせて $O(R)$ 個で済む。

$I$ の中で $j_i=r-i$（$1\le i\le k$）を検査する。$k\le R/16$ なので $j_i\ge1$。この $I$ の重みを $W(x)=\prod_{i=1}^k w(n/x^{r-i})$ とする。示したい正規化定数の評価は $\sum_I\sum_{p\in I}W(p)\ll P/\log P$ であり、内側の和は素数上に取る。

### 2　整数の等差数列上で積の尤度を平均する

任意の整数 $1\le d\le P^{1/8}$ に対して、一様に

$$
\sum_{\substack{m\in I\cap\mathbb Z\\d\mid m}}W(m)
 =\frac{|I|}{d}+O\!\left(1+\frac{B}{d}(\log P)^{-10}\right) \tag{4}
$$

が成り立つ。$|I|$ は実区間の長さである。積の有限 Fourier 展開で全ての周波数が零の項は $1$。係数の絶対値の総和は $(7/4)^k$ 以下である。それ以外の位相は

$$
g(x)=\sum_{i=1}^{k} h_i n x^{-r+i},
\qquad h_i\in\{0,\pm1,\pm2\},\qquad
\ell=\max\{i:h_i\ne0\}.
$$

$F=UP^\ell$、$M=8B/d$、$\phi(y)=g(dy)$ と置く。$R\le L\le P^{1/8}$、$R\ge64$ より $P^{3/4}\le M\le P$ である。区間 $I/d$ の整数の個数は $M$ 以下。$P\le F\le2P^{k+1}$ である。

整数 $2\le b\le2k+6$ について、ある絶対定数 $C$ により $I/d$ 全域で

$$
e^{-Ck}\frac{F}{M^b}\ \le |\phi^{(b)}(y)|
 \le e^{Ck}\frac{F}{M^b}. \tag{5}
$$

これを確かめる。$x=dy$ での第 $i$ 項の微分は $(-1)^b h_i(n/x^r)x^i(d/x)^b\prod_{a=0}^{b-1}(r-i+a)$。各因子 $r-i+a$ は $R/4$ と $2R$ の間で、$x\in[P,2P]$。従って第 $\ell$ 項の絶対値は $F/M^b$ の $e^{\pm O(k)}$ 倍の範囲にある。$i<\ell$ の各項と第 $\ell$ 項との比の絶対値は $2\cdot 8^b P^{i-\ell}$ 以下であり、その合計は $2\cdot 8^b/(P-1)=o(1)$ 以下。ここに $k\le 1+16\log(2+\log\log P)$ を使った。よって打ち消しは起きず、(5) が成り立ち、導関数の符号も $I/d$ 上で一定である。

$b$ を $\log F/\log M+1$ に最も近い整数に選ぶ。この $b$ は上記の範囲に入り

$$
M^{-3/2}\le F/M^b\le M^{-1/2}. \tag{6}
$$

次節で、(5)、(6) のもとで任意の固定 $A>0$ に対して

$$
\left|\sum_{y\in (I/d)\cap\mathbb Z}e(\phi(y))\right|
 \ll_A M(\log P)^{-A} \tag{7}
$$

を示す。$(7/4)^k\le(2+\log\log P)^{O(1)}$ だから、たとえば $A=12$ の (7) を全非零項に足すと (4) が得られる。定数項の整数の個数と $|I|/d$ の差は $O(1)$ である。

### 3　微分次数を増やしたときの損失を明示する

まず $J$ を長さ $M$ 以下の区間、$\psi$ を $J$ 上の実 $C^2$ 関数、$0<\lambda<1/16$、$A_0\ge1$ とする。$\lambda\le|\psi''|\le A_0\lambda$ なら

$$
\left|\sum_{h\in J\cap\mathbb Z} e(\psi(h))\right|
 \ll A_0 M\sqrt\lambda+\lambda^{-1/2}. \tag{8}
$$

実際 $\psi'$ は単調で、その値域の長さは $A_0\lambda M$ 以下。$\eta=\sqrt\lambda$ として、$\psi'$ が整数に距離 $\eta$ 以下となる部分は $O(1+A_0\lambda M)$ 区間、それぞれ長さ $2\eta/\lambda$ 以下である。残りの各区間では隣接差 $\psi(h+1)-\psi(h)$ は単調で、ある整数 $a$ に対し $[a+\eta,a+1-\eta]$ に入る（端の一項は別に数える）。$u(t)=1/(e(t)-1)=-1/2-(i/2)\cot(\pi t)$ のそこでの上限ノルムと全変動は $O(1/\eta)$。$e(\psi(h))=u(\psi(h+1)-\psi(h))(e(\psi(h+1))-e(\psi(h)))$ を離散部分積分すると、各区間の和は $O(1/\eta)$ となる。両部分を合わせれば (8) が従う。[二階微分判定との対応、O. Robert, 定理 1](https://perso.univ-st-etienne.fr/rool6510/robert-2015-indag.pdf)

次に $H=\lfloor M^{1/(16b)}\rfloor$ とし、$\Delta_h\phi(y)=\phi(y+h)-\phi(y)$ を $1\le h<H$ で $b-2$ 回取る。各回で引数が元の $I/d$ に入るよう和の区間を縮める。空区間の和は零である。最後の位相 $\psi$ の二階微分は、$\phi^{(b)}$ を辺長 $h_1,\ldots,h_{b-2}$ の箱上で積分したもの。積 $D_h=\prod h_j$ は $1\le D_h\le M^{1/16}$（$b=2$ では $D_h=1$）。符号一定と (5) から (8) の仮定が

$$
\lambda=e^{-Ck}D_h F/M^b,\qquad A_0=e^{2Ck}
$$

で成り立つ。$e^{2Ck}\le M^{1/40}$ は十分大きい $P$ で一様に成り立つ。(6) より $M^{-8/5}\le\lambda\le M^{-2/5}$ なので (8) による最後の和の絶対値は、$M$ で割ると $M^{-1/8}$ 以下である（十分大きい $P$）。

差分を一段戻す不等式も記しておく。高々 $M$ 個の連続した整数からなる区間に支えられた列 $|a_y|\le1$ を零で延長する。整数 $2\le H\le M$ について、$H\sum a_y=\sum_y\sum_{h=1}^{H}a_{y+h}$ に Cauchy–Schwarz を使い、平方を展開すると

$$
\left|\frac1M\sum a_y\right|^2
 \le\frac2H+4\max_{1\le h<H}\left|\frac1M\sum_y a_{y+h}\overline{a_y}\right|. \tag{9}
$$

外側の非零項が高々 $M+H$ 個であることを用いた。ここでは $M$ は実数でよく、$H\ge2$ である。$\delta=M^{-1/(40b)}$ とすれば $H^{-1}\le\delta$ かつ $M^{-1/8}\le\delta$。最後の和から (9) を $b-2$ 回戻すと元の和の絶対値は $6M\delta^{1/2^{b-2}}$ 以下になる。実際、正規化した子の上界 $6\delta^a$（$0<a\le1$）から親の上界 $\sqrt{2\delta+24\delta^a}\le6\delta^{a/2}$ が得られる。$b=O(1+\log(2+\log\log P))$ なので

$$
\frac{\log M}{40b\,2^b}\ \gg\ \frac{\log P}{(2+\log\log P)^{C_1}}
$$

となる絶対定数 $C_1$ がある。この量は任意の固定倍の $\log\log P$ より大きくなるので (7) が従う。[差分不等式、Tao, 254A Notes 5, Proposition 7](https://terrytao.wordpress.com/2015/02/07/254a-notes-5-bounding-exponential-sums-and-the-zeta-function/)

### 4　素数に制限して正規化定数を評価する

$z=\lfloor P^{1/16}\rfloor$、$\mu$ を Möbius 関数、$\varphi$ を Euler 関数、$G_z=\sum_{a\le z}\mu(a)^2/\varphi(a)$ とする。次の有限和で実数の重みを定める。

$$
y_a=\frac{\mu(a)}{\varphi(a)G_z},\qquad
\frac{\lambda_d}{d}=\sum_{\substack{a\le z\\d\mid a}}\mu(a/d)y_a
\quad(1\le d\le z).
$$

$\lambda_1=1$。また $|\lambda_d|\le1$ である。実際、平方因子を持つ $d$ の重みは零。平方自由な $d$ では

$$
|\lambda_d|=\frac{d}{\varphi(d)G_z}
\sum_{\substack{m\le z/d\\(m,d)=1}}\frac{\mu(m)^2}{\varphi(m)}.
$$

ここで各平方自由な $m$ に対し、$v\mid d$ とした全ての $mv\le z$ を $G_z$ の和で集めると、互いに重複せず、$\sum_{v\mid d}1/\varphi(v)=d/\varphi(d)$ 倍が得られる。さらに $\sum_{d\le z,\ a\mid d}\lambda_d/d=y_a$ は $\sum_{v\mid u}\mu(v)=1_{u=1}$ から従う。$[a,b]$ を最小公倍数として

$$
\sum_{a,b\le z}\frac{\lambda_a\lambda_b}{[a,b]}
=\sum_{\ell\le z}\varphi(\ell)
 \left(\sum_{\substack{a\le z\\\ell\mid a}}\frac{\lambda_a}{a}\right)^2
=\frac1{G_z}. \tag{10}
$$

最初の等式は $\gcd(a,b)=\sum_{\ell\mid a,b}\varphi(\ell)$。$G_z\gg\log z$ である。各整数を平方自由数と平方数の積に一意に書くと、$\sum_{m\le z}1/m\le(\sum_{b\ge1}b^{-2})\sum_{a\le z}\mu(a)^2/a\le(\sum b^{-2})G_z$ だからである。また $a=gu,\ b=gv,\ g=\gcd(a,b)$ と書けば $\sum_{a,b\le z}1/[a,b]\le(1+\log z)^3$。[二乗重みによる上界篩の背景、Tao, 254A Notes 4](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

$p\in I$ が素数なら $p\ge P>z$ なので $\sum_{a\le z,\ a\mid p}\lambda_a=1$。$W\ge0$ だから、全整数の和に広げてこの二乗を掛け、展開して (4) を $d=[a,b]\le z^2$ に使える。(10) より

$$
\sum_{p\in I}W(p)
\le \sum_{m\in I\cap\mathbb Z}W(m)
       \left(\sum_{\substack{a\le z\\ a\mid m}}\lambda_a\right)^2
\le \frac{|I|}{G_z}
 +O\!\left(z^2+B(\log P)^{-7}\right).
$$

$O(R)$ 個の区間について和を取ると、$RB=P$、$Rz^2\le P^{1/4}$、$\log z\asymp\log P$。従って $\sum_I\sum_{p\in I}W(p)\ll P/\log P$。これを (2) に代入すれば (3) の証明が終わる。

## 全区間を足す　係数 $1$ が出る箇所

1. $P=2^j$ とし、まず $P\ge L^8,\ R\ge64$ を足す。(3) を $P$ で割れば一区間の逆数和の上界を得る。$c=\log(5/4)$ とすると、$k$ の二つの候補から
   $$
   e^{-ck}\le e^c\exp(-cR/16)+(2+\log\log P)^{-16c}.
   $$
   $16c>2$ なので第二項の寄与は $\sum_{j\ge2}1/[j(2+\log(j\log2))^2]<\infty$。第一項について $J=L/\log2$ とすると $R=J/j$。$J/2^{m+1}<j\le J/2^m$（$m=0,1,\ldots$）に属する $1/j$ の和は $O(1)$ で、指数因子は高々 $\exp(-c\,2^m/16)$。従ってこちらも一様に可和である。

2. 残る $R<64$ では $P>n^{1/64}$。$m\ge2$ のとき $(m,2m]$ の素数の積は $\binom{2m}{m}\le4^m$ を割るので、$[2^j,2^{j+1})$ の素数逆数和は $O(1/j)$ である。$J/64<j\le J$ の $1/j$ の和は有界。$P<L^8$ となる最末区間の端のずれも含めて $\sum_{L^8<p\le 2L^8}1/p=O(1)$。以上より $p>L^8$ の寄与は $O(1)$ である。同じ $O(1/j)$ を $L<p\le L^8$ で足すと、$j$ の両端の比は高々定数なので $O(1)$。これで (1) の第一式が得られた。

3. 小素数に対する係数を明示する。上記の二進区間評価から $\sum_{p\le x}(\log p)/p\ll\log x$。$x\ge3,\ \sigma=1+1/\log x$ と置くと $0\le p^{-1}-p^{-\sigma}\le(\log p)/(p\log x)$。有限積を展開して
   $$
   \sum_{p\le x}p^{-\sigma}
   \le \log\prod_{p\le x}(1-p^{-\sigma})^{-1}
   \le \log\sum_{m\ge1}m^{-\sigma}
   \le \log(1+\log x).
   $$
   従って $\sum_{p\le x}1/p\le\log\log x+O(1)$。第一式に $x=L=\log n$ のこの上界を合わせれば第二式が従う。

この切り分けでは $p\le\log n$ の素数を全部数えている。そこから先の節約は (3) の総和に含まれない。$P$ が小さくなり $R=L/\log P$ が $P$ と同程度になると、桁位置を固定する区間の長さ $B=P/R$ は $O(1)$ になる。すると (6) に必要な、長い等差数列上での平均が失われる。これが今回残った障害である。

### 深い桁を持つ中間の素数については寄与が零に収束する

実は任意の正の関数 $s(n)\to\infty$ に対し

$$
\sum_{\substack{p\in G(n)\\\log n<p\le n^{1/s(n)}}}\frac1p=o(1). \tag{11}
$$

これも $n$ を平均しない主張である。次のように定数の依存を追えばよい。

1. 固定した $0<\epsilon\le1$ に対し、(3) は $P\ge L^{1+\epsilon}$ でも定数を $\epsilon$ に依存させれば成立する。$\theta=\epsilon/(1+\epsilon)$ とすると $R\le P^{1-\theta},\ B\ge P^\theta$。篩を $z=\lfloor P^{\theta/8}\rfloor$ に変えると、$d\le P^{\theta/4},\ M\ge P^{3\theta/4}$。従って (6) を満たす最近接整数は $2\le b\le 2+(4/(3\theta))(k+2)$。この範囲では (5) の積の各因子が $R/4$ と $C_\epsilon R$ の間にあり、導関数の比の誤差は $e^{O_\epsilon(k)}$ に収まる。$e^{O_\epsilon(k)}=M^{o(1)}$ なので (8)、(9) の証明は同じである。$b2^b\le(2+\log\log P)^{O_\epsilon(1)}$ から (7) の対数の任意冪の節約も残る。(4) を使う法はこの新しい $d$ の範囲で十分で、区間を合算した端の誤差は $Rz^2\le P^{1-3\theta/4}$。$\log z\asymp_\epsilon\log P$ なので (3) の主張がこの範囲まで従う。
2. $L^{1+\epsilon}<p\le n^{1/s(n)}$ にかかる二進区間を足す。最下端の一区間は $O(1/\log L)$。それ以外で $j\to\infty$ かつ $R=J/j\ge s(n)$。先の可和級数の第二項は $j\gg\log L$ 以後の尾部になり、第一項は $R\in[2^m s(n),2^{m+1}s(n))$ ごとに集めれば $O(\sum_{m\ge0}\exp(-c\,2^m s(n)/16))$。固定 $\epsilon$ のもとでどちらも零に収束する。
3. $L<p\le L^{1+\epsilon}$ の全素数の逆数和は、$O(1/j)$ を足して $O(\log(1+\epsilon)+1/\log L)$。ここの暗黙定数は $\epsilon$ に依存しない。まず $n\to\infty$ の上極限を取り、その後 $\epsilon\downarrow0$ として (11) が得られる。

### 残った範囲で上位・下位の検査が同時に誤る例

この障害には短区間の評価とは別に、実際の整数による例がある。奇素数 $p$ ごとに $k_p=\lceil16\log(2+\log\log p)\rceil$ とする。$p\le n$、$r=\lfloor\log_p n\rfloor$ のとき、下位 $k_p$ 桁が許容され、かつ上位側の検査 $\{n/p^{r-i}\}<1/2$（$0\le i\le k_p,\ r-i\ge1$）をすべて通れば $1/p$ を加える量を $\widehat f(n)$ とする。ない下位桁は零で埋める。本物の寄与素数は必ず通る。次の構成では

$$
\widehat f(n)-f(n)\ \ge\ \log\log\log\log n-O(1)
$$

がある無限列で成り立つ。発散するのは **過大計上分** である。

小さい例では $19770=(1000010020)_3=(1113040)_5$。両基数で単位桁は零、上の二つの剰余比 $\{n/p^r\},\{n/p^{r-1}\}$ は $1/2$ 未満だが、下から二桁目がそれぞれ $2,4$ なので両素数とも $B_n$ を割る。次の構成では検査数を $k_p$ に増やしても同じ現象が起こる。

1. 大きな整数 $y$ を選び、$S=\{p:3\le p\le y,\ p\text{ は素数}\}$、$K=\lceil16\log(2+\log\log y)\rceil$、$\eta=1/(20y^K)$ とする。$T=\lceil10(K+1)y^2\rceil,\ Q=\lceil200y^K\log y\rceil$ と置く。
2. $0\le j\le Q^{|S|}$ の各 $j$ から作る点 $(\{jT\log 2/\log p\})_{p\in S}$ を一辺 $1/Q$ の箱に入れる。同じ箱の二点の添字の差を $q\ge1$、$t=Tq$ とすれば、全ての $p\in S$ についてある整数 $r_p$ が $|t\log2-r_p\log p|\le\log y/Q\le\eta/10$ を満たす。$X=2^t$ は各 $p^{r_p}$ の $e^{\pm\eta/10}$ 倍以内にある。
3. 各 $p\in S$ で $n\equiv(p-1)p^K\bmod p^{K+1}$ を課す。法は互いに素なので解は積 $D=\prod_{p\in S}p^{K+1}$ を法とする一つの剰余類である。$\log D\le (K+1)y\log y$、$t\ge T$ なので $\eta X>D$。従って $[(1+\eta)X,(1+2\eta)X]$ 内でこれらの条件を同時に満たす整数 $n$ を取れる。
4. 各 $p\in S$ で $1<n/p^{r_p}<1+3\eta$ だから $\lfloor\log_p n\rfloor=r_p>K$。$i\le K$ の上位検査の小数部分は $p^i(n/p^{r_p}-1)<3\eta y^K<1/2$。また下位 $K$ 桁は零である。一方、位置 $K$（単位桁を位置 $0$ とする）の桁は $p-1$ なので $p\mid\binom{2n}{n}$。従って全ての $p\in S$ が偽陽性で、しかも $p\le y<\log n$ にある。
5. $t\le TQ^{|S|}$ より $\log\log n\le O((K+1)y\log y)$。従って $\log\log\log\log n\le\log\log y+O(1)$。一方、$\sum_{p\in S}1/p\ge\log\log y-O(1)$（下の (13) の後の有限積の議論）。$y\to\infty$ とすれば結論を得る。

この例は上位側に (3) と同程度の数の検査を置き、さらに下位側にも検査を足している。$\log n$ 以下まで同じ方法を延ばして一様定数を得るには、中間の桁か、これらの桁検査が捨てた情報が必要になる。

速度を指定しないなら、$\gamma_0=\sum_{k\ge2}2^{-k}\log k$ として、過大計上は $f(n)\to\gamma_0$ の列の上でも発散する。各 $y$ を固定したまま手順 2 の $T$ を任意に大きくする。手順 3 の区間内にある指定剰余類の整数は $\eta X/D+O(1)$ 個で、$\eta/D>0$ は $y$ だけで決まる。任意の固定 $\varepsilon>0$ に対し $|f(n)-\gamma_0|\ge\varepsilon$ となる $n\le(1+2\eta)X$ は $o(X)$ 個なので、十分大きい $T$ で典型値から $\varepsilon$ 以内の解を選べる。$y\to\infty$ に沿い $\varepsilon=1/y$ と順に選べばよい。[Erdős–Graham–Ruzsa–Straus、定理 2・3 の系](https://fanchung.ucsd.edu/ron/papers/75_03_prime_factors.pdf)

## 少数の桁を読んで許容語を判定できるか（辞書の試行 A）

この試行では整数の側をランダムにする。奇素数 $p$ を固定し、先頭の許容桁 $a$ と桁数 $r+1$ を既知とする。残り $r$ 桁を全 $p$ 文字から独立一様に選んだ法則を $U_p$、許容集合 $A_p=\{0,\ldots,(p-1)/2\}$ から独立一様に選んだ法則を $V_p$ とする。$\rho_p=|A_p|/p$。検査は $p$、桁数、先頭桁と既読桁だけを使い、次の桁位置を適応的に選んでよい。全桁が許容なら必ず受理する決定木とする。入力と独立な乱数を使う場合も、乱数を固定して同じ議論を適用できる。

既知の先頭桁を除いて異なる $m(t)$ 桁を読んで止まった記録 $t$ が $V_p$ の下で可能なら、その記録の確率比は $V_p(t)/U_p(t)=\rho_p^{-m(t)}$。記録を指定すると、読み取った各桁の値が決まり、残りは自由だからである。この記録は全桁許容の入力でも生じるので必ず受理される。従って

$$
\Pr_{U_p}(\text{受理})\ \ge\ \mathbb E_{V_p}\rho_p^{m(t)}
\ \ge\ \rho_p^{\,\mathbb E_{V_p}m(t)}. \tag{12}
$$

最後は指数関数の凸性である。固定 $K$ 桁以内なら、少なくとも $2^{-K}$ の割合を受理する。

この障害は元の重みでも消えない。検査が受理した奇素数 $p\le n$ 全体の逆数和を $\widetilde f(n)$ とする。$1\le a\le(p-1)/2$ に対し $[ap^r,(a+1)p^r)$ 内の整数は先頭桁 $a$ の完全な語である。$r\ge1$ なら $p\le n$ で、受理された整数は $\ge 2^{-K}p^r$ 個。一個の対数平均の重み $1/n$ は $1/[(a+1)p^r]$ 以上である。$r=1,\ldots,\lfloor\log_p X\rfloor-1$ で足す。任意の有限な奇素数集合 $S$ に対し

$$
\liminf_{X\to\infty}\frac1{\log X}\sum_{1\le n\le X}\frac{\widetilde f(n)}n
\ \ge\ 2^{-K}\sum_{p\in S}\frac1{p\log p}
              \sum_{a=1}^{(p-1)/2}\frac1{a+1}. \tag{13}
$$

内側の和は $\log p+O(1)$。また $\sum_{m\le x}1/m\le\prod_{p\le x}(1-1/p)^{-1}$ の対数を取れば $\sum_{p\le x}1/p\ge\log\log x-O(1)$（二次以上の項は $\sum_{m\ge2}O(m^{-2})$）。従って (13) の右辺は $S$ とともにいくらでも大きくなる。一回に一桁を読む固定予算の検査は、位置を適応的に選んでも、上からの近似としては対数平均の段階で発散する。一方、既知の一次平均 $A(t)=\sum_{1\le n\le t}f(n)=\gamma_0 t+o(t)$ を $A(X)/X+\int_1^X A(t)t^{-2}\,dt$ に代入すると、本物の対数平均は $\gamma_0+o(1)$。従って $\widetilde f-f$ の対数平均も発散する。(3) が使う実数の剰余比には下位桁の情報もある。実際、$5=(12)_3$ の上の桁 $1$ は許容されるが、$\{5/3^2\}=5/9>1/2$ である。(12) の読み出し回数の下界は、この剰余比を一度に使う手続きには適用していない。

固定した $n$ に戻った当初の案は、素数を $1/p$ に比例する確率で引き、同じ許容・禁止ビット列が出る衝突確率を使うものだった。しかし候補素数が $m$ 個しかないと、ビット列のエントロピーは $\log m$ 以下であり、長さ $k$ の一様ビット列からの KL は常に $k\log2-\log m$ 以上になる。さらに桁深さ $r$ だけで寄与を一律に減衰させる案には、$n=3^r$ が全ての $r\ge1$ で深さ $r$ に $1/3$ を供給する反例がある。尤度法 (2) は全ビット列の分布を一様にする要求を外し、一つの有限 Fourier 積の上界だけを使う。[既存の深さ別十分条件、§4 の式 (4.2)](https://www.erdosproblemaday.com/report/377)

## 原文未照合の引用

- **Mori v2 (2026)**。著者要旨に載る係数 $5$ を確認した。Zenodo の PDF 本文は取得できず、詳しい打切り点、証明、同稿からただちに出る系は未照合である。「この係数が文献上初めて」という主張は保留する。[v2 原記録](https://zenodo.org/records/24242760)・[掲載要旨](https://aixiv.online/abs/2611.01536)
- **Sander (1993)**。指定資料の対数重みつき漸近式は、出版社の数式画像およびリポジトリ本文を読み取れず未照合である。これを仮定する推論は上の証明にない。[出版社のページ](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/on-primes-not-dividing-binomial-coefficients/0B0D80C779A7597A123906BF2257CDB6)

有限の検算では $1\le n<180$ の全 $p\le n$（4,114 組）で桁判定を二項係数そのものと比較した。$z=2,6,15,32$ で (10)、$\lambda_1=1$、$|\lambda_d|\le1$ を有理数で確認した。漸近評価の根拠は上の不等式である。

## もう数時間あれば

- **高**　Mori v2 の原 PDF と本稿の (3) を突き合わせる。とくに、桁数を $P$ ごとに取り直す点と、$n/x^r$ を分割した後の区間長 $P/R$ がどこまで既出かを確認する。これで手法上の差分を絞れる。
- **中**　固定した桁深さ $r$ の殻 $n^{1/(r+1)}<p\le n^{1/r}$ における寄与が、整数 $n\to\infty$ に沿って $2^{-r}\log(1+1/r)+o_r(1)$ になるか、素数上の指数和で確かめる。これが各固定 $r$ で示せれば、殻数を十分ゆっくり無限大にして有限和の誤差を $o(1)$ に保ち、(11) で残りの殻を捨てて、$p>\log n$ の寄与の極限を $\sum_{r\ge1}2^{-r}\log(1+1/r)=\gamma_0$ と同定できる。この固定殻での点ごとの漸近式は今回の証明には含めていない。
- **低**　残った $p\le L$ を $J_j=[2^j,2^{j+1})$ に分け、各 $p$ の全桁を許容 $0$・禁止 $1$ の列にする（上位を零で埋める）。区間内の異なる二素数で列が一致する順序対の重み $\sum 1/(pq)$ を $C_j$、本物の寄与を $a_j=\sum_{p\in G(n)\cap J_j,\ p\le L}1/p$ とすると、$a_j^2\le2^{-j}a_j+C_j$、従って $a_j\le2^{-j}+\sqrt{C_j}$。対角項はこれで可和になる。残る $\sum_j\sqrt{C_j}$ を一様に抑えるには、異なる基数の列を結び付ける算術的な評価が要る。
