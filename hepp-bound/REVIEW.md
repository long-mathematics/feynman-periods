# Adversarial review of the Hepp-bound manuscript

14 December 2026 · review of the original 15-page manuscript with notes on this revision

**Finding.** I found no remaining gap in the 18-loop proof after the checks below. Its decisive step is the strict comparison of the two integrals. At 13 loops a strict comparison remains unproved. The 107-loop argument proves an implication under a stated hypothesis. This is an AI-assisted mathematical audit with independently implemented calculations. It provides neither external peer review nor formal proof verification.

## Which statement is at stake?

[Panzer, Conjecture 1.2, p. 34](https://ems.press/content/serial-article-files/39461#page=4) asserts an equivalence for primitive logarithmically divergent graphs of maximum degree four in dimension four. The manuscript addresses the implication from equal Hepp bounds to equal periods. The opposite implication remains open here. The use of irreducible completions strengthens the result. It is not required by the published statement.

## Attacks on the 18-loop argument

**A hidden product decomposition.** The vertex and edge cut conditions are different. The block calculation minimizes edge boundaries over internal subsets and terminal choices. The separate connectivity argument uses an internal Hamiltonian cycle in one copy and the exterior neighbor bound in the other. Three deleted vertices cannot separate the graph. The four terminals do separate it. The program also tests the two complete graphs directly.

**A rotation that fails at some prefix.** One fixed rotation per order suffices. In the second block the three shared labels have exactly one intermediate two-label component as edges enter. Its identity cannot change before all three merge. The label partitions therefore agree throughout the order after the prescribed rotation and swap. The paired orders have the same rank at every step. This proves equality of the multisets of rank sequences. It makes no claim of a single edge bijection preserving all subset ranks. The independent rational calculation gives \(11453861079557697988/1771875\) twice.

**A missing normalization or a merely nonnegative difference.** The position integral has seventeen free vertices, giving a factor \(2^{17}\) in the normalized radial measure. The two equal diagonal terms yield \(2^{16}\) times the squared norm of the difference. A square alone allows equality. The two transforms must agree on their initial half-plane if the functions agree almost everywhere. The discrepancy in their continuations excludes precisely that case.

**A pole hidden by angular collisions or an infinite sum.** Only kernels crossing a small gap are expanded. Restricting these gaps to a compact subinterval and using positivity bounds the remaining weight by an integrable majorant. Each expanded degree crosses at least one small gap, giving geometric decay after denominators are cleared. Thus the continuation admits termwise extraction of the coefficient. Orthogonality rules out simultaneous endpoint resonances with either of the next two labels at that end. This leaves only the seven interior labels. These analytic steps, especially the two-vertex exclusion and the summation over endpoint ranges, merit the closest external scrutiny.

**Incorrect endpoint signs.** A second count retains all four placements of the endpoint radii and reconstructs powers from each edge. It does not use the simplified endpoint table. Of 32 eligible internal orders, 24 cancel for each moving label. The eight survivors contribute \(13/144\) each for one label and \(14/144\) each for the other. The leading coefficients differ by \(1/18\) in absolute value. This number measures the difference between Mellin coefficients, not the size of the period gap.

**Overstating classification.** The ordinary Martin polynomial agrees, but duplicating edges changes the test. The second Martin invariant and \(c_2\) at 5 each classify all 24 labeled gluings of this block by parity. Neither statement gives a universal classifier or refutes the full Martin-sequence conjecture. The product construction with arbitrarily many different periods at one bound gives reducible examples beyond the first factor.

## The other two comparisons

**13 loops.** This is pair 3 of [Vishal Singh Baraiya's three published pairs](https://doi.org/10.5281/zenodo.24560046). See PRIORITY.md for a later check of all six graphs. The graph evidence comes from [Balduf's data](https://doi.org/10.5683/SP3/NLEDGH), with provenance in the supplement. Both exact checks give \(H=5237427787193/1944\). The first Martin values are 71544 and 71604. The residues at 3 are 1 and 0. Interpreting those differences as unequal real periods would require an additional implication such as [Panzer–Yeats, Conjecture 6.5](https://arxiv.org/pdf/2304.05299v2#page=44). The reported numerical uncertainty intervals overlap.

The graph switch and symmetry in Section 7 were checked on the edge lists. The auxiliary density has a logarithmically divergent four-vertex cluster. Each of the four weighted distance terms integrates to a finite period, so subtraction is valid. The resulting scalar product takes both signs. A nonzero integral still needs proof. In both graphs the unique four-vertex separator leaving no singleton component splits the remainder into sizes two and nine. The equal-block square argument cannot be applied directly.

**107 loops.** Edge and vertex recurrences reproduce all fourteen block bounds. Both completed chains passed six-unit flow checks on 22,999 disjoint edge pairs apiece. The squared product identity for the bounds is exact. For period separation the arithmetic hypothesis must concern the joint system, including the unknown graph factors. Extending a field can introduce square roots. The proof clears Tate denominators before propagating the relation, distinguishes complex-linear geometric conjugation from scalar conjugation, and fixes the Tate entry along the curve. Odd reflection gives an odd order at the midpoint, contradicting the even order of a nonzero square. The upstream [comparison theorem at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2792-L2862) has not been independently proved in this review.

## Follow-up checks

**Ordering in Appendix B.** In the source of [commit 86cfe69](https://github.com/long-mathematics/feynman-periods/blob/86cfe6955a9b34c1b6a0187e4e04676565472756/hepp-bound/hepp-bound.tex#L524-L535) the barred operator is on the left. Thus the product on the zeta piece is the square of the operator defined there, and its square is the fourth power. The reflection is about one half. This revision displays the intermediate product and uses Deligne and Pink for the splitting. The arithmetic assumption remains explicit.

**Circuit classification.** The supplementary program checks all 24 full ordinary Martin polynomials and the double coset sizes. The reported single-circuit counts are evaluations at 2 in the paper’s convention. Both polynomials vanish at 0. See [Panzer and Yeats, Definition 2.2](https://arxiv.org/pdf/2304.05299v2#page=12) for the variable shift and [their seven-loop twist example](https://arxiv.org/pdf/2304.05299v2#page=67) for the earlier failure of ordinary Martin polynomial invariance.

**Numerical scope.** [The paired experiment](NUMERICS.md) checks the predicted ordering only weakly. The proof of strictness still uses Sections 3–5, with the revised domination and recombination arguments.

### Additional checks

**Scope of Gemini’s review.** I reproduced the principal numerical outputs of the four supplied programs. They concern the earlier 15-page draft. A check modulo four primes alone needs a height bound to imply exact equality, and the extra vertex deletion in that check covered one graph at one prime. The accompanying C++ program instead uses arbitrary-precision arithmetic for deletions 0 and 4 on both graphs. Appendix B now gives the fourteen graph codes and surviving triangles. The period claim there still requires the stated hypothesis.

**Extended graph permanent.** For each of the eight completions in Section 7, coefficient extraction over the integers and direct summation over finite fields agreed at 3, 5 and 7. An alternative choice of deleted vertex and omitted row preserved the squares. The mod-7 result is a test of the third Martin invariant by the theorem of Panzer and Yeats. It adds a precise conflict with Crump’s conjecture at 13 loops, without deciding the period comparison. These checks and the AI-assisted review do not constitute independent human peer review.

## Release recommendation

Lead with the 18-loop theorem, credit the 13-loop observation and keep the 107-loop construction explicitly conditional. The finite checks passed, and a negative control deleting one edge in a temporary copy was rejected. The contributor reports that no part has been checked and understood by a human. A specialist review of Sections 4–5 remains advisable. No priority claim is needed.
