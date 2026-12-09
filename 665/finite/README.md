# Two finite checks for the Erdős–Larson problem

For a nontrivial pairwise balanced design on $v$ points, let $b(v)$ be the largest possible minimum block size. Erdős and Larson ask whether $\sqrt v-b(v)$ has an absolute upper bound. Two calculations below reproduce known approaches. They leave the question of a bounded deficit open. [Problem 665](https://www.erdosproblems.com/665) · [Erdős and Larson, 1982](https://users.renyi.hu/~p_erdos/1982-13.pdf)

## Neighbouring orders excluded by Bruck–Ryser

A projective plane of order $k\equiv1,2\pmod4$ requires $k$ to be a sum of two squares. This fails whenever a prime congruent to three modulo four divides $k$ to an odd exponent. The program checks the factorization test against a direct integer-square enumeration for $1\le k<5000$. [Bruck and Ryser](https://doi.org/10.4153/CJM-1949-009-2) · [Reproduction code](br_pairs.py)

Among orders $2\le k<1000$, the criterion excludes 266 orders (97 congruent to one and 169 congruent to two modulo four). There are 61 starting orders for consecutive excluded pairs with both members below 1000. Each start is one modulo four. Three consecutive orders cannot all be excluded by this criterion. The corresponding pair counts below 10,000, 100,000 and 1,000,000 are 832, 9,904 and 110,860.

In particular, $k\equiv741\pmod{1764}$ has $3\mid k$ but $9\nmid k$, and $7\mid(k+1)$ but $49\nmid(k+1)$. Both orders are excluded. A December 1 public research note already combines this progression with a projective-plane embedding argument. For sufficiently large such $k$ it obtains $b(k^2-\lfloor\sqrt k\rfloor)\le k-4$, ruling out a universal deficit constant below four. We credit that argument to the earlier note. The program checks the arithmetic component. The exact constants of the Shrikhande–Singhi embedding theorem were not independently verified here. [Dated prior claim](https://github.com/1337isnot1337/solved-conjectures/issues/1205#issuecomment-7325952171) · [Written argument](https://github.com/1337isnot1337/solved-conjectures/blob/ac74a441dfda6d21f1d76a10ac512b667cf9ace1/research/erdos-665-erdos-larson/below-squares.md) · [Shrikhande and Singhi](https://doi.org/10.1007/BF02579251)

## Restricting a conic and a pencil of lines

In $\mathrm{PG}(2,q)$ for an odd prime $q$, fix the conic $y^2=xz$ and a point $O$ outside it. Delete $O$, the remaining points on $r$ lines through $O$ disjoint from the conic, and $s<q$ conic points. The number of surviving points is $v=q^2+q-rq-s$. A surviving line through $O$ loses at most three points. A line avoiding $O$ loses at most $r+2$. The possible lengths fall in two sets of three consecutive integers. After dropping traces below size two, every pair of retained points belongs to its unique line. This gives minimum block size at least $v/q-3$. For sufficiently large $v$, taking a prime $q\ge\sqrt v$ within $O(v^{0.2625})$ of $\sqrt v$ leaves enough exterior lines for this deletion. It yields the known-method estimate $\sqrt v-b(v)=O(v^{0.2625})$ by substitution of the short-interval exponent $0.525$. [Erdős–Larson construction, Theorem 1](https://users.renyi.hu/~p_erdos/1982-13.pdf) · [Baker, Harman and Pintz](https://doi.org/10.1112/plms/83.3.532)

The program chooses $O$ maximizing the number of available exterior lines, and uses a fixed order for the lines and the conic points. It checks every permitted pair of prefix lengths $(r,s)$ for these choices. It enumerates all ambient pairs, checks the retained pair count, the minimum block-size inequality and the six-size bound by integer arithmetic.

| Prime order | Exterior lines through chosen point | Tested pairs of lengths | Most distinct block sizes |
|---:|---:|---:|---:|
| 5 | 3 | 20 | 4 |
| 7 | 4 | 35 | 6 |
| 11 | 6 | 77 | 6 |
| 13 | 7 | 104 | 6 |
| 17 | 9 | 170 | 6 |
| 19 | 10 | 209 | 6 |
| 23 | 12 | 299 | 6 |

From this directory run `python3 -B br_pairs.py` and `python3 -B conic.py` with assertions enabled. The first prints the list of all 61 starting orders. The second checks 914 configurations in total. An independent Claude calculation verified the 61 pairs. Both programs were rerun for publication. The original audit assigned no A/B/C grade. No separate ChatGPT or Lean verification is recorded for these checks. [Arithmetic program](br_pairs.py) · [Geometric program](conic.py)
