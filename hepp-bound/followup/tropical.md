# Two eight-loop tests and the first corrections to the Hepp bound

The [full paper](../../tropical-corrections/) extends this preliminary calculation. It resolves the question of sharpness left at the end of this note and gives an explicit local remainder estimate.

For the [Mellin family](README.md) put $J(s)=s^{m-1}I(s)$. Equivalently the interpolated period with denominator $(\sum_T x_{\bar T}^{\beta})^{2/\beta}$ is $J(1/\beta)$ by changing variables. In particular $J(0)=H$ by continuity, and $J(1)=P$.

[Chakraborty et al., equation (8.20)](https://arxiv.org/pdf/2604.25739v2#page=27) list two conjectural eight-loop period equalities. We get the following exact agreement **through cubic order at zero**.

$$
J(s)/H=1-h\zeta(2)s^2+C_3\zeta(3)s^3+O(s^4).
$$

| Completions | Common $H$ | Common $C_3$ | Number of cyclic four-edge subsets after deleting vertex 1 |
| --- | ---: | ---: | ---: |
| $P_{8,30},P_{8,36}$ | $1724488/3$ | $1928220/215561$ | 36 and 46 |
| $P_{8,31},P_{8,35}$ | $536760$ | $39272/4473$ | 28 and 34 |

Here “cyclic” means containing a cycle. Such counts are determined by rank sequences since each subset occurs equally often as a prefix. Thus the agreement of the cubic terms for these deletions goes beyond identical rank counts. This calculation leaves both equalities at $s=1$ undecided.

The labels follow the graph lists in [Panzer and Schnetz, ancillary file `Periods`](https://arxiv.org/abs/1603.04289v2). The script [eight.py](eight.py) tests all ten vertex deletions of each completion and includes a tetrahedron control. Run `python3 eight.py` and `python3 local.py` here with Python 3.10 or later. The [reference output](checked.txt) records the separate terms. These are supplementary calculations, outside the original preprint.

## Active gaps

Use the ordered sectors and $Q_\sigma$ of the [reconstruction note](README.md). Divide the sector contribution to $J$ by $w_\sigma=\prod_j\omega_j^{-1}$. For $s>0$ this is the expectation of $Q_\sigma^{-2s}$ under independent densities $s\omega_j t_j^{s\omega_j-1}$ on $(0,1)$. For a subset $A$ of gaps let $Q_A$ set all other variables to zero. The inclusion-exclusion term for $A$ is

$$
s^{|A|}\prod_{j\in A}\omega_j
\int_{[0,1]^A}\prod_{j\in A}t_j^{s\omega_j}
\sum_{B\subseteq A}(-1)^{|A|-|B|}Q_B^{-2s}
\prod_{j\in A}\frac{dt_j}{t_j}.
$$

The empty term is one. For nonempty $A$ the sum is bounded by $C|s|\prod_{j\in A}t_j$ near $s=0$, by integrating the mixed derivative on the coordinate box. That derivative vanishes at $s=0$ and is uniformly analytic in $s$ on the compact cube. Hence the terms are analytic near zero and start at order $|A|+1$ or later.

At an inactive gap, contributing trees have maximal possible prefix rank. Consecutive blocks of edges between such cuts therefore choose bases independently in the successive restriction/contraction minors. In detail, for a block $B$ after prefix $S$, the rank function is $r(S\cup U)-r(S)$ on $U\subseteq B$. Choosing one basis per block yields a global basis by induction, and the exponents inside a block only use that minor. Thus $Q_A$ factors across runs of active gaps. Inclusion-exclusion factors too, so $c$ runs first contribute at order at least $|A|+c$.

## Local integrals

One active gap has polynomial 1 or $1+t$, the latter exactly for the two-element rank-one minor with both singletons independent. Write $E_j=1$ in the latter case and zero otherwise. With $L(u)=\log(1+e^{-u})$ the constants are

$$
\int_0^\infty L=\zeta(2)/2,\qquad
\int_0^\infty uL=3\zeta(3)/4,\qquad
\int_0^\infty L^2=\zeta(3)/4 .
$$

The first two follow by the alternating logarithm series. For the third use the beta integral
$s\int_0^1 t^{s-1}(1+t)^{-2s}dt=\Gamma(1+s)^2/\Gamma(1+2s)$
and compare cubic terms after $t=e^{-u}$. The cubic term on the right is $2\zeta(3)$, and on the left it is $2\int(uL+L^2)$.

Two adjacent gaps require the connected logarithm $\log Q_{12}-\log Q_1-\log Q_2$. Let $b_j$ be its integral with respect to $dt_1dt_2/(t_1t_2)$ divided by $\zeta(3)$. In a three-element block of rank one, bases are the nonloops. A block of rank two is described by the omitted element, with reversed order by duality. The possibilities are

* $b_j=3/4$ for exactly two choices in the first and last positions, from $\log(1+t_1t_2)$.
* $b_j=13/24$ for three choices, from $\log(1+t_1+t_1t_2)-\log(1+t_1)$ or its reversal.
* All other cases give zero.

To see the second value, split the three-variable Dirichlet integral with all parameters $s$ into six equal sectors. On the ordered sector use projective coordinates $(1,t_1,t_1t_2)$. The normalized identity is

$$
2s^2\int_0^1\int_0^1 t_1^{2s-1}t_2^{s-1}
(1+t_1+t_1t_2)^{-3s}\,dt_1dt_2
=\frac{\Gamma(1+s)^3}{\Gamma(1+3s)}.
$$

In units of $\zeta(3)$ the cubic term is $8$. The one-gap contribution is $3\cdot 2^2\cdot 3/4+(9/2)\cdot 2\cdot 1/4=45/4$. The two-gap contribution is $-6b_j$, giving the stated value. Both gamma expansions follow from the Euler product for $\Gamma(1+s)$.

## Exact computation from rank words

Expanding the one-gap factor and adding the connected terms gives

$$
H C_3=\sum_\sigma w_\sigma
\left[\sum_j E_j\omega_j(3\omega_j+1)/2
-2\sum_j b_j\omega_j\omega_{j+1}\right].
$$

The quadratic coefficient in units of $-\zeta(2)$ is the weighted average of $\sum_j E_j\omega_j$. To evaluate both coefficients, let $d_j$ be the rank increment, so $\omega_j-\omega_{j-1}=2d_j-1$. Set $\omega_0=\omega_m=0$.

* In sums with factor $w_\sigma\omega_j$, replace $E_j$ by $d_j-d_{j+1}$. For the cubic pair term replace the additional height $\omega_j$ by $\omega_{j-1}+1$ **before** this substitution. Indeed this is its value when $E_j=1$. The canceled gap leaves the other weights unchanged under swapping those two edges. A forced basis choice gives opposite signs across the two orders, whereas two exchangeable elements always give word 10. Now $\sum_j\omega_j(d_j-d_{j+1})=\sum_j(2d_j-1)d_j=h$.
* In sums with factor $w_\sigma\omega_j\omega_{j+1}$ replace $24b_j$ by the word scores $100,110\mapsto13$, $010,101\mapsto-8$, $001,011\mapsto-5$, and zero otherwise. Both internal weights cancel. For rank one, the multiplicities of $100,010,001$ across the six orders are $(6,0,0),(4,2,0),(2,2,2)$ for three, two or one possible basis elements. The corresponding totals are $78,36,0$ as required. Reverse and complement for rank two.

The program extends a prefix by one edge, retaining weights by its last two rank increments and the three accumulated sums. In a transition $u$ is the preceding gap height. The height one step earlier is $u-1$ or $u+1$ according to the preceding bit. The scale at prefix size $j$ is the least common multiple through $\min(j,m-j)$, divisible by every possible positive height. The last step has unit weight. Removing all scales gives $H$. The ratios giving the other coefficients cancel those scales.

## Why rank-equivalent graphs agree through fifth order

Fix a run pattern and order the edges outside the nonsingleton blocks of that pattern, fixing the sets inside those blocks. In each block the vector counting rank words records all possible internal orders. The vector for simultaneous choices is a tensor product because the rank functions depend only on block sets and earlier sets. The singleton increments are fixed. For each fixed pattern, group the full rank words by singleton increments and total rank of each block. The block-word counts within each group are known from the full distribution.

For binary matroids on at most five elements of fixed size and rank, the word-count vectors of the isomorphism classes are linearly independent. The small finite verification in [local.py](local.py) represents every such matroid by a binary matrix $[I_r\mid A]$ after choosing a basis. It exhausts $A$, identifies rank tables under all permutations and eliminates rows exactly over the integers. The numbers of independent rows by increasing rank for sizes 1 through 5 are $(1,1),(1,2,1),(1,3,3,1),(1,4,6,4,1),(1,5,10,10,5,1)$.

Tensor products of those independent vectors are independent. Thus the distribution recovers how often each tuple of local isomorphism classes occurs with those singleton increments. For each tuple the sum over all internal orders is determined, including every sector weight and every restricted polynomial. At order at most five the nonsingleton blocks together have $|A|+c\le5$ elements. Graphic matroids and their minors are binary. This proves $J_1(s)-J_2(s)=O(s^6)$ for identical full rank-word counts, in particular for the specified 18-loop deletions.

There is a limitation at six elements. Write $R_\lambda$ for the rank-word counts of a loopless rank-two binary matroid with parallel class sizes $\lambda$. The same script verifies

$$
R_{33}+R_{411}+R_{222}=R_{42}+2R_{321}.
$$

The corresponding products of basis counts have ratio $9\cdot9\cdot12/(8\cdot11^2)=243/242$. This is an obstruction to the linear reconstruction argument. It does not establish a nonzero integrated sixth-order difference for the 18-loop pair.

For the [18-loop example](../), the paper now establishes the nonzero integrated difference. In the notation of its Section 4, the coefficient is $(32/3)\zeta(3)^2(A_D-A_S)^2$ with $A_D-A_S=-514$. See [Sections 4–6 and Appendix A](../../tropical-corrections/tropical.pdf) and the [verification programs](../../tropical-corrections/).
