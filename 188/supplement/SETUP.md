# Erdős #188 を情報理論で調べる前提


## 問題の量化子

平面を複素平面と同一視し、赤集合を $R$、青集合をその補集合とする。$S^1=\{u\in\mathbb C:|u|=1\}$。長さ $k$ が許容される条件は

$$
\exists R\subseteq\mathbb C\quad\Bigg(
\Big[(\forall x\in\mathbb C)(\forall u\in S^1)\ 
\neg(x\in R\ \land\ x+u\in R)\Big]
\quad\land\quad
\Big[(\forall z\in\mathbb C)(\forall d\in S^1)
(\exists j\in\{0,\ldots,k-1\})\ z+jd\in R\Big]\Bigg).
$$

上の二つの条件には同じ $R$ を使う。求めるのはこれを満たす $k\in\mathbb N$ の最小値 $K$。添字集合は $0\le j<k$ を意味し、$k=0$ では空である。可測性・周期性の仮定はない。許容長の集合は上に閉じている。同じ彩色でどの長い列の先頭 $k$ 点も赤に当たるからである。[formal-conjectures の定義 `s` と `IsLeast`](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/188.lean)

## どこまで既知か

- **下端 $K\ge8$**。Hoff–Hu–Liu の定理1は、任意の平面2彩色に赤の単位距離対または青の単位間隔7連があると述べる。三角格子の2行9列の許容パターンに成り立つ二次不等式を、不変測度と半径だけに依存する二点相関で平面に持ち上げている。著者自身が同様の LP 探索では8連用の不等式を得られなかったと記し、§10 の Problem 1 に8連を挙げる。[Hoff–Hu–Liu、定理1・§3・§10](https://arxiv.org/html/2611.14131v1)
- **上端 $K\le42$**。Plasma AI／Jacob Parish の `upper_bound` は $42$ が許容長であると述べる。周期的な円板族がどの始点・方向の42連にも当たることと、その同じ集合が単位距離を避けることを組み合わせる。下端も同じリポジトリの `lower_bound` にある。今回は定理文と構成の接続を読み、Lean の再実行はしていない。[定理文](https://raw.githubusercontent.com/plasma-ai/erdos-188/main/Solution.lean)・[構成と証明書](https://github.com/plasma-ai/erdos-188)
- このため青8連の強制なら $K\ge9$、青41連の回避なら $K\le41$。指定された `pool.json` と `CANDIDATES.md` 前半の $5$ と約 $10^7$ は歴史的な比較値。`CANDIDATES.md` 後半および `priorb0.md` の #188 節が $8\le K\le42$ を記している。`priorb1.md` と `priorb2.md` は見出しと全文検索を確認し、#188 を扱う節はなかった。

## 情報量を定義する際の障害

単位ベクトル $d$ を一つ固定すると、反例の直線上では赤から次の赤までの歩数は $2,\ldots,8$ に収まる。これだけなら周期列がいくつも存在する。異なる方向や異なる始点から読んだ語が、交点で同じ色を与え、別の直線の単位辺でも赤同士にならないことが必要である。確率0の例外を無視して平面構成を作ることもできない。

反例から確率分布を取り出す場合は次の既知の補題が使える。$F=\mathbb R\cap\overline{\mathbb Q}$、$G=F^2\rtimes\mathrm{SO}(2,F)$ とする。有限色で指定された有限の単色配置を避ける $F^2$ の彩色全体が非空なら、その空間上に $G$ 不変な Borel 確率測度が存在する（Hoff–Hu–Liu、補題10、平面の場合）。平面反例を $F^2$ に制限すれば非空という仮定を満たす。ここで測るのは色の有限パターンの確率であり、元の赤集合のルベーグ面積を仮定しない。[補題10と彩色空間の定義](https://arxiv.org/html/2611.14131v1#S2.SS1)

先行の検索では「Euclidean Ramsey」「unit distance」「blue progression」に entropy、return time、autocorrelation を組み合わせた。上記の7連論文は不変確率測度を既に用いている。検索範囲内で8連の強制をエントロピーで示した原典は見つからなかった。新規性の根拠には用いない。
