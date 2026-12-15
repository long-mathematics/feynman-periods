# How much of the sequence is needed?

This preliminary proof assumes that the support differences generate the ambient lattice. The [submitted paper](../../sparse-reconstruction/) handles periodic returns and sublattices and specifies when the common observations must be positive.

The [reconstruction argument](README.md) gives a stronger uniqueness result. Exact agreement at an arbitrary infinite set of indices suffices. This also limits how often two different Mellin families can cross.

## Statement for positive Laurent polynomials

Let $f$ be a Laurent polynomial in $d\ge1$ variables with positive real coefficients on its support. Suppose zero lies in the interior of the Newton polytope and the support differences generate $\mathbb Z^d$. Use

$$
C_f(n)=\operatorname{CT} f^n,\qquad
I_f(s)=\int_{\mathbb R^d}f(e^y)^{-s}\,dy,\qquad s>0.
$$

For two such polynomials, possibly in different dimensions, the following conditions are equivalent.

1. $C_f(n)=C_g(n)$ for infinitely many positive integers.
2. $I_f(s)=I_g(s)$ for infinitely many distinct positive real numbers.
3. The dimensions coincide, every constant term agrees, and the Mellin families agree identically.

In particular two distinct Mellin families have only finitely many positive crossings. For the graph polynomials in the [main note](README.md), agreement of the Martin sequences on any infinite set of positive indices suffices as well.

## Proof

The density and saddle arguments in the main note used exactly the stated positivity, interior and lattice hypotheses after verifying them for graphs. With $b_j$ the coefficients of the convergent density expansion and $\mu$ the positive minimum, they give

$$
\begin{aligned}
C_f(n)&\sim \mu^n n^{-d/2}(2\pi)^{-d}
\sum_{j\ge0}(-1)^j\Gamma(d/2+j)b_j n^{-j},\\
I_f(s)&\sim \mu^{-s}s^{-d/2}
\sum_{j\ge0}\Gamma(d/2+j)b_j s^{-j}
\qquad (s\to+\infty).
\end{aligned}
$$

The second expansion holds for real $s$ by the same Laplace estimate. In either expansion an unbounded sequence of coincidences forces $\mu$ to agree first by exponential growth, then $d$ by the power, since $b_0>0$. A first unequal $b_j$ would give a nonzero leading term of the difference with fixed sign for all sufficiently large arguments. Thus the germs agree and the positive real densities agree everywhere by analyticity. This yields identical Mellin families. For graph Martin values the limit of $\log M_n/(n\log n)$ along the common indices first fixes $m$, so the factorial normalization is identical.

For completeness we extend the pole argument beyond graphs. Write $h(y)=\max_\alpha\langle\alpha,y\rangle$ over the support. Split $\mathbb R^d$ into cones on which one vertex $\alpha_0$ maximizes the pairing, and triangulate each full-dimensional cone into simplicial cones with integral ray generators $v_1,\ldots,v_d$. Indeed the cones are rational, pointed and have compact rational sections by $h=1$, since $h$ is strictly positive away from zero. Triangulate those sections and clear denominators. Boundaries have measure zero.

On such a cone use $y=-\sum_i v_i\log t_i$, $0<t_i<1$. With $V$ the matrix of columns $v_i$ and $h_i=h(v_i)>0$, its contribution is

$$
|\det V|\int_{(0,1)^d}\prod_i t_i^{s h_i-1} Q(t)^{-s}\,dt,
\quad
Q(t)=\sum_\alpha f_\alpha\prod_i t_i^{\langle\alpha_0-\alpha,v_i\rangle}.
$$

Here $Q$ has a positive constant term. Coordinatewise Taylor subtraction as in the graph case gives meromorphic continuation with poles of order at most $d$. At $s=-n$ only the monomial with exponents $nh_i$ in $Q^n$ contributes at order $d$. Its coefficient is $C_f(n)$ since the only exponent vector orthogonal to every $v_i$ is zero. Unimodularity is unnecessary. Summing over cones yields

$$
\lim_{s\to-n}(s+n)^d I_f(s)=C_f(n)\int_{\mathbb R^d}e^{-h(y)}\,dy
\qquad(n=0,1,\ldots).
$$

At zero this determines the dimension and a strictly positive normalizing factor. Identical Mellin families therefore determine all constant terms. An infinite bounded set of positive coincidences has an accumulation point in $[0,\infty)$. Meromorphicity, including at zero, gives identity by the identity theorem. The remaining implications follow immediately.

The lattice hypothesis matters for the forward direction. For $f(x)=2+x+x^{-1}$ and $g(x)=f(x^2)$ all constant terms agree, but $I_g(s)=I_f(s)/2$ by a change of variable. Here the support differences of $g$ generate $2\mathbb Z$.

## Application and limitation

In each of [Baraiya’s three 13-loop pairs](../PRIORITY.md), the second Martin values differ. Hence only finitely many positive $s$ can give equality in each pair. Their dimensions agree, so the same holds after multiplying by $s^d$. As the normalized functions agree at zero and are analytic there, they first differ at some finite positive Taylor order. For the published 18-loop pair, [agreement through fifth order](tropical.md) puts that order at six or higher. These deductions give neither a computable bound on the first difference nor a decision at $s=1$.
