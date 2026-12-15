# Feynman periods

This repository studies when Feynman integrals satisfy algebraic relations, which graph invariants can detect equal periods, and which combinations of integrals survive in physical observables.

## Rank sequences and tropical corrections

**[Rank sequences and tropical corrections to the Hepp bound](tropical-corrections/tropical.pdf)**

Christopher D. Long · Submitted to Hexagon · 15 December 2026 UTC · `2612.02241v1` (under review) · [Submission record](tropical-corrections/submission.md)

[Results and reproducibility](tropical-corrections/) · [Source](tropical-corrections/tropical.tex) · [Final review](tropical-corrections/final-review/FINAL-REVIEW.md) · [Prior work](tropical-corrections/LITERATURE.md)

How much of a graph integral can be recovered from the ranks of successive edge sets? For binary matroids satisfying the strict convergence inequalities, the distribution of rank sequences determines the Taylor coefficients through degree five at the tropical limit. **Degree five is sharp even for graphs.** For our 18-loop pair, the two functions first differ at degree six,

$$
J_+(s)-J_-(s)=\frac{8454272}{3}\zeta(3)^2s^6+O(s^7).
$$

Section 5 and Appendix A evaluate the same six-edge integral by two methods. The appendix uses only absolutely convergent integrals. The sign near zero and the [period inequality at one](hepp-bound/hepp-bound.pdf) have separate proofs.

The manuscript is primarily AI-generated. The contributor reports that no part has been checked and understood by a human.

## Sparse reconstruction

**[Sparse reconstruction of Laurent polynomial periods and Mellin integrals](sparse-reconstruction/sparse.pdf)**

Christopher D. Long · Submitted to Hexagon · 15 December 2026 UTC · `2612.02228v1` (under review) · [Submission record](sparse-reconstruction/submission.md)

[Results and reproducibility](sparse-reconstruction/) · [Source](sparse-reconstruction/sparse.tex) · [Mathematical review](sparse-reconstruction/REVIEW.md) · [Uniform crossings supplement](sparse-reconstruction/uniform-crossings.md)

If two finite-range lattice walks have the same **positive** return probability at infinitely many common times, their return probabilities agree at every time. For graphs satisfying the strict rank inequalities in Section 7, any infinite subsequence of the Martin sequence with known indices determines the full Mellin family, the Feynman period and the Hepp bound. Whether a single period determines the sequence remains open here.

The manuscript is primarily AI-generated. The contributor reports that no part has been checked and understood by a human.

## Hepp bounds and graph periods

**[An irreducible counterexample to the Hepp-bound conjecture](hepp-bound/hepp-bound.pdf)**

Christopher D. Long · Published on Hexagon · 14 December 2026 · [2612.01992v1](https://hexagonmath.org/2612.01992v1) · [Publication record](hepp-bound/submission.md)

[Source](hepp-bound/hepp-bound.tex) · [Reproduce the calculations](hepp-bound/) · [Mathematical review](hepp-bound/REVIEW.md) · [Prior work](hepp-bound/PRIORITY.md)

The manuscript is primarily AI-generated. The contributor reports that no part has been checked and understood by a human.

Does equality of Hepp bounds force equality of Feynman periods? The paper gives two irreducible 18-loop completions in four-dimensional $\phi^4$ theory with identical bounds and ordinary Martin polynomials. It proves a strict inequality between their periods by writing the difference as a squared norm and showing that two Mellin coefficients differ. For all 24 labeled gluings of the same block, the parity of the gluing permutation determines which of two periods occurs. The squared extended graph permanent modulo 7 also distinguishes these two period classes.

The reverse implication in [Panzer’s Conjecture 1.2](https://ems.press/content/serial-article-files/39461#page=4) remains open here. The paper also examines [Baraiya’s three 13-loop pairs](https://doi.org/10.5281/zenodo.24560046) and gives a separate 107-loop comparison conditional on an arithmetic hypothesis.

Separate [follow-up notes](hepp-bound/followup/) give an argument recovering the Mellin family, the period and the Hepp bound from the entire Martin sequence. They also explain the five-twist case. Exact [eight-loop calculations](hepp-bound/followup/tropical.md) verify agreement through cubic order at the tropical limit for two conjectured pairs. Both period equalities remain open here.

**[Research priorities and proposed papers](hepp-bound/followup/research.md)**

The next goal after sparse reconstruction is a finite certificate for comparing Martin sequences, starting with the eight-loop pairs. The [tropical corrections paper](tropical-corrections/) raises a second question about which statistics of six-element minors suffice in general. The [arithmetic obstruction at 3](hepp-bound/followup/diagonal.md) concerns a polynomial model. The notes distinguish the proofs and exact computations from the open graph questions.

## Equal-mass sunrise

**[The Arithmetic of the Equal-Mass Sunrise Feynman Integral](sunrise/sunrise.pdf)**

Christopher D. Long · Submitted to Hexagon on 14 December 2026 · `2612.01948` · [Submission details](sunrise/submission.md)

The paper proves real non-splitting on every smooth fiber and determines the ideal of polynomial relations among all derivatives at smooth algebraic parameters. The numerical argument applies OpenAI’s Theorem 7.6(ii) at a point. See the [paper and checks](sunrise/README.md) and the [final review](sunrise/final-audit.md).

## Related work

* The [fixed-point comparison audit](sunrise/comparison-audit.pdf) checks the rank argument in Theorem 7.6(ii) and derives the ordinary period implication needed for the sunrise under explicit measurement hypotheses.
* The [arithmetic availability audit](sunrise/availability-audit.pdf) derives sufficient error margins for those measurements and checks the simultaneous selection argument at a fixed point.
* The [adelic comparison audit](sunrise/adelic-audit.pdf) checks the proof of Theorem A.1, reduces the modular plane input to four-point tensor comparisons and gives a direct proof for the parity codes used in the shared-bit estimate.
* [Gravitational scattering](gravity/README.md) records the fifth post-Minkowskian problem and the cancellation test for observables.

## Questions recovered from the physics survey

1. At algebraic kinematics, which numerical relations between convergent graph integrals follow from the period comparison? Identify the relative cohomology and the framed classes for each amplitude. Compute the stabilizer of the selected coordinates before using any dimension bound.
2. For varying kinematics, how large is the image of monodromy on these coordinates after adjoining fixed periods? For the sunrise and higher loops, test which mixed extensions survive by computing Lie brackets and their action on the chosen classes.
3. For several graph geometries, determine their common quotients and the effect on joint independence. Test completeness of numerical cosmic Galois relations. Specify the field of constants in each statement.

The general period and projection arguments live in [relative-schanuel](https://github.com/long-mathematics/relative-schanuel). At an algebraic point an ordinary graph period already lies in the field of ordinary periods. A relative bound over that field alone contributes no absolute transcendence degree.

The fixed Bessel moment matrices belong to [bessel-moments](https://github.com/long-mathematics/bessel-moments). Questions about which scalar graph periods occur as coaction factors belong to [cosmic-galois-coaction](https://github.com/long-mathematics/cosmic-galois-coaction).
