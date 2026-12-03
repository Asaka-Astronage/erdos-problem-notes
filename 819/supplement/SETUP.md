# Erdős #819 の設定

2026年11月29日 11時57分36秒 JST に開始。以下では整数区間を用いる。

## 量化子と評価対象

各自然数 $N$ に対して $k=\lfloor\sqrt N\rfloor$ と置く。まず $A\subseteq[1,N]$ をちょうど $k$ 元の全ての集合にわたって動かし、各 $A$ について

$$
F_N(A)=\#\{s\in[1,N]:\exists a,b\in A,\ s=a+b\}
$$

を数える。その最大値が $f(N)$ である。すなわち、各 $N$ についてある $A$ が値 $f(N)$ をとり、同じ条件を満たすすべての $B$ が $F_N(B)\le f(N)$ を満たす。$a=b$ を許し、一つの整数に複数の表現があっても寄与は 1。$N=0$ では空集合により $f(0)=0$。

原問は $f(N)$ の漸近評価を求める。Lean の開問題は、未指定の関数 `erdos_819.answer` に対する $f\sim\mathrm{answer}$ atTop であり、先頭項が定数倍 $cN$ であることも証明を要する。今回の具体的な問いは、$f(N)/N$ の極限の存在、上限 $1/2$ に到達できるか、または既知の上下界の間を狭められるか。下界 $c$ の改善を主張するなら、任意の $\varepsilon>0$ について、ある $N_0$ が存在し、すべての $N\ge N_0$ に対して、ある適格な $A=A(N)$ が $F_N(A)\ge(c-\varepsilon)N$ を満たすことまで示す。[Lean 原文](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/819.lean)

## 確認した出発点

- $P=\binom{k+1}{2}$ 個の順序なし対（対角込み）から各和が生じるので、$f(N)\le P\le (N+\sqrt N)/2$。従って $\limsup f(N)/N\le1/2$。
- 指定資料が帰する古典的評価は、任意の $\varepsilon>0$ について十分大きい全 $N$ で $(3/8-\varepsilon)N\le f(N)\le(1/2+\varepsilon)N$。Erdős–Freud の命題1の本文は今回**未照合**。この歴史的帰属は今回の証明の仮定に用いない。[Erdős–Freud 論文](https://doi.org/10.1016/0022-314X(91)90083-N)
- Liu の公開原稿の定理3は、この $f$ に対して $\liminf_{N\to\infty} f(N)/N\ge(16\sqrt2-17)/12=0.4689514164\ldots$ を主張する。原文の定義・定理・構成を照合した。$N=4q^2$ で $q$ 元の Sidon 集合と反射したコピーを配置し、二つの小さなランダム平行移動で三種類の和の重なりを評価する。上側のコピーを動かすと、重なりの減少と $N$ を超える和の増加が競合する。[Liu, 定理3・20、系25](https://leon2k2k2k.github.io/assets/pdf/erdos/erdos819.pdf)
- 指定フォルダ内の `pool.json` の `n=819`、`CANDIDATES.md` の選定表・既知結果表、`priorb0.md` から `priorb2.md` を確認した。個別節は `priorb1.md` のみ。選定表の初出の行は `|A|` で途切れており、数値と未決部分は後の表と個別節に従った。有限の正確値は今回の目標に用いない。

## 二つの損失

$r_s=\#\{(a,b)\in A^2:a\le b,\ a+b=s\}$ とすると

$$
P-F_N(A)=\sum_{s>N}r_s+\sum_{s\le N}(r_s-1)_+ .
$$

第一項は切断で消えた入力対、第二項は受け取った和から区別できない入力対の余分な個数である。この恒等式は各和ごとに引けば出る既知の出発点。上界を下げるにはすべての集合について右辺に線形下界を、下界を上げるには各 $N$ に対して右辺の小さい集合を与える必要がある。[同じ分解を用いた既存の計算報告、第2節](https://www.erdosproblemaday.com/report/819)
