# Erdős #197 の先行照合

**独立ランダム配色の定性的な結論には先行がある。** Alex Lopez が 2026 年 11 月 12 日公開の Theorem RS で、各正整数を独立に確率 $0<p<1$ で入れた集合は、ほぼ確実にどんな列挙でも単調三項等差数列を含むと明記している。証明の方針まで「アンカー区間からの倍増木と分岐過程」で一致する。補集合にも $1-p$ で適用すれば両色同時である。公開文には個数最小化、三点形の臨界値、エントロピー予算の表は書かれていない。[11月12日の元の版、270行](https://github.com/Alex-lop/erdos-195-197-paper/blob/14db5f0ad7f7c27d7a06cd6f48e66ec07bc6dd6b/README.md#L270)・[著者の公開 TeX、定理と証明方針](https://github.com/Alex-lop/erdos-195-197-paper/blob/9faf749f6448448797941544e8f8a63d66fb5961/erdos-195-197.tex#L586)

原稿とコミットの日付を開いて照合した。**RS の元の完全な証明は未照合**。著者は詳細を非公開の working notes に分類している。「AI referee を通過」「Lean」の表示は外部査読の意味に取らない。この回の確率定理には独立に追える証明を付した。この証明は RS の新規性を主張するものではない。[清書](PROOF.md)Lopez が記す Kasel の $p=1/2$ に限った先行予想については、そのノート原文は**未照合**。Kasel の arXiv 論文本体では該当する記述を見つけなかった。[公開状況についての著者の説明](https://github.com/Alex-lop/erdos-195-197-paper/blob/14db5f0ad7f7c27d7a06cd6f48e66ec07bc6dd6b/README.md#L326)

## 原問題と、直接重なった結果

|原文|原文を開いて確認した範囲|この回との関係|
|---|---|---|
|Davis–Entringer–Graham–Simmons (1977), Concluding Remarks 3, p.89|PDFの紙面を確認。三つの集合に分けた直後に、二つにできるかを問う。|二つの集合は同時に全整数を覆い、各列は片側の列挙。[原論文 p.89](https://fanchung.ucsd.edu/ron/papers/77_06_no_long_aps.pdf#page=9)・[Lean の二つの全単射](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/197.lean)|
|W. Kasel (2026), Lemma 4|HTML の補題・証明まで確認。任意の回避列挙可能な $S$、任意の有限 $F\subset S$ について、$u_{k+1}=2u_k-f_k,\ f_k\in F$ という $S$ 内の無限増加列は存在しない。|有限アンカー判定そのものは既知。主定理は指定された倍増区間の集合についての否定である。[§3.1](https://arxiv.org/html/2609.02939v1#S3.SS1)|
|Lopez (2026), Theorems K, RS と Corollary I|公開原稿の本文と TeX を開いた。K の一次元の場合は、円の単色開弧の二つの位相を両端にして二アンカーで閉じる証明まで一致する。多周波数トーラスの開窓の場合の K は公開文面あり、詳細ノート未照合。|旧 D の円回転開弧の排除は再証明。一般のコンパクト群については今回も有限被覆を自証する。Corollary I は、隣接二点 $v,v+1$ を持つ回避可能集合には $[P,2P-v+6]$ が無限回は含まれないというもの。長い倍増区間を円柱の先に指定するカテゴリーの系はこの既知結果からも従う。[K・RS](https://github.com/Alex-lop/erdos-195-197-paper#55-rotation-sets-and-random-sets)・[区間に関する著者原稿](https://github.com/Alex-lop/erdos-197-interval-gadget)|
|A. Sharma (2009), Corollary 2.7.2|最初の PDF 配布先は取得失敗。別の原論文 PDF で $\Theta$ が 3-free を表す定義と系の本文を確認。$[n]$ の任意の 3-free 順列の先頭少なくとも $\lfloor n/2\rfloor-6$ 項は同じ偶奇。|位相的に典型な配色では両色の列挙が不可能という系に使用。[$\Theta$ の定義・系を含む原論文](https://citeseerx.ist.psu.edu/document?doi=2820908c4efa427df31fb632b00ecd0318955ce4&repid=rep1&type=pdf)|

## 確率・情報と隣接分野

- LeSaulnier–Vijay は回避列挙可能な単一集合の密度の構成を扱う。Geneson も上密度についての構成を扱う。いずれも本文を開いた。有限加法集合上の**順序を無作為にする**研究もあり、有限集合の一様順列をサンプルする定義を原論文で確認した。本件で無作為化するのは元の正整数集合の所属で、その後の列挙は自由である。[LeSaulnier–Vijay](https://arxiv.org/pdf/1004.1740)・[Geneson](https://arxiv.org/html/2608.12604v1)・[Goh–Zhao, Arithmetic subsequences in a random ordering of an additive set](https://arxiv.org/pdf/2012.12339)
- 重複する枝の隣接例として、黄金比に基づくランダム Cantor 集合で、同じ区間の異なる表示を区別し、期待区間数を調べる原論文を開いた。縮尺・確率空間・問う量が異なり、#197 の有限アンカー個数、整数頂点単位のサイト採用、またはここでの三連続の臨界値の出典にはしない。[原論文 §§1–3](https://arxiv.org/html/2601.20644v1)
- 今回の範囲で、#197 に接頭語の Shannon エントロピー不足 $N-H(C_{\le N})$ を課し、許容アンカー数ごとに必要十分な limsup 指数を求めた先行は特定できなかった。公平な二進木の臨界性、有限分岐木、KL の二値事象への評価、二次モーメントの不等式自体を成果として数えない。使った形はいずれも清書内で導出した。

## 力学系で使う入力

1. Furstenberg (1977), Theorem 1.4。有限測度保存系、正測度集合 $B$、整数 $k>1$ に対し、ある非零整数 $n$ で $\bigcap_{j=0}^{k-1}T^{-jn}B$ が正測度。原 PDF の紙面 p.211 で確認。当方の系は可逆な確率保存系で、負の $n$ は交差を移動して正に変えられる。[原論文 p.211](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/furstenbergsz.pdf#page=8)
2. Kelley–Meka, *Strong Bounds for 3-Progressions*, v6, Theorem 1.2。$A\subset[1,N]$ の密度が $2^{-d}$ 以上なら $x+y=2z$ の順序つき解が少なくとも $2^{-O(d^{12})}N^2$ 個ある。原文 p.2 の式・自明解の扱いを確認。ここで必要な量は固定 $d\ge1$ における正係数だけである。[原論文 Theorem 1.2](https://arxiv.org/pdf/2302.05537v6#page=2)
3. Lenz, *Continuity of eigenfunctions of uniquely ergodic dynamical systems and intensity of Bragg peaks*, Theorem 2 の Corollary 1。離散可換群の一意エルゴード系で連続観測量が全ての文字に対するスペクトル射影ゼロなら、任意の van Hove 列で文字を掛けた平均は、文字と始点について一様に 0 になる。原文を開いた。今回使う整数区間版は別途証明する。新しい検討対象は、この解析的結論から整数の有限アンカーを実際に取り出す箇所である。[原論文 §3, Corollary 1](https://arxiv.org/pdf/math-ph/0608026#page=10)
4. Host (1986), Théorème (1.4)(i)。原著での仮定は、有限アルファベット上で原始的、文字上で単射、かつ片側固定点のブロック始点を有限長の前方語で認識できる置換。結論は各可測固有関数が連続固有関数にほとんど至る所で一致すること。原文 pp.530–531 を確認。これ一つで任意の置換から仮定を外すことはしない。[Host 原論文](https://doi.org/10.1017/S0143385700003679)
5. Durand–Host–Skau, Proposition 20。任意の原始的・非周期的置換に付随する**両側**置換系は、定常な適正順序付き Bratteli 図式の Vershik 系と位相同型。Cortez–Durand–Host–Maass, Propositions 5, 14 は、線形再帰 Cantor 系の一意エルゴード性、および入れ子の塔の接続行列がある段以降一定であるときの全ての固有関数の連続代表の存在を与える。双方の原文を開いた。後者の §4.1 は置換部分シフトがまさにこのクラスに属することも明記する。同論文の定義1は、極小 Cantor 系に (KR1)–(KR6) を満たす入れ子の開閉な塔分割があり、ある定数 $L$ で全ての $n,k,l$ に対して塔高が $h_l(n)\le L h_k(n-1)$ であること。「定常」は同じ分割列の接続行列 $M(n)$ が、ある段以降一つの行列に等しいことを意味する。[Durand–Host–Skau, Prop.20](https://arxiv.org/pdf/0807.3621#page=25)・[Cortez–Durand–Host–Maass, §4.1, Prop.14](https://arxiv.org/pdf/0801.4616#page=10)

6. Durand, *Decidability of uniform recurrence of morphic sequences*, Theorem 3。任意の一様再帰的 morphic 列は primitive substitutive、すなわちある原始置換の片側固定点を文字ごとに符号化した列。原文 p.1 の定理、§2 の定義、§5.1 の証明箇所を開いた。これを使う際、片側の固定点は両側置換系の一点の正側に持ち上げ、色はその文字の連続関数として読む。[Durand, Theorem 3](https://arxiv.org/pdf/1204.5393)・[同 §5.1](https://arxiv.org/pdf/1204.5393#page=16)

## どの主張をどこまで既知と判定したか

|命題|今回の扱い|
|---|---|
|有限アンカーの無限反射軌道が一つあれば全ての片側列挙が失敗|Kasel の既知補題。|
|独立配色では確率1で両色の全列挙が失敗|Lopez RS の公表済み命題の直接の系。証明方針も重複。|
|公平な場合に二点では足りず三点で足りる、一般の最小数、固定三点形の臨界値、予算の必要十分条件|開いた #197 の原稿に同じ定理は見つからず。独自の証明がある部分だけを記録。|
|無理回転の単色開弧で二アンカー|Lopez K の公開証明と一致。|
|単色の倍増区間を持つ配色がカテゴリーの意味で典型となるため両色で列挙不能|Lopez Corollary I または Sharma と初等的な反射を組み合わせた直接の系。新しい独立な区間定理には数えない。|
|一意エルゴード系で点スペクトル成分ゼロならフーリエ平均は全周波数で一様にゼロ|Lenz の既知結果。清書には整数の場合の直接証明を置く。|
|フーリエ係数が小さい一窓から有限反射軌道を作ること、一様再帰的 morphic 配色の #197 への適用|開いた原稿では同じ応用を特定できなかった。既知の置換系の定理は前節の原典に依る。|

## 探索の範囲

2026-11-29 JST。ネット照合は 09:22:36–09:28:47 頃（約6分11秒）。その後は取得済み本文の照合と本記録の作成。前回ファイルと公開資料を区別した。禁止されたドメインのページは取得していない。

|場所|主な検索語・調べ方|結果と限界|
|---|---|---|
|ウェブ検索、arXiv、数学者・大学・学会の配布先|“two-set permutation” Bernoulli, “3-avoidable” random subsets, “orbit obstruction” anchors, “two-set permutation problem” entropy compression, “3-permutable” substitution, Fourier, Baire, weak mixing|番号だけでは無関係の結果が多い。Kasel 本文、Lopez 著者原稿、有限集合のランダム順序論文を個別に開いた。|
|GitHub 公開リポジトリ、著者の履歴|erdos-197、Kasel のリポジトリ内で random / Bernoulli、Lopez で rotation / random / working notes、初版 README と TeX の該当段落|Kasel 公開リポジトリのコード検索は2語とも 0 件。Lopez は**初版**ですでに RS を記載。11月28日付 Park の公開ノートも部分結果の表明。一般の GitHub issue 番号検索は他分野の #197 が多数で否定の根拠にしない。|
|確率・フラクタルの文献|dyadic overlapping directed binary tree, integer digits, 2n+1 2n+2, critical probability 0.366025, random Cantor set with overlaps|一致した臨界値・三点形の判定は特定できなかった。異名の有向グラフとして既知である可能性は残る。|
|力学系の文献|Host valeurs propres substitutions, stationary Bratteli diagrams measurable eigenfunctions, uniform recurrence morphic sequences, uniform Wiener–Wintner|前節の原典に到達。置換のスペクトル定理・morphic 列の構造定理は既知で、#197 に適用した結果の新規性とは分ける。|

未照合として残すものは Lopez の非公開 RS・多周波数 K の詳細、および同原稿が言及する Kasel の私的または未特定の公平配色ノート。これらから定理を借りて穴を埋めた箇所はない。同一結果を検索で見つけなかった項目について、世界初の判定は行わない。


## 文献照合後に得た強化の位置づけ

清書 §8 の任意の偏りでの成長指数と KL の二点級数、および §9 の対数周期の六区間判定、区間の外への順位比較、倍率の代数性・共役の条件、非周期区間と帯ごと有界な変更への拡張は、ネット探索の後に導いた。これらの固有の式や語による追加検索はしていない。§9 の最も近い入力は、上で原文を確認した Sharma の区間の偶奇定理と、Lopez の倍増区間の排除である。材料の旧 AUTOMATIC.md §2 には、固定した古いアンカーを使い、次の単色区間**内**の隣接二点へつなぐ順位比較が既にある。§9.3 の入力として再使用した。§9.4–9.7 で必要になったのは、二段以上の偶奇を用いて、次の単色区間の**外**にある隣接二点にも同様の比較を及ぼす段階である。ここでの数学的主張に外部の未照合定理は使っていない。これらの強化の既知性は専用の追加調査を要する。
