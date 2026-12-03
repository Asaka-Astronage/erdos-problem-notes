# 先行研究と定数の適用範囲

**2026年11月30日時点で確認できた原著には、非減少階差と和の余剰 $S=o(m^2)$ を同時に仮定して $K_{\rm conv}$ を決定する定理も、$K_{\rm conv}<\sqrt{8/\pi}$ を与える定理も見当たらなかった。** 以下では原著が与える結果と、本調査でそれらから導いた評価を明記する。網羅性・新規性は主張しない。

## 準 Sidon の定義と一般集合の比較値

| 出典と原文中の箇所 | 結果 | 凸な問題との関係 |
|---|---|---|
| Erdős–Freud, *On sums of a Sidon-sequence*, JNT 38 (1991), pp. 203–204、命題1の後の無番号の定義・構成 | 一般集合で $2/\sqrt3$ を達成。和が反復する値を一つにできる | 左右を鏡映でつなぐ。階差が反転するため弱凸性を継承しない。[掲載誌](https://doi.org/10.1016/0022-314X(91)90083-N)・[Erdős 自身による再述 pp. 39–40](https://hrj.episciences.org/125/pdf) |
| Pikhurko, *Dense edge-magic graphs and thin additive bases*, 定理2・3 | 最大和集合サイズ $s(m,n)\le n+(1/4-1/(\pi+2)^2+o(1))m^2$。従って和型の準 Sidon に $m\le((1/4+1/(\pi+2)^2)^{-1/2}+o(1))\sqrt n$ | 定数は $1.8639491169\ldots$。定理2の次の式 (4) は Erdős–Freud の下界。グラフの条件は定理3の仮定には入らない。[著者版 pp. 2098–2099](https://pikhurko.github.io/E/Pikhurko06dm.pdf) |
| Cilleruelo, *Quasi Sidon Sets*, 定理2.1・系2.4 | $m<\sqrt n+\sqrt{m^2-\vert B-B\vert }$。従って差型の準 Sidon なら $m\le(1+o(1))\sqrt n$ | 同論文は系2.4直後に、和型では鏡映構成が定数1の反例になることを明記。$[0,N]$ に用いるときは $n=N+1$。[原著](https://matematicas.uam.es/~franciscojavier.cilleruelo/Papers/quasi-Sidon%20-%20greedy%20-%20solo%20A-A.pdf) |
| Cilleruelo–Ruzsa–Vinuesa, *Generalized Sidon sets*, 定理1.5・§5 | 順序付き表現数が全点で $g$ 以下の最大サイズを $\sqrt{gN}$ で割り、$N\to\infty$ の後 $g\to\infty$ とすると、連続な自己畳み込み制約の極値 $\sigma$ に一致 | $g$ を動かす二重極限。和型の $o(m^2)$ は非常に大きな表現数も許す。連続比較には同じ正規化を利用できる。[原著](https://arxiv.org/pdf/0909.5024) |

1991年論文は出版社の抄録まで直接照合した。公開PDFを取得する複数の経路で本文を開けず、同論文の印刷ページ全体は直接照合できなかった。構成と定数は Erdős 自身の論文、Pikhurko の式 (4)、Cilleruelo の系2.4直後で別々に確認した。鏡映の計算も次の通り再現できる。[Erdős, 1981, §2](https://www.renyi.hu/~p_erdos/1981-33.pdf)・[Erdős, 1992, pp. 39–40](https://hrj.episciences.org/125/pdf)

$D\subset[1,L]$ を $|D|\sim\sqrt L$ の Sidon 集合とし、$D\cup(3L-D)\subset[0,3L]$ を取る。左同士、交差、右同士の和の値域は互いに交わらず、交差和は $3L+(d-d')$。差 0 のところだけ $|D|$ 回重なるので $S=|D|-1$、比は $2/\sqrt3$ に収束する。右半分の階差は左半分と逆順で、長い真の Sidon 集合からこのまま凸な例を得ることはできない。

## 自己畳み込みと一般集合の上界

Schinzel–Schmidt の定理1は非負係数多項式の平方と、長さ1の台をもつ非負関数の自己畳み込みの極値を結ぶ。定理2は比 $\|g*g\|_1/\|g*g\|_\infty$ の上限 $B$ に対し $4/\pi\le B<1.7373$。逆平方根型は下界の例である。一般の非負関数ではこれを超えるという Matolcsi–Vinuesa の例がある。本調査の非増加という制約下の比較原理・等号一意性は PROOFS.md 定理2で直接証明した。[Schinzel–Schmidt, 定理1・2](https://www.impan.pl/shop/en/publication/transaction/download/product/82617)・[Matolcsi–Vinuesa, §4](https://math.bme.hu/~matolcsi/sch0914.pdf)

長さ $1/2$ の台、質量1の自己畳み込みの最大値の下界を $C$ とする。和型の準 Sidon 集合の極限と平滑化から、凸性を仮定しない場合にも $K\le2/\sqrt C$ と導ける（PROOFS.md 補題1直後）。Matolcsi–Vinuesa 定理3.2の $C\ge1.2748$ で $K<1.772$。Tomar の2026年プレプリント定理1.1の $C\ge1.337$ を使うと $K\le1.729674138\ldots$。後者は原著の計算機証明を引用し、証明書は本調査では再実行していない。両論文自体の主題は連続極値である。従って背景の $1.86394$ は Pikhurko の定理値として正確だが、利用可能な一般上界はそれより小さい。[Matolcsi–Vinuesa, 定理3.2](https://math.bme.hu/~matolcsi/sch0914.pdf)・[Tomar, 定理1.1・系1.2](https://www.mefyi.com/papers/first-autocorrelation-constant/first-autocorrelation-constant.pdf)

## 凸集合の和・差・表現数

| 出典 | 原文で確認した結果 | この問題への含意 |
|---|---|---|
| Elekes–Nathanson–Ruzsa, *Convexity and sumsets*, 系3.3 | 隣接差が厳密に増加する $m$ 点 $B$ と $\vert D\vert =m$ に $\vert B+D\vert \gg m^{3/2}$ | 和集合を下から評価する。本問は $m(m+1)/2$ からの欠損を下から評価する問題。[原著 p. 196](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1999-95.pdf) |
| Schoen–Shkredov, *On sumsets of convex sets*, 定理1 | 厳密凸で $\vert A+A\vert \gg m^{14/9}(\log m)^{-2/3}$、$\vert A-A\vert \gg m^{8/5}(\log m)^{-2/5}$ | 区間長 $N$ で正規化した準 Sidon 定数は定めない。[原著](https://arxiv.org/pdf/1105.3542) |
| Schoen, *On convolutions of convex sets and related problems*, 定理4.1 | 厳密凸で $\max_n r_{A+A}(n)\ll m^{2/3}$ | 弱凸では等差数列が線形の最大表現数を持つ。以前の局所手稿 §2 は長い平坦区間を別扱いする。[原著 §4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5B0A90BBE319891E49E9E53F23284971/S0008439500012224a.pdf/on-convolutions-of-convex-sets-and-related-problems.pdf) |
| Bloom–Führer–Roche-Newton, *Additive structure in convex sets*, 定理4・5、定理9・系16 | 厳密凸な実集合で最大和表現数の指数 $2/3$ は達成可能。内部の Sidon 部分集合の最大サイズに、一般下界 $m^{1/2+1/75-o(1)}$ と、一部の集合で上界 $O(m^{3/4})$ | 部分集合を抜き出しても階差非減少は一般には保存されず、その区間長も制御されない。[原著](https://arxiv.org/pdf/2509.01568) |
| Roche-Newton–Warren, *A convex set with a rich difference*, 定理1・2 | 厳密凸な集合の非零の差の最大表現数は $\lfloor m/2\rfloor$ まで行け、かつこれが上限。整数への拡大も可能 | 差の大重複と和の大重複を区別する。同著者の加法的・乗法的 Sidon 部分集合に関する別論文の定理1.2も区間内の弱凸準 Sidon の評価を与えない。[差の原著](https://arxiv.org/pdf/2208.03258)・[部分集合の原著](https://arxiv.org/pdf/2103.13066) |
| Beker, *On a problem of Erdős and Graham about consecutive sums in strictly increasing sequences*（arXiv:2311.10087）, 定理1.3・2.1および定理1.4 | 階差 $3i+\varepsilon_i$ の累積和は厳密凸で、期待加法エネルギー $O(m^2)$。異なる連続区間和が $\gg m^2$ 個になる例を与える | $E=O(m^2)$ の暗黙定数、あるいは $\vert B+B\vert \gg m^2$ だけでは $S=o(m^2)$ は出ない。[原著](https://arxiv.org/pdf/2311.10087) |
| Hegyvári–Pach–Tang, *Consecutive sums and Reconstructing Problems*, 定理2.1・2.2・3.1 | 定理2.1は Ruzsa の高べきの狭義 Sidon 例。定理2.2は指定の係数条件を満たす整数値の丸め二次型が無限 Sidon 列になることを排除し、二階差の上下界と定理3.1を使う | 真の無限 Sidon 性と、有限接頭辞の余剰率が 0 に近づくことは異なる。丸め誤差が小さい場合の和の密度は PROOFS.md §5参照。[2026年11月23日版原著](https://arxiv.org/html/2611.30462v1) |

本件で参照された以前の手稿 §2 は $m\ge(1+\eta)\sqrt{N+1}$ で $S_B\gg_\eta m^{4/3}$。$m^2$ で割るとこの下界は 0 に向かう。$a_k=(\pi/8)k^2+o(k^{4/3})$ のときの無条件の穴 $\gg X^{2/3}$ と、本問の $o(k^2)$ の下での正下密度も区別する。指定された討議の実ファイル名には時刻 0651 が入る。以前の証明 §2・数値監査・討議

関連する別の境界問題に、平方数集合とその加法補集合の和が全ての十分大きい整数を覆う場合がある。Ding–Sun–Wang–Xia の定理1.1は、その表現数の $N$ までの超過が $0.193\sqrt N$ 以上とする。ここでは片方が正確な平方数集合であり、本問の一つの弱凸集合による自己和には直接適用できない。[掲載誌の定理1.1](https://www.sciencedirect.com/science/article/abs/pii/S0012365X25003711)
