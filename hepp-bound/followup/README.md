# From the Martin sequence to the period and Hepp bound

The [sparse reconstruction paper](../../sparse-reconstruction/) strengthens the graph result below. Under the strict rank inequalities, agreement at infinitely many common indices suffices. See also the [separate uniform crossings bound](../../sparse-reconstruction/uniform-crossings.md).

These follow-up notes are separate from [the 18-loop counterexample](https://hexagonmath.org/2612.01992v1). The main point is that an entire sequence of integers determines a family of real integrals. The value at one gives the period, and the leading Laurent coefficient at zero gives the Hepp bound. The converse from **one** real period to the sequence remains open here.

[Panzer and Yeats, §1.3 after Conjecture 1.10](https://arxiv.org/pdf/2304.05299v2#page=9) already announce reconstruction of the period and Hepp bound in work with Brown. See also [Panzer’s Mainz slides, pp. 40–43](https://indico.mitp.uni-mainz.de/event/413/contributions/5723/attachments/4051/5363/MAMP2025_Panzer.pdf#page=40). We give a direct argument below and make no priority claim.

**[Research priorities and proposed papers](research.md)** explains which results may stand independently and what to check before submission.

* [Sparse uniqueness](sparse.md) extends the argument to positive Laurent polynomials under explicit lattice and interior hypotheses. Agreement at infinitely many indices suffices. Distinct families have only finitely many positive crossings.
* [An arithmetic obstruction at 3](diagonal.md) gives an all-index divisibility result for a polynomial model outside the graph class.
* [Rank sequences and tropical corrections](../../tropical-corrections/) computes the first difference of the 18-loop pair at degree six and includes two proofs of the local integral. The [preliminary calculations](tropical.md) explain the cubic agreement for two proposed eight-loop identities.

**Verification status.** These are AI-generated research notes with written arguments and reproducible finite checks. No human or formal verification of the proofs is claimed.

## Statement

Let $\Gamma$ be a loopless completed primitive four-regular graph, $G=\Gamma-v$ a connected decompletion with $m=2h$ edges and loop number $h$, and $d=m-1$. We use the strict primitivity condition $2r(S)>|S|$ for every nonempty proper edge subset, with $r$ the graphic rank. Write $\Psi=\sum_T\prod_{e\notin T}x_e$ over spanning trees, fix $x_m=1$, and set

$$
f(x)=\frac{\Psi(x)^2}{\prod_e x_e},\qquad
I(s)=\int_{\mathbb R^d} f(e^y)^{-s}\,dy,\qquad s>0.
$$

Let $M_n=M(\Gamma^{[n]})$ be the Martin invariant after replacing each edge by $n$ parallel copies. For two such graphs the following are equivalent.

1. Their **entire** sequences $(M_n)_{n\ge1}$ agree.
2. Their functions $I(s)$ agree for every real $s>0$.
3. Their values $I(k)$ agree at every positive integer.

Each condition implies equality of the periods and Hepp bounds. This is a uniqueness statement. It gives no stopping rule for comparisons based on a short initial segment.

## From integers to level volumes

The diagonal identity of [Panzer and Yeats, Corollary 5.20, equation (5.6)](https://arxiv.org/pdf/2304.05299v2#page=40) gives

$$
C_n=\operatorname{CT} f^n=
[(x_1\cdots x_m)^n]\Psi^{2n}=\frac{(2n)!}{(n!)^m}M_n.
$$

Equation (5.6) uses the spanning-tree polynomial with products over trees. Inverting the variables and multiplying by their product takes it to the complementary convention here and fixes the central coefficient of the $2n$th power. The projective constant term and homogeneous coefficient agree by total degree. Strict primitivity places the vector with all entries $1/2$ in the relative interior of the spanning-tree polytope by its rank inequalities. In fact all proper nonempty inequalities and all nonnegativity constraints are strict, so the sole affine constraint is the total sum. Complementing, doubling, subtracting the all-ones vector and dropping the last coordinate show that the Newton polytope of $f$ contains zero in its interior.

The support differences generate $\mathbb Z^d$. Indeed connect edges $i,j$ when some tree exchange replaces one by the other. A disconnected exchange graph would fix the size of the intersection of every tree with one component, by connectivity of the basis-exchange graph. This contradicts full relative dimension. Hence the exchange differences generate the entire zero-sum lattice. Squaring the polynomial retains each difference by holding one factor fixed.

Write $F(y)=\log f(e^y)$. Its Hessian is the covariance matrix of the exponent vectors with strictly positive exponential weights, so it is positive definite. The interior condition gives $F(y)\ge c|y|-C$ for some $c>0$. There is a unique minimizer $y_0$. Write $\mu=\exp F(y_0)$ and $g(y)=F(y_0+y)-\log\mu$.

Let $\rho(t)$ be the derivative of the volume of $\{y:g(y)\le t\}$. This is real analytic for $t>0$. On each ray $r\theta$ the radial derivative is strictly positive for $r>0$, so the level radius is analytic in $t$ and $\theta$ by the implicit function theorem. Compactness of the sphere gives a common neighborhood in $t$ at each positive level for integrating the radial volume. At zero the analytic Morse lemma gives a convergent expansion

$$
\rho(t)=t^{d/2-1}\sum_{j\ge0}b_jt^j,\qquad b_0>0.
$$

Indeed integrate the analytic Jacobian in quadratic coordinates over the sphere. The odd homogeneous terms integrate to zero.

### How the constant terms recover this germ

On the torus of radii $e^{y_0}$ the triangle inequality is strict away from zero angle modulo $2\pi$, by the support-difference lattice. Thus in the constant-term Fourier integral only a neighborhood of zero contributes to algebraic orders after division by $\mu^n$. In this neighborhood the integrand after that division is $\exp(n g(i\theta))$ with the local logarithm. We get

$$
C_n\sim\frac{\mu^n}{(2\pi)^d}
\sum_{j\ge0}(-1)^j \Gamma(d/2+j)b_j n^{-d/2-j}.
$$

Here is the sign and normalization argument. Compare the real integral of $\exp(-ng(y))$ with the local integral of $\exp(ng(i\theta))$. Scale both variables by $n^{-1/2}$. The quadratic Gaussian is identical. For each homogeneous Taylor term of degree $k\ge3$ the second exponent differs from the first by the multiplier $-i^k=i^{k-2}$. Its power of $n^{-1/2}$ is $k-2$. Thus products at order $n^{-j}$ have multiplier $(-1)^j$, and odd orders integrate to zero. These expansions to any fixed order follow by restricting the scaled variable to radius $\log n$, using Taylor's formula to two extra orders there and the Gaussian bound on the remaining local annulus. Outside the original neighborhood the torus error decays exponentially, as does the real tail by properness and integrability of $\exp(-g)$. The real coefficients are $\Gamma(d/2+j)b_j$ by integrating the convergent density expansion near zero against $\exp(-nt)$.

Consequently $\log M_n/(n\log n)\to m-2$ by Stirling's formula, so even the edge count is recovered. Then $C_n^{1/n}\to\mu$ and successive asymptotic coefficients recover every $b_j$. It is the **convergent density germ** that continues uniquely along the positive real interval. No convergence of the saddle expansion in $1/n$ is assumed. This proves the first implication via

$$
I(s)=\mu^{-s}\int_0^\infty e^{-st}\rho(t)\,dt .
$$

## Reverse implications

The second condition gives the third by restriction. Conversely, push the finite measure $f(e^y)^{-1}dy$ forward under $y\mapsto 1/f(e^y)$. Its support lies in a compact interval and its $j$th moment is $I(j+1)$. For two graphs use a common compact interval. Polynomial approximation gives equality of the measures and then of all $I(s)$ by integrating the function $t^{s-1}$ on $t>0$. Neither measure has an atom at zero.

To recover the sequence from $I$, order the variables increasingly, scale the largest to one and write $t_j=x_{\sigma(j)}/x_{\sigma(j+1)}$. The logarithmic Jacobian has absolute value one. Let $S_j$ be the first $j$ edges and $\omega_j=2r(S_j)-j$. Factoring out the greedy monomial gives the contribution

$$
\int_{[0,1]^d}\prod_{j=1}^d t_j^{s\omega_j-1}
 Q_\sigma(t)^{-2s}\,dt,\qquad
 Q_\sigma(t)=\sum_T\prod_{j=1}^d t_j^{r(S_j)-|T\cap S_j|}.
$$

Here $Q_\sigma\ge1$ on the cube. Taylor subtraction in each coordinate at zero gives meromorphic continuation. On any fixed vertical strip of bounded real parts, take sufficiently many terms that the remainders are integrable. Each integrated Taylor monomial supplies a denominator $s\omega_j+a_j$. At $s=-n$, $n\ge0$, only $a_j=n\omega_j$ in every coordinate can contribute to pole order $d$. Its coefficient in $Q_\sigma^{2n}$ is $C_n$ since the ratio change is unimodular and $f=\prod_j t_j^{-\omega_j}Q_\sigma^2$. Hence

$$
\lim_{s\to-n}(s+n)^d I(s)=
C_n\sum_{\sigma}\prod_j\omega_j^{-1}=C_n H(G).
$$

At $n=0$ we have $C_0=1$, so the pole order recovers $d$ and the leading coefficient recovers $H$. Dividing all the other leading coefficients by this one recovers $C_n$ and hence $M_n$.

## The two specializations

At $s=1$ we get $P(G)$. Independently, replace each sum over trees by its largest term to obtain $F_{\rm tr}$. If there are $\tau$ trees, then $0\le F-F_{\rm tr}\le2\log\tau$. Since $F_{\rm tr}$ is positively homogeneous, scaling $y=z/s$ gives

$$
\tau^{-2s} H(G)\le s^d I(s)\le H(G),\qquad
H(G)=\lim_{s\downarrow0}s^d I(s).
$$

Thus the full sequence recovers both quantities. For the 18-loop pair the leading coefficients at zero agree and the values at one differ.

## Consequence for the five-twist

Suppose two ordinary unweighted primitive decompletions are related by [Schnetz’s Definition 4 and Theorem 5](https://arxiv.org/pdf/2505.02578v2#page=4), and both admit the four-regular completions considered above. For every positive integer $k$ use $D=4k$, $\lambda=2k-1$ and common weight $\nu=k/(2k-1)$. Each internal face in the planar piece was quadrilateral since $N=2(N-2)$ at unit weights. Its new total weight is $4\nu=2D/(2\lambda)$, as required. Boundary equalities scale uniformly and all power-counting inequalities scale by $k$. Thus the same transformation is admissible for every $k$.

By [equation (7)](https://arxiv.org/pdf/2505.02578v2#page=2) both weighted periods are the corresponding $I(k)$ multiplied by the same $\Gamma(2k)/\Gamma(k)^m$. They agree by the five-twist identity. The equivalence above proves equality of the full Martin sequences. This implication requires only the integer-moment and reverse arguments. It supplies no five-twist connecting the two [eight-loop pairs](tropical.md).
