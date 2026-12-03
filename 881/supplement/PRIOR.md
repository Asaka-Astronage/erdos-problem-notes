# 先行調査　位数3、二項和の型、無限同時削除

**調べた範囲では、前回の法 $25^d$ の定理と同じ仮定・結論を持つ先行、および #881 に反転・ビット反転した窓の経験分布を使う先行は見つからなかった。** 無限削除の上界、薄い極小基底、Sidon 3基底の存在、エントロピーの比較不等式にはそれぞれ直接の原典がある。これらの再証明を新しい成果には数えない。以下は優先権の確定ではなく、2026年11月29日 JST の検索記録である。

## 何をどこで探したか

外部検索と原文閲覧は 10:40:06–10:47:24 の時間帯に限定した。前回の閲覧記録と、この回に本文を確認できたものを区別した。指定の禁止サイトは取得していない。

| 対象・検索先 | 主な検索語 | 結果 |
|---|---|---|
| Web の論文検索、EMIS、GitHub 原文 | “minimal asymptotic additive basis removing infinite subset order h+1”, “partie infinie bases additives ordre h+1”, “Erdos881 k = 3” | Deschamps–Grekos と位数2の Lean 証明。位数3一般の検証済み証明は確認できなかった。 |
| 著者アーカイブ、arXiv、IM PAN、Cambridge | “minimal asymptotic bases density sumset 2A”, “9/25 minimal asymptotic basis”, “residue classes”, “block frequencies reflected sumset deletion” | 桁基底、基底自体の密度、表現の独立性が近い。$2A$ の位相別制約から反転衝突を強制する同じ定理は見つからなかった。 |
| 情報理論原文、arXiv、Web の番号検索 | “881 entropy additive basis deletion”, “reverse complement block frequencies”, “Csiszár method of types empirical distribution”, “Jensen Shannon total variation Lin” | 型・発散・確率順序の一般論と本問への適用を照合した。本問への適用を記す論文は確認できなかった。 |
| arXiv、出版社、著者版 PDF | “Pilatte Sidon basis representation function triple upper bound”, “Pilatte subbasis”, “49/200”, “minimal Sidon asymptotic basis order four infinite deletion” | Pilatte の構成と3項被覆の証明に到達した。全目標での今回の三項表現数上界と、任意の3部分基底への帰結を述べた文献は見つからなかった。 |
| Erdős・Nathanson・Tetali の著者版、関連文献 | “Representations of integers as the sum of k terms”, “independence of solution sets”, “thin subbases”, “Sidon sequences sqrt x/log x” | 対数個の表現を持つ確率基底、極小部分基底、古典的な Sidon 密度上界を確認した。 |

## 問題に近い数論の結果

- **同じ無限削除の量化。** Deschamps–Grekos (2004) の定理は、位数 $h\ge2$ の加法基底からある無限部分集合を除き、残りの位数を $h^2+h$ 以下にできるというもの。本文の定義、定理、証明、Question 1 を開いた。$h=3$ での上界は12である。[原論文](https://emis.de/ft/52948)
- **位数2。** Lee の固定コミットで infinite_deletion_of_two_basis の仮定が任意の2基底、結論が同じ無限集合の削除後の3基底性であることをソースで照合した。今回 Lean ビルドはしていない。以前の材料は2026年7月にも別の公開実装があると記録しており、初出の帰属は定めない。問題の定義も現行の Lean 原文で照合した。[Lee のソース](https://raw.githubusercontent.com/BruceLoveLee000/erdos-lean-proofs/10a88193254999351c81476a304e673291ce1e76/ErdosProofs/Erdos881/K2.lean)・[問題の定義](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/881.lean)
- **薄い極小基底は既知。** Nathanson (1988) の定理1は、二進の非零桁の位置を $h$ 個の剰余類に分ける薄い強極小 $h$ 基底を与える。$h=3$ なら $A(x)=O(x^{1/3})$ だけで $d(2A)=0$ が出る。この集合では固定した下位桁を出し入れできるので、一定の正の差が無限回現れる。単に「極小3基底で $d(2A)=0$」という存在主張は既知の系である。定理の本文を開いた。[原論文](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1988-66.pdf)
- **間隔も大きい薄基底。** Nathanson の *Cassels Bases* 定理9は、各 $h\ge3$ に対して、位数 $h$ の基底で $\liminf (a_{k+1}-a_k)/a_k^{(h-1)/h}\ge 2^{-(3h-1)}$ となるものを構成する。原文の定理と証明を開いた。$h=3$ で各区間 $[x,2x]$ の点は $O(x^{1/3})$ 個。幾何級数を足し、固定尾部について極小化すれば、間隔発散かつ $d(2A)=0$ も従う。ここまでの存在は4項削除の結論を必要としない。[証明を掲載した原文](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2010-138.pdf)
- **表現数と極小化。** Erdős–Tetali (1990) 定理1は各固定 $k\ge2$ で、相異なる $k$ 項による無順序表現数が全十分大きい $n$ で $\Theta(\log n)$ の基底の存在を与える。本文で「相異なる」と確率模型を確認した。Erdős–Nathanson–Tetali (1995) の定理1は、重複可の $r_k(n)\to\infty$、1加数を含む表現数の一様有界性、異なる二目標に出現する加数集合の共通部分の一様有界性から通常極小および $\aleph_0$ 極小な $k$ 部分基底を与える。定理3は確率基底でこれらを実現する。削除後の項数が4という今回の結論とは量化が違う。後者はミラーの403の後、著者版で定理1–3を開いた。[1990年原論文](https://tetali.math.gatech.edu/PUBLIS/et.pdf)・[1995年原論文](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1995-84.pdf)
- **今回の零密度例に使う原典。** Pilatte は特定の混合基数の確率模型で Sidon 3基底を構成した。arXiv の v3 と掲載版の定義3.2–3.3、補題3.1、3.4、4.1、定理5.4を開き、定数 $c=0.35$、偶数次数のモニック既約多項式、交互の基数、最上位係数、Sidon 性、確率1の3項被覆を照合した。今回の三項表現数の**上界**はこの構成からの計算である。原論文の被覆失敗確率の評価に現れる指数 $3c-1$ を表現数の一様上界として使っていない。[掲載版](https://doi.org/10.1112/S0010437X24007140)・[著者版 PDF](https://arxiv.org/pdf/2303.09659)
- **近接する別結果。** Cilleruelo 定理1.2は二項和が重複可で高々2通りの3基底の存在。Chen–Yang (2026) 定理1は $h\ge3,\ 0<\alpha<1/h$ に対し基底 $A$ 自身の自然密度が $\alpha$ の通常極小 $h$ 基底の存在。いずれも定理の本文を開いた。これらから $2A$ の型による判定を引用していない。[Cilleruelo](https://arxiv.org/pdf/1304.5351)・[Chen–Yang](https://arxiv.org/pdf/2609.08706)
- **Sidon の小密度部分列。** 無限 Sidon 集合で $\liminf A(x)/\sqrt{x}=0$ は Erdős–Turán の原文214頁にあり、より強い $\liminf A(x)/\sqrt{x/\log x}<\infty$ も Erdős–Freud の原論文冒頭に明記されている。今回この部分は定数つきで再証明し、窓長の限界に使う。[Erdős–Turán](https://old.renyi.hu/~p_erdos/1944-02.pdf)・[Erdős–Freud](https://combinatorica.hu/~p_erdos/1984-10.pdf)

もう一つ近い結果として、Wei Niu の定理1.1の本文も開いた。各 $0<\eta<0.0527$ に対し、全十分大きい $m$ に $\min(s_1,s_2,s_3)\le m^{1-\eta}$ を満たす三項表現を持つ Sidon 集合の存在を述べている。ここでは各目標につき少なくとも一つの表現に小さい項がある。今回必要とする量は、一つの目標の**全**三項表現数の上界である。[原論文](https://arxiv.org/pdf/2607.11351)

Pilatte の補題5.3の証明末尾では、ラベルを共有しない三つ組の族を取り、各組の成功確率の和を $m^{3c-1-o(1)}$ 以上にしている。各ラベルをさらに確率 $1/2$ で独立に残しても、組ごとの成功確率は少なくとも $1/8$ 倍で独立性を保つ。同じ指数型上界の尾和から、確率1で間引き後も3基底となる。これは原証明の直接の系である。任意に指定した3部分基底、特にこれ以上無限削除しては3基底を保てないものには、この再抽選の議論を適用できない。[原文、補題5.3末尾](https://arxiv.org/pdf/2303.09659)

## 情報理論の入力

有限確率分布で $H(P)=-\sum p\log p$、同時分布で $H(X,Y)=H(X)+H(Y\mid X)$ および $H(Y\mid X)\le H(Y)$。Shannon の原文 §6 で定義・性質を照合した。Csiszár の *The Method of Types* では型を記号の経験分布とする記述を確認した。今回の重なる窓の数え上げでは独立標本の型確率定理を使わない。[Shannon](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)・[Csiszár](https://iest2.ie.cuhk.edu.hk/~whyeung/post/manuscript/06_SAEP/method%20of%20types.pdf)

有限アルファベットの二分布 $P,Q$ で、公平ラベルの情報量は自然対数単位で $H((P+Q)/2)-(H(P)+H(Q))/2$。これを $\log2$ で割った値は $\tfrac12\sum|P-Q|$ 以下である。Lin 定理3、式 (3.2)、(3.4)、(3.7) を原文で開いた。原文は底2で $L=2\,\mathrm{JS}$、$V=\sum|P-Q|$。この比較そのものは既知である。[Lin](https://www.cise.ufl.edu/~anand/sp06/jensen-shannon.pdf)

## 未照合の範囲

Svyable の No 主張は、今回も著者の共有先がエラーページとなり、最終版本文は**未照合**。受領材料には採録された補題への有限反例がある。この確認状況で当該原稿を位数3の反例に使うことはできない。今回の肯定的な部分結果にこの原稿への依存はない。[共有先](https://www.overleaf.com/read/dckvqtggbjzn)・受領材料の具体的な検算

Strassen の一般の結合定理は配布元の本文を照合できなかった。上方閉集合の確率差について必要な向きは、実際の結合における事象の包含から証明した。逆向きの結合存在定理を仮定する箇所はない。

後半で得た $t-R_q\subseteq3R_q$ による絞り込み、同じ剰余に2個の保存元を置く3点窓の構成、一次モーメントによる指数 $19/40$ は、この個別の式を得る前に外部閲覧を終えた。これらの優先権の個別検索はしていない。各主張の証明は今回のフォルダに収録した。[証明 §§5–8](PROOF.md)
