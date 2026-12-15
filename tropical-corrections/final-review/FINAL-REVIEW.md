# Final adversarial review

**Rank sequences and tropical corrections to the Hepp bound**  
Reviewed 14 December 2026 · Manuscript source `233ef730f289e34ce0a6df3127c7a5de430fd8bd` · 14 pages

**Recommendation.** Suitable for Hexagon after a small wording correction to (2.3). No revision of the main theorem, the coefficient or the argument in Section 5 appears necessary. The existing archive was left unchanged. The [alternative proof of Lemma 4.1](alternative-proof.pdf) avoids continuation altogether.

This is a new derivation and computational review by the same AI system that prepared the draft. It has no independent human, second-model or proof-assistant certification. This review addresses the mathematics. It does not repeat the earlier priority search or reprove the separate physical period inequality.

## 1. Section 5 under adversarial reading

**Can a disconnected integral be assigned zero?** An ordinary integral over the relative scale would diverge for all exponents. The relevant object is the finite sum of separately continued sector integrals (5.1). Within a single order one may take $b,u_1,\ldots,u_5$ as coordinates on the homogeneity hyperplane. Indeed $a_{\sigma(j)}=b d_j-u_j+u_{j-1}$ with $u_0=u_6=0$. Thus the sector initially converges on an open cone intersecting every neighborhood of zero. On a small ball only the explicit inactive-gap factors in (5.1) can have poles. Each mixed difference supplies the required factor of each remaining variable.

For fixed internal orders on two components one may instead prescribe $b$, the internal proper-prefix exponents in both components, and $v$ from line 359. The two totals are $br(E_1)+v$ and $br(E_2)-v$. These data recover every edge exponent as above, with the last edge of each part fixed by its total. Take the internal exponents positive and choose either sign for $v$. The two relative-scale regions are unions of shuffle sectors. On their respective convergence cones their sums equal the **same** product of internal integrals times $1/v$ or $-1/v$. Clearing the finitely many denominators gives identities of holomorphic germs on a common ball. They can now be added. No common domain of convergence of the two regions is being assumed. Applying this argument to each pair of internal orders proves the asserted zero.

**Is the special two-parameter substitution legitimate?** Yes. Every potential denominator $u_j$ restricts to
\[
 b\left(r(U_j)-qj/6\right)-\tau\sum_{i\in U_j} z_i .
\]
The last sum is $j$ or $j-6$, nonzero for $1\le j\le5$. Thus no denominator vanishes identically under restriction. For small fixed nonzero $\tau$, differentiation at $b=0$ is ordinary differentiation. The gamma factors after compression likewise involve only nonempty proper subset sums there, apart from the displayed reciprocal gamma at zero. A test with a direction having zero partial sums would break this particular justification.

**Does the pole cancellation apply to weighted sectors?** The signed rank vector vanishes by a transposition chosen separately for each order. This does not alone cancel a function of the underlying ordered polynomials. For a proper active pattern, each block has at most five elements. Split words at the cuts. The signed tensor of block word counts is zero, so the signed multiplicity of each tuple of unordered isomorphism types is zero by Lemma 2.1. Conditional on any internal orders, the exceptional exponent occupies each of the six positions with probability $1/6$. The average therefore depends only on positions, the ordered minor data and the concatenated heights. Summing over all internal orders gives a function of the tuple. This works even when several cuts are present. **Removing the exponent average would require another argument.**

The sole remaining integral has five active gaps and is jointly holomorphic in $(b,\tau)$ near zero. Any fixed number of parameter derivatives is integrable by the mixed-difference bound with a small loss in the powers of the gaps. The term from differentiating the measure vanishes because $D_I(0;t)=0$ identically. This gives exactly (5.2) and explains why there is no regularization ambiguity in the derivative.

**Do the beta calculations continue from actual integrals?** A compressed path with $u=xy/(x+y)$ and $v=x/(x+y)$ has $x=u/(1-v)$ and $y=u/v$. The two resulting beta parameters are $b-a_j,b-a_i$. Their sum is $2b-a_i-a_j$, and the new exponent is $a_i+a_j-b$. In the three-side case the compressed exponents can be chosen positive with side sums $2b/3$. Each inverse subdivision then gives two exponents strictly between zero and $b$. Parallel Dirichlet parameters and inverted triangle parameters are positive. These are open inequalities on the full homogeneity hyperplane. The identity therefore holds on a nonempty set before it is continued and restricted to the special direction. The two-side case already splits as a direct sum at the common vertex, even if either link was subdivided.

**Can lower zeta terms reenter through the pole?** At fixed $\tau\ne0$ exactly one factor $1/\Gamma(b)$ has a simple zero. The three triangle ratios give three minus signs, each split edge gives another one, and (5.2) changes the sign once. The common gamma product has leading term $-1/(5\tau^6)$ and is independent of the placement. Holomorphy of the signed derivative forces the remaining signed average to vanish through degree five. A separate exact calculation in [faces.py](faces.py) gives zero signed cubic and quintic power sums and reproduces all 16 entries of Table 1. The four signed totals are each 2160. The coefficient is
\[
 (-1)^l(2160/6)(-1/5)(2/9)\zeta(3)^2
 =-16(-1)^l\zeta(3)^2 .
\]

## 2. Independent route to the same constant

The [three-page derivation](alternative-proof.pdf) starts with the signed symmetrized log on projective log space. It decays exponentially because all proper faces cancel. A derivative in every leaf variable annihilates disconnected terms pointwise. Each binary series or parallel combination then reduces by an ordinary beta integral with parameters close to **one**. Integration by parts in the five-dimensional quotient transfers all six derivatives, including the derivative in the pinned direction. A balanced direction with three $+1$ and three $-1$ entries yields the signed second-moment total 160 over twenty placements. Thus the independent multiplier is $-2(160/20)=-16$ before the subdivision signs.

This method allows vanishing partial sums, which the manuscript's chosen regulator deliberately avoids. It shares the tree-polynomial identities and the elementary expansion of log gamma. It uses no assignment of a meromorphic value to a disconnected integral. The exact tree enumeration in [faces.py](faces.py) checks cancellation of the greedy term and both log factors at each coordinate face without inverting the binary rank matrix. Each type pair uses all six gluings and all 720 orders.

## 3. Rest of the proof

- **Sections 1 and 2.** The sector exponent is $(m-j)-\lambda(h-r(U_j))=\omega_j$. The mixed derivative bound and the explicit Cauchy majorant are valid, including the empty active set. The removal of extreme loop and coloop counts is triangular in the coordinatewise order. In the rank-two core the three five-element class-count rows have determinant 5. One must recover joint tuple counts, as the proof does. At cost six only a single six-element block remains outside this inversion.
- **Section 3.** One-gap exchange requires replacing the inner height before taking the signed bit difference. The telescope gives $m-h$. The Dirichlet cubic gives $8=45/4-6(13/24)$, and the score totals for three, two and one choices are $78,36,0$. At rank one the entire gamma quotient gives the stated normalization independently.
- **Section 4.** A proper two-terminal partition before or after the block fixes a common transposition. A two-edge half admits an end swap after summing internal orders. Any extra loop or coloop in a three-edge half still permits this cancellation. In the surviving cases the two half-prefixes are discrete and the half-suffixes start at the indiscrete partition. The joint height after the block is reduced by four, giving the individual shifts of two. The shuffle factors include both exterior boundary gaps when present. The local sum already includes every internal order. The conversion from parity sum to difference contributes $1/3$, and the derivative of $Q^{-2s}$ contributes $-2$. There is no additional factorial.
- **Sections 6 and 7.** The minimum heights are $3,2,1$ for one, two, three terminal components. In particular the case of two intermediate partitions meeting on the same pair is covered. The independent terminal count below gives the same signed weights. The original cubic check reproduced the 40 deletion outputs, including both different four-edge counts within each pair for deletion of vertex 1. Agreement through degree three has no implication here for equality at one.

### An independent exterior count

[terminals.py](terminals.py) generates the half graph from six cyclic orbits and uses breadth-first search on each subset. For each interval $[U,U\cup V]$ of length three with discrete start and indiscrete end, let $m_i,n_i$ count the singleton and doubleton subsets of $V$ which, added to $U$, connect exactly the two terminals other than $i$. Define $D(w)=\det[\mathbf 1,m,w]$ with columns in terminal order. The two signed indicators are
\[
 d=D(m^2)/2,\qquad s=D(n)-d ,
\]
with the square taken entrywise. Indeed the ordered doubled link gives $m=(2,0,1),n=(1,0,0)$ and the subdivided link gives $m=(0,0,1),n=(1,0,2)$. Any other three-edge shape in the classification has an odd symmetry on the terminal partitions, so both determinants vanish. This test uses only the eight terminal partitions of an interval. It never locates the contracted paths.

All 2,690,104 eligible intervals were visited. The four unsigned counts and rational masses agree with Section 6. They give $A_D=23395/9$, $A_S=28021/9$, and $A_D-A_S=-514$. It follows that the coefficient in the **difference of $J$** is
\[
 \frac{-2}{3}(-16)\,514^2\zeta(3)^2=\frac{8454272}{3}\zeta(3)^2.
\]
The corresponding difference of $J/H$ has an additional divisor equal to the common Hepp bound.

## 4. Editorial recommendations

1. **Section 2, line 131, immediately before (2.3).** Replace “begins at order” with “vanishes to order at least”. The proof establishes a lower bound. In a tetrahedron, for instance, every initial pair is independent. A single active first gap gives $Q=1$, hence a term identically zero despite cost two. All later uses require only the lower bound.
2. **Section 5, after line 344.** For a reader concerned about restricting a meromorphic identity, add “On this plane the coefficient of $\tau$ in any proper-prefix denominator is either $-j$ or $6-j$, so no polar hyperplane contains the plane.” This makes an existing implication explicit.
3. **Section 5, line 359.** Optionally specify that the two shuffle identities are continued as germs on the full parameter hyperplane separately, before their sum is taken. This is already the argument as written.

The original proof can stand. If avoiding meromorphic regularization is a priority, the alternative proof can replace Section 5 after editorial integration. There is no need to include both to establish the result.

## Reproducibility

Run `python3 faces.py` and `python3 terminals.py` with assertions enabled. Compare with [faces.txt](faces.txt) and [terminals.txt](terminals.txt). These additional checks use only the standard library. The five existing scripts, including the optional five-dimensional quadrature, were separately rerun and their outputs matched the archived references byte for byte.

Reviewed manuscript SHA-256 `d5cf6b4c34fa1845b44c366b9c3b93009766518d39e467f5b46591d9a5e78a42`  
Reviewed upload ZIP SHA-256 `5e96cff8715a1504c399a23eef3d334f72848bb1257d01efd9a83e7103d024a0`
