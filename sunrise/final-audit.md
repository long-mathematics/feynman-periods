# Pre-submission audit of the equal-mass sunrise paper

14 December 2026 · [Manuscript](sunrise.pdf) · [Theorem 7.6(ii)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2792-L2862) · [Bloch–Vanhove (5.1)](https://arxiv.org/pdf/1309.5865#page=13)

## Scope of the result

I found no blocking error in the revised deductions or in their use of the cited comparison theorem. The submission is ready for author review.

### The pointwise claim

For each algebraic s outside 0, 1 and 9, choose a branch by continuation and differentiate that same branch. The two selected numbers S(s) and S′(s) are independent over the field B defined on page 1. Theorem 2 determines every relation among derivatives on this branch. The assertion concerns the two-dimensional scalar integral with equal masses in equation (1.1).

### What would invalidate the claim

Adjoining all mixed periods would put the values themselves in the coefficient field. The definition instead uses Nori motives whose nonzero weights span at most two steps or whose graded pieces are sums of Tate structures. The period argument on page 3 of this review checks that both classes permit the two translations.

### Which joint assertions survive

Theorem 1 requires pairwise non-isogenous elliptic curves when several parameters are involved. Two surjective projections could otherwise come from the diagonal copy of a single translation space. The proof does not claim joint independence for isogenous fibers, different branches at one point, unequal masses or other space-time dimensions.

### What was audited

I treated the cited preprint results as given. I checked the graph realization, real non-splitting, monodromy, frame conventions, comparison hypotheses, auxiliary field, elimination and explicit examples. This is a mathematical review aided by computation. It supplies neither independent human review nor a formal proof.

## Geometry and continuation

The decisive test is real non-splitting on each fiber. Functional independence by itself would not justify any numerical specialization.

### Boundary versus divisor classes

The blow-up Jacobian cancels the linear vanishing of the denominator at each coordinate vertex. Each boundary component loses one point. Their incidence graph is a hexagon with sign action on its first cohomology. The divisor contribution in absolute cohomology has no sign part. Thus Bloch–Vanhove’s split divisor sequence does not split the boundary extension studied here.

### Phase and orientation

The two lifted Weierstrass intervals give respectively real and imaginary residue periods. Taking tubes supplies a factor of 2πi and reverses those roles. The normalized rows are iu and f. The logarithmic term at zero gives p(uf′ − u′f) = −6√3/π. A real retraction requires both Im[u,S] and Re[f,S] to vanish. Changing the relative lift adds a real tube combination, which cannot change simultaneous vanishing.

### The cut and negative axis

For nonreal parameters the logarithmic primitive has strict imaginary sign. On the upper lip at x > 1 the imaginary part of [u,S] is negative, with the opposite sign below. The definition at x > 9 uses a continued germ. For 0 < x < 1 the integral of f up to 1 is positive. For x < 0 the elliptic period lattice prevents Re f from crossing zero after continuation around zero. These cover every smooth fiber.

### Monodromy challenge

The two logarithmic local monodromies have different fixed lines. A translation kernel of zero would give a fixed affine solution. Regular singular growth would make it rational. The leading Laurent term at a finite pole and the leading polynomial term at infinity both contradict Lh = −6. This rules out a fixed solution and gives the full translation plane.

## The comparison interface

One joint comparison is essential. Separate independence statements for individual summands would leave the auxiliary coefficients uncontrolled.

### Relative cohomology as an allowed input

For the six divisors use six equations u_i v_i = s_i in line bundles over the affine surface. Their differentials are independent even when both fiber coordinates vanish. The commuting reset projectors kill cohomology above the boundary. The relative restriction to the open torus is checked on small polydisks, without assuming proper base change. Top torus cohomology gives the twist −6, undone by twisting back.

### Theorem 7.6(ii) at a point

I checked OpenAI’s Definitions 6.4–6.7, Section 7.5 and Theorem 7.6(ii) at revision 0a7d702. Use constant coefficients, the unit anchor, the Tate slot, a fixed marking and no free coordinates. The graph is a singleton. The last assertion of part (ii) gives gap at that very tuple. Then every standard algebraic relation vanishes on the residue low locus. Its frame directions give the Lie algebra of the fiber group even at a CM point.

### Forward and inverse frames

With c from Betti to de Rham, the integrals are entries of its inverse. The tangent cX gives −Xc⁻¹ in the inverse frame. The ideal of algebraic relations is stable under the rational Lie algebra, so the relations persist on the connected orbit. The two upper-row translations have Jacobian determinant equal to the determinant of the tube block. Analytic real rescalings are removed before this step.

### Fixing the coefficients exactly

The finite auxiliary lists use Long–Le Blanc, Lemma 4.1. The joint Lie algebra projects onto each sunrise radical. Strictness and simplicity give independent weight −3 directions for pairwise non-isogenous curves, including CM. An actual weight splitting makes those directions zero on every auxiliary block by weight range or parity. Thus clearing nonzero denominators preserves the fixed coefficients. Taking the union and then algebraic closure preserves independence.

## Derivative ideal and tests

The Picard–Fuchs equation is prior work. The new deduction is that its differentiated equations exhaust the polynomial relations among these values.

### Normalization and the source

The measure and sign agree with Bloch–Vanhove (5.1)–(5.2). The paper also credits Laporta–Remiddi and Müller-Stach–Weinzierl–Zayadeh. Integration by parts in the Bessel moment calculation leaves −6 from the lower endpoint. At s = 2 one obtains 14S″(2) + 19S′(2) + S(2) = 6. Dropping the source would already fail this test.

### An attempt to find an extra relation

Differentiating r times gives coefficient r³ on the derivative of order r − 1 and the constant 6 only at r = 0. In an order N truncation, the minor on the columns from order 2 through N equals p(s) to the power N − 1. At a smooth parameter the quotient by the recurrence is a polynomial ring in two variables. Theorem 1 makes its evaluation injective. This step excludes extra nonlinear relations. The pivot vanishes at exactly 0, 1 and 9.

### Special fibers and counts

The paper uses a first column of holomorphic periods in its matrix convention. Over the algebraic numbers the total counts with S and S′ are five with that column and 2πi, and six with the full elliptic matrix, for a non-CM fiber. Both counts become four at CM. The infinite family uses distinct primes of nonintegrality of j, a property invariant under isogeny.

### Reproduction

SageMath 10.9 checks the free differential recurrence through r = 80 and Taylor residuals and determinant minors through order 32 at seven algebraic points. Exact differential identities, rational enclosures at 2 and complex ball continuation tests also pass. Finite tests check arithmetic and signs. The general proof is the elimination and orbit argument in the paper.

Run `make check SAGEPY=/path/to/sage/environment/bin/python` with SageMath 10.9. The checks for this manuscript are [check.py](check.py), [branches.py](branches.py) and [jets.py](jets.py). The remaining regression checks belong to the archived research notes.
