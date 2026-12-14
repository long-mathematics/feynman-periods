# Equal-mass sunrise

## Adelic tensor comparison

[Audit of Theorem A.1](adelic-audit.pdf) · [Source](adelic-audit.tex) · [Exact checks](adelic.py) · [Transcript](adelic.txt)

The audit traces the geometric height bound, the random integral lifts, the simultaneous choice of local laws and the archimedean dimension correction. It gives a direct argument for the parity codes using directional decoding. Page 2 reduces existence of the modular plane to an explicit family of four-point comparisons. The seven bipartite flattenings all fail to witness the required obstruction. This reduction still relies on the dimension-two case of OpenAI’s arithmetic tensor geometry theorem for the obstruction itself. The numerical independence result remains conditional.

## Arithmetic availability at a point

[Audit](availability-audit.pdf) · [Source](availability-audit.tex) · [Exact checks](availability.py) · [Transcript](availability.txt)

The three uses of OpenAI's Section 11.3 in the shorter argument admit explicit positive error margins. The audit replaces the outer countable selection of volume tests with finite lists at each scale, assuming the geometric preparation, tensor comparison and measurement estimates. It checks packet mass, recovery of the Frobenius term, signed thresholds and selection of replica levels. The two Hodge tests allow constant disks. One artificial filtration still requires interpolation. The numerical theorem remains conditional.

## Fixed-point comparison audit

[Comparison audit](comparison-audit.pdf) · [Source](comparison-audit.tex) · [Finite checks](comparison.py) · [Transcript](comparison.txt)

The numerical result needs only that ordinary polynomial relations on the inverse comparison matrix persist under its Mumford–Tate orbit. The audit derives this implication directly from the point case of OpenAI’s Section 11 measurement rules. It follows the kernel of one relation and its determinant line, avoiding the moving jet construction. It also examines the stronger rank argument and identifies the polynomial conditioning needed in mixed weights. The analytic foundations and simultaneous arithmetic comparison remain external inputs.

## Sunrise geometry and applicability audit

[Audit report](audit.pdf) · [Audit source](audit.tex) · [Continuation checks](branches.py) · [Results](branches.txt)

The audit of [the original draft](https://github.com/long-mathematics/feynman-periods/tree/5d6f09d/sunrise) found no fatal flaw in the real non-splitting proof or the use of the written comparison statement. The revised paper determines the phases using two real intervals, computes the exact Wronskian and distinguishes the real and rational frames. The audit checks the hypotheses for the relative object and the pointwise deduction. The numerical independence theorem remains conditional on the external comparison theorem.

## Results in the research draft

[Paper](sunrise.pdf) · [LaTeX](sunrise.tex) · [SageMath checks](check.py) · [Exact transcript](verification.txt)

The draft treats the equal-mass scalar graph in two dimensions. The real non-splitting result and the functional independence argument use the elliptic geometry and the inhomogeneous Picard–Fuchs equation. The numerical algebraic independence claims assume the fixed-base case of [OpenAI's Theorem 7.6(ii)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L2792-L2862). The proof of that input has not been independently verified here.

* The sign summand of the relative cohomology is an extension of $H^1(E_s)(-1)$ by the boundary line. It is non-split over the reals for every finite complex $s$ outside $\{0,1,9\}$. Both translation directions act on the amplitude and its derivative. As functions they are algebraically independent over the field generated over $\mathbf C(s)$ by a fundamental matrix of the homogeneous equation.
* Under the comparison input, $S(s)$ and $S'(s)$ are algebraically independent at each smooth algebraic parameter over a field containing all pure, mixed Tate and 1-motive periods over the algebraic numbers. The result holds jointly for pairwise non-isogenous curves. One example is the infinite set $\{2,3,4\}\cup\{9-p:p\text{ prime},\ p\ge11\}$.
* At $s=2$, the conditional transcendence degree over the algebraic numbers is five for $S(2),S'(2)$, two first-kind periods and $2\pi i$. It is six upon including the full elliptic matrix. The draft also states a projection criterion for other graph integrals with explicit comparison hypotheses.

Run `make check SAGEPY=/path/to/sage/environment/bin/python` here with SageMath 10.9 and `make pdf` with latexmk and pdfLaTeX. The exact checks include two rational enclosures of width $10^{-45}$, algebraic differential identities and several finite tests. The branch checks also use 448-bit complex balls and explicit Taylor tail bounds on selected paths. These tests do not formalize the proof. No independence theorem for arbitrary higher loops, unequal masses or gravitational observables is claimed.

## Normalization and expansion at zero

Take unit masses and two space-time dimensions. Use the dimensionless variable $s=p^2/m^2$ with timelike sign. Define the normalization directly by the projective Feynman parameter integral, in the chart $z=1$,

$$
S(s)=\int_0^\infty \int_0^\infty
\frac{dx\,dy}{A(x,y)-sxy},\qquad
A=(1+x+y)(x+y+xy).
$$

No loop-measure constants are included. For positive $x,y$,

$$
\frac{A}{xy}=(1+x+y)(1+x^{-1}+y^{-1})\ge 9.
$$

The following zero-momentum calculation supplies the integrable majorant for a Taylor expansion. Holding $x$ fixed gives two linear factors in $y$ with shifts $1+x$ and $x/(1+x)$. Partial fractions yield

$$
S(0)=\int_0^\infty \frac{\log((1+x)^2/x)}{x^2+x+1}\,dx
=2\int_0^1 \frac{\log((1+x)^2/x)}{x^2+x+1}\,dx,
$$

where the second equality uses inversion. The endpoint logarithm is integrable. For $|s|<9$ the geometric series now gives

$$
S(s)=\sum_{n\ge 0} c_n s^n,\qquad
c_n=\iint_{\mathbf R_{>0}^2}\frac{(xy)^n}{A^{n+1}}\,dx\,dy,\qquad
0<c_n\le 9^{-n}S(0).
$$

After degree $N$ the absolute error is bounded by $S(0)(|s|/9)^{N+1}/(1-|s|/9)$. The radius is exactly nine. For every $\epsilon>0$ a neighborhood of $(1,1)$ has $A/(xy)<9+\epsilon$ and contributes at least a positive constant times $(9+\epsilon)^{-n}$ to $c_n$.

## Original arithmetic question

At a smooth algebraic parameter such as $s=2$, study the field generated by $S(s)$, its first derivative, the elliptic periods and the Tate period over $\overline{\mathbf Q}$. The projective cubic is

$$
(x+y+z)(xy+xz+yz)-sxyz=0.
$$

Resolve its intersection with the coordinate boundary and track the integration chain as a relative class. Determine the stabilizer of the selected entries and check the extension class. The homogeneous elliptic system alone omits the boundary contribution. The calculation at zero supplies a boundary value at a degenerate cubic and does not by itself settle independence at a smooth point.
