# Mathematical review of sparse reconstruction

[Reviewed paper](sparse.pdf) · [Submission record](submission.md) · [Check scripts](checks/) · [Uniform crossings supplement](uniform-crossings.md)

The review found no blocking error in Theorems 1.1 and 5.1 or their corollaries. The same AI system that prepared the manuscript carried out this review using separate derivations and tests. The proofs have received neither human nor formal verification.

## Two clarifications for readers of version 1

- **Page 2, line 84 of the TeX source.** Replace “indecomposable rational step functions” with “step generating functions indecomposable as rational maps.” The latter is the precise hypothesis of [Theorem 1 of the recent Diderot preprint](https://projectdiderot.com/papers/95fa29dd-7583-496a-baf2-2cc9c449f470). A step function usually means a piecewise constant function.
- **Page 9, Example 6.2, line 343.** End with “removes every positive coincidence at times $n\ge1$.” At index zero both constant terms remain one. The theorem already explicitly restricts the observations to positive indices.

The main theorem recovers the sequence and normalized level measure. It does not identify the original polynomial, the step law, or the ambient lattice index. For a graph the physical period is one value at $s=1$. The proof leaves the reverse Panzer–Yeats implication open. “Determines” means unique determination, with no finite numerical reconstruction algorithm claimed.

## 1. Separate checks on the discrete argument

### Return times without saddle analysis

Let $L$ and $D$ be the support and difference lattices, and $p=[L:D]$. The map from integer coefficient vectors to $L$ sends the coordinate vector at $a$ to $a$. Modulo $D$ the image of every coordinate is the same generator. Consequently all integer relations have length (sum of coefficients) divisible by $p$. There is a relation of length exactly $p$ with possibly negative coefficients. Indeed $pa_0\in D$, so express it as a sum of differences and subtract that expression from $pa_0$.

The interior assumption gives a zero relation with all entries strictly positive and integral. To see this, give every point a small common rational mass, then represent the required compensating barycenter in the remaining convex hull. The linear constraints are rational, so one can take rational weights and clear denominators. Adding sufficiently many copies of this positive relation makes the signed length-$p$ relation nonnegative. We now have two attainable lengths $m$ and $m+p$, with $p\mid m$. After division by $p$ they are consecutive integers. All sufficiently large multiples of $p$ are attainable. This proves the eventual support statement independently of Proposition 2.2. It would be wrong to claim that all multiples work from the beginning.

### Rechecking the saddle expansion

The real Hessian is a covariance matrix with full rank because the affine span is full. In particular the saddle is unique in real log coordinates. On the torus the equality locus in the triangle inequality is the annihilator of $D$, of order $q=[\mathbb Z^d:D]$. Restricting to $p\mid n$ makes all its phase factors one. The number of saddle contributions is $q$, whereas the density uses $\ell=[\mathbb Z^d:L]$. Their ratio is $p$.

For an independent check of the radial contour, center and scale both integrals by $n^{-1/2}$. For the degree-$k$ term of the real exponent the coefficient is $-G_k$. The torus coefficient is $i^k G_k$. The ratio is $i^{k-2}$, and the power of $n^{-1/2}$ is $k-2$. Thus every term at order $n^{-j}$ has sign factor $(-1)^j$. The odd terms vanish under Gaussian integration. The Taylor expansion on the scaled ball of radius $\log n$ has an integrable Gaussian majorant after any fixed truncation to sufficiently high order. The quadratic bound controls the annulus, and the complement of small saddle neighborhoods has a strict modulus gap. This gives the same coefficients as the exact radial contour calculation.

I also checked its endpoints directly. Compactness gives a uniform inverse radius for the family of one-variable changes and a single branch of the small square root with positive real value at zero. The connector stays strictly inside the decaying sector. There is no deformation of the entire torus and no unstated global logarithm. The parity relation and factor $i^{1-d}$ work also for $d=1$ with both directions counted. Analytic continuation applies to the convergent density series. An asymptotic series alone would not suffice.

### Why sparse equality cannot hide a different period

Along the common positive indices the exponential rate fixes $\mu$, then the leading power fixes $d$. The first unequal weighted coefficient would have a fixed nonzero sign eventually. Equality to all orders gives equality of the analytic germs with factors $p_f,p_g$ and hence proportional measures at every level. The ratio of pole coefficients recovers the complete sequences without knowing either proportionality factor. The separate argument about attainable lengths then gives $p_f=p_g$. No step presumes the very equality of lattice periods being proved.

## 2. A second derivation of the pole formula

This checks the central inverse step without reading off the highest multivariate Taylor coefficient of $Q^n$. For $b\in\mathbb Z^d$ write

$$
J_b(s)=\ell_f\int_{\mathbb R^d}e^{\langle b,y\rangle} f(e^y)^{-s}\,dy .
$$

Start with sufficiently large real part. In any one of the manuscript's cones the powers in the integrand become $t_j^{A_j-1}$ with $A_j=sh_j-\langle b,v_j\rangle$. Repeated integration by parts uses

$$
\int_0^1 t^{A-1}H(t)\,dt=
\frac{H(1)}{A}-\frac1A\int_0^1 t^A H'(t)\,dt .
$$

After $N$ steps the possible factors in a single variable are $A,A+1,\ldots,A+N-1$ in the denominator, each at most once. Choosing $N$ large in each coordinate gives meromorphic continuation to every fixed strip. At any specific point each variable supplies at most one vanishing denominator, so pole order is at most $d$. Derivatives of $Q^{-s}$ grow at most polynomially in the imaginary part on a bounded strip. Boundary evaluations at $t=1$ obey the same bound.

For $b\ne0$, choose $i$ with $b_i\ne0$. Integrating the $i$th log derivative on all of $\mathbb R^d$ gives

$$
 b_i J_b(s)=s\sum_{a\in A} c_a a_i J_{b+a}(s+1).
$$

The boundary terms vanish by exponential decay for large real part. Continue this identity to zero. The explicit $s$ reduces the possible order there to at most $d-1$. For $b=0$, scaling $y=z/s$ with $s\downarrow0$ and bounding $f(e^y)$ above and below by constant multiples of $e^{h(y)}$ gives $\lim s^d J_0(s)=T_f$. Finally

$$
 Z_f(s-n)=\sum_b [x^b] f^n\,J_b(s).
$$

Only $b=0$ survives after multiplication by $s^d$ and passage to zero. This proves (3.1), even when the target coefficient vanishes. It also checks that nonunimodular cones cannot add a spurious index.

## 3. Continuous parameters and finite order

- **Mellin samples.** Bounded infinite samples have an accumulation point in the domain after removal of a possible pole at zero. For unbounded samples, positivity of the first coefficient rules out unequal minima or dimensions. Watson's estimate applies with an exponentially dominated tail.
- **Laplace samples.** Accumulation at zero requires a separate argument. If the sequences differ, either the pole orders or leading coefficients at zero differ, or (3.1) detects a difference at a negative integer. Gamma has no zeros there. Earlier fractional poles are possible. The rightmost actual pole is real and isolated. Inversion on a positive vertical line is absolutely justified by $Z_f(b)+Z_g(b)<\infty$ and the integrability of gamma. The polynomial growth just checked, together with rapid vertical decay of gamma, makes the shifted remainder smaller by a power of $t$. Thus a nonzero leading logarithmic polynomial has a fixed sign eventually. The separate note supplies a proof without contour shifting.
- **Theorem 5.1.** The coefficient at order $j$ uses jets only through degree $2j+2$. The Gaussian expectation is polynomial in inverse covariance entries. Inverse square roots of the two determinants can be treated as extra independent coordinates. Nonalgebraic dependence of the minimizing point on the original coefficients causes no problem. An ascending chain of ideals in a single fixed polynomial ring stabilizes. This bounds the first differing order for fixed supports. It does not bound the last coincident integer or give a uniform error constant.
- **Boundary cases.** A sum of exponents equal to zero can involve only the minimal face containing zero. Supports outside the origin, rank-zero reductions, and different dimensions are handled correctly. The conclusion about eventual periodicity concerns simultaneous zeros as well as positive coincidences.

## 4. Graph and literature checks

Graphic rank maximizes every prefix count for a single greedy basis. The ordered gap coordinates have determinant of absolute value one. An exchange component would impose a second affine equation, impossible under the strict inequalities. Holding one of the two trees fixed preserves unit exchange differences in the square. Complementation fixes the central coefficient because there are $2n$ factors. With individually labeled copies the number of assignments is $(n!)^m$ and the number of orders of the disjoint trees is $(2n)!$. These agree with [Panzer and Yeats, Theorem 1.3 and Corollary 5.20](https://arxiv.org/pdf/2304.05299v2#page=40). The edge count follows from Stirling even at $m=2$, where the limit is zero.

The weighted five-twist passage is valid under the stated unweighted incidence and primitivity hypotheses. Substitution gives $\lambda\nu=k$, $\lambda(1-\nu)=k-1$ and $D/(2\lambda)=2\nu$. All boundary and face conditions rescale, and the prefactor in [Schnetz, (7), Definition 4 and Theorem 5](https://arxiv.org/pdf/2505.02578v2#page=4) is common. This application depends on that theorem. The core sparse theorem is independent of it.

Attribution is proportionate. [Larsen, Section 2](https://arxiv.org/pdf/2412.19762v3) precedes the Wick rotation. [Belmans, Galkin and Mukhopadhyay, Theorem A](https://arxiv.org/pdf/2610.08348v1#page=5) distinguish the integral data from the shape of the walk. [Panzer's Mainz slides](https://indico.mitp.uni-mainz.de/event/413/contributions/5723/attachments/4051/5363/MAMP2025_Panzer.pdf#page=10) already display the leading-pole identity, and [Panzer and Yeats](https://arxiv.org/pdf/2304.05299v2#page=9) announce the full-sequence implication with Brown. I found no priority conflict requiring a change in the paper's claims. This is not an exhaustive certification of novelty.

## 5. Adversarial replay

Run `python3 checks/adversarial.py` with SciPy. Integer coefficient extraction and tree counts are exact. Floating-point comparisons of asymptotic limits and the quadrature are diagnostics.

| Stress case | Result |
| --- | --- |
| $4(x+x^{-1})$ versus $6+x+x^{-1}$ | Periods 2 and 1 with matching leading constants along even indices. Multiplying the coefficient difference by $n\sqrt{2\pi n}/(2\cdot8^n)$ gives $-0.375923271$ at $n=384$, approaching $-3/8$. |
| $g=21\sum_{k=-3}^3 x^k$, $f=g+(x-1)^6/x^3$ | All coefficients stay positive. The first difference is at order two. Multiplying $C_f-C_g$ by $n^2\sqrt{8\pi n}/147^n$ gives $-0.001593465$ at $384$. The limit is $-15/(147\cdot4^3)=-5/3136$. The initial test predicted a positive sign incorrectly. On the circle the perturbation is $-64\sin^6(\theta/2)$, which fixes the sign directly. |
| $f=x^2+x^{-1}$ and $g=f+x$ | Both have zero constant term at $n=1$. Yet $(K_f-K_g)/\sqrt t$ tends to $\sqrt\pi/2$. At $t=10^{-6}$ it is approximately $0.885977$. Substitution $u=\sqrt t\,x$ gives pointwise limit $e^{-u^2}$ with that same integrable majorant. This tests the nonintegral rightmost pole. |
| Pullback of $x+y+z+(xyz)^{-2}$ under $(x,y,z)\mapsto(x^5y,y,z)$ | Odd dimension, support index 5, lattice period 7, 35 saddle points. Exact convolution through $42$ agrees with $(7m)!/((2m)!^3m!)$ at $n=7m$ and zero elsewhere. |
| Four-spoke wheel | All $8!$ orders agree with subset recursion, giving $H=572$. Labeled exact covers give $M_1=14,M_2=84096$. Independent ordered tree products give $C_1=28,C_2=7884$. |

See the [reference results](checks/expected-adversarial.txt) and [reproduction instructions](README.md#reproducibility). The [submission record](submission.md) identifies the exact source files and PDF checked.
