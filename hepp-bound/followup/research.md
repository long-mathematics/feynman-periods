# Research priorities after the Hepp counterexample

15 December 2026 · Working recommendations · [Published paper](https://hexagonmath.org/2612.01992v1) · [Follow-up arguments](README.md)

The goal is a combinatorial test for equality of primitive four-dimensional $\phi^4$ periods. The 18-loop example rules out the Hepp bound alone. The most useful replacement to study is the **entire Martin sequence**, with the explicit aim of finding a finite, verifiable certificate. The open reverse direction asks whether one real period determines that sequence.

## Paper recommendations

| Priority | Research direction | Contribution | Next step |
| --- | --- | --- | --- |
| 1 | [Sparse reconstruction of Laurent polynomial periods and Mellin integrals](../../sparse-reconstruction/) · Submitted to Hexagon | Sparse positive observations determine all return probabilities. The applications include Martin reconstruction and the five-twist. | Seek effective bounds and finite certificates for comparing graphs. |
| 2 | [Rank sequences and tropical corrections to the Hepp bound](../../tropical-corrections/) · Submitted to Hexagon | Rank-word determination through degree five is sharp even for graphs. A signed square gives the sixth coefficient for cyclic three-terminal self-gluings under the hypotheses of Section 4. | Classify the additional six-element minor statistics needed for arbitrary binary matroids. Investigate the next coefficient when the signed square vanishes. |
| 3 | *Divisibility obstructions in Martin-sequence reconstruction* | An all-index obstruction to a natural test at 3 and a possible general way to improve recurrence precision | Audit the formal-group input and either prove a graph-specific theorem or demonstrate a broader class of applications. Keep the polynomial example separate from any claim about graphs. |

The third paper is a proposal. The follow-up arguments are AI-generated and have had neither human nor formal proof verification. The linked checks reproduce finite computations only. No priority claim is made.

## 1. Make reconstruction effective

The [preliminary argument](sparse.md) assumes the exponent differences generate the ambient lattice. The [submitted paper](../../sparse-reconstruction/sparse.pdf) treats general full-dimensional supports containing zero in the interior by normalizing log volume with the support lattice index and accounting for periodic returns. The [mathematical review](../../sparse-reconstruction/REVIEW.md) checks the saddle comparison and recovery from poles.

* **Effective bounds.** For fixed supports, Theorem 5.1 bounds the order of the first asymptotic discrepancy. A [separate supplement](../../sparse-reconstruction/uniform-crossings.md) bounds the number of positive intersections of distinct continuous transforms. Neither provides a numerical stopping rule. Seek explicit estimates and investigate whether the number of common positive discrete terms for unequal sequences admits a uniform bound.

* **Independent scope.** A finitely supported random walk on $\mathbb Z^d$ with step probabilities $p_a$ has return probability $\operatorname{CT}(\sum_a p_a x^a)^n$ at time $n$. Agreement on a positive return probability at each of infinitely many common times implies agreement at every time, even after removing the interior assumption. Compare [Zhou’s one-dimensional inverse problem](https://arxiv.org/abs/1512.04142v1). The conclusion here concerns return probabilities and Mellin integrals. It does not identify the step distribution.
* **Attribution.** [Panzer and Yeats](https://arxiv.org/pdf/2304.05299v2#page=9) announce reconstruction of periods and Hepp bounds with Brown. [Panzer’s slides](https://indico.mitp.uni-mainz.de/event/413/contributions/5723/attachments/4051/5363/MAMP2025_Panzer.pdf#page=40) exhibit the Mellin framework. Section 7 of the submitted paper states the rank hypotheses and deduces the graph results from sparse reconstruction.
* **Short application.** [Five-twist invariance](README.md#consequence-for-the-five-twist) for ordinary unweighted endpoints only needs the integer moments and pole argument. This is the easiest part to send for independent checking. A separate short note would make sense if it yields additional graph identities.
* **Practical objective.** Construct a common polynomial recurrence for a pair of Martin sequences with a certificate of validity. Check enough initial terms to start the recurrence beyond every nonnegative integer zero of its leading coefficient. Induction would then prove equality. [Panzer and Yeats, Corollary 5.22](https://arxiv.org/pdf/2304.05299v2#page=41) gives existence of recurrences. Fitting a recurrence to data supplies no such certificate.

## 2. Use exact small examples to decide the next computation

| Target | What is established here | Next discriminating check |
| --- | --- | --- |
| $P_{8,30},P_{8,36}$ and $P_{8,31},P_{8,35}$ | [Agreement through cubic order](tropical.md) for all deletions. The chosen deletions have different rank distributions. | Seek a certified recurrence or a proven transformation between the graphs. Compute the fourth term as a test of full-family equality. |
| [Three 13-loop pairs](../PRIORITY.md) | The doubled-edge Martin values differ, so the Mellin families can agree at only finitely many positive parameters. | Start with pair 3, where even the first Martin values differ. Seek a sign-definite integral or certified bounds at $s=1$. |
| [18-loop rotor](../README.md) | The physical period difference has a strict sign. The [tropical paper](../../tropical-corrections/tropical.pdf) proves that the first difference at zero is $8454272\,\zeta(3)^2 s^6/3$ to leading order. | Extend the real differentiation method of Appendix A beyond series and parallel reductions. Isolate the six-element rank-three contribution. |

A different Taylor coefficient would exclude equality of the full families and leave equality at the single physical parameter open. The six-element rank relation in [the preliminary note](tropical.md) obstructs linear inversion. The [two proofs of the six-edge integral](../../tropical-corrections/) and the signed excess $A_D-A_S=-514$ show why the obstruction survives integration for the 18-loop pair.

**A second potentially independent technique** is the squared-norm comparison in [Sections 3–5 of the published paper](../hepp-bound.pdf). Look for two copies of a common boundary function related by a measure-preserving involution. When the two integrals become a norm squared and a mixed inner product, their difference is half a squared distance in the same normalization. A single unequal coefficient of a well-defined transform can certify strictness. Develop this as a separate methods paper if it yields a second structurally different family. For the 13-loop pairs, first identify the common boundary space and the involution. The arithmetic distinctions alone cannot play that role.

## 3. Keep the arithmetic work separate

The [height-two polynomial example](diagonal.md) shows why repeating the same divisibility test with further multipliers cannot settle the general polynomial problem. For genuine graphs, test multiaffinity, nonnegative coefficients and the common origin of the forest polynomials. Look for an argument using one of those constraints or an observable sensitive to the next 3-adic digit.

### A conditional recurrence worth pursuing

The following algebra isolates what a Verschiebung argument would have to establish. Let $F,V$ be commuting endomorphisms of a free rank-$h$ module over $\mathbb Z_p$, with $FV=pI$. Write $\mu(T)=\det(TI-V)=\sum_{j=0}^h d_{h-j}T^j$, $d_0=1$, and assume $v_p(d_h)=1$. Put $\det(I-zF)=\sum_{j=0}^h c_j z^j$. Then

$$
\mu(pz)/d_h=\det(I-pzV^{-1})=\det(I-zF).
$$

Suppose a lift of an element has $\mathbb Z_p$-linear logarithmic coordinates $A_s$ on which a lifted $V^j$ acts by $p^j A_{s-j}$, with negative indices zero. Assume compatibility with reduction to the module and that any lift reducing to zero has its $s$th coordinate in $p^{s+1}\mathbb Z_p$. By Cayley–Hamilton the combination $\mu(V)$ reduces to zero. Dividing its coordinate by $d_h$ gives

$$
\sum_{j=0}^h c_j A_{s+h-j}\in p^{s+h}\mathbb Z_p,\qquad s\ge0.
$$

This calculation explains the potential gain of $h-1$ digits over precision $p^{s+1}$. The substantive work is to construct the lifts for the relevant graph denominators, prove the kernel estimate in the same normalization, and verify the comparison with prime-power point counts. A general proof of those steps could be useful beyond the period problem. We do not assert prime-power reconstruction here.

## What would change the program?

A proved period identity with distinct Martin sequences would refute the reverse Martin implication. A proved inequality for either eight-loop pair would refute the Hepp implication at eight loops. A certified common recurrence for one of those pairs would establish its period identity without evaluating the period. These are stronger publication milestones than additional matching coefficients or overlapping Monte Carlo intervals.
