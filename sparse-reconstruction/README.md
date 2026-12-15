# Sparse reconstruction of Laurent polynomial periods and Mellin integrals

Christopher D. Long · Submitted to Hexagon · 15 December 2026 UTC · `2612.02228v1` (under review) · [Submission record](submission.md)

[Paper](sparse.pdf) · [LaTeX source](sparse.tex) · [Mathematical review](REVIEW.md) · [Uniform crossings supplement](uniform-crossings.md)

How much of a lattice walk's return sequence determines the rest? If two finite-range walks have the **same positive return probability at infinitely many common times**, their return probabilities agree at every time. There is no minimum density of observations. Matching zeros alone would fail even for two nearest-neighbor walks on the integers, since neither can return at an odd time. Recovering the sequence need not recover the step distribution.

## Results in the paper

For a Laurent polynomial $f$ with positive coefficients on its finite support $A\subset\mathbb Z^d$, let $C_f(n)$ be the constant term of $f^n$. When zero lies in the interior of $\operatorname{conv} A$, set $\ell_f=[\mathbb Z^d:\sum_{a\in A}\mathbb Z a]$. Define $\nu_f$ by mapping the measure $\ell_f\,dy$ on $\mathbb R^d$ through $y\mapsto f(e^y)$. The lattice index compensates for passing to a larger ambient lattice.

| Result | Where to look |
| --- | --- |
| Infinitely many common positive terms determine the full sequence and the normalized measure. Either transform $\int u^{-s}\,d\nu_f(u)$ or $\int e^{-tu}\,d\nu_f(u)$ at infinitely many distinct positive arguments determines the same data. | Theorem 1.1 and Sections 2–4 |
| For fixed supports the first differing asymptotic coefficient has uniformly bounded order when the minima and dimensions agree. | Theorem 5.1 |
| Restriction to the smallest face containing zero removes the interior assumption for return probabilities. Coincidence sets for power constant terms are eventually periodic. | Corollary 6.1 |
| Under the strict rank inequalities (7.1), any infinite subsequence of Martin values with known indices determines the Mellin family, Feynman period and Hepp bound. The weighted five-twist gives an application. | Lemma 7.1 and Corollary 7.2 |

The paper proves uniqueness. It gives no effective bound on how many initial Martin values suffice. Whether a single graph period determines the Martin sequence remains open here. The [18-loop counterexample](../hepp-bound/) illustrates the loss of information in retaining the Hepp bound alone.

## Additional research

The [uniform crossings argument](uniform-crossings.md) was developed during the final review and is **outside the Hexagon submission**. For fixed supports and distinct normalized measures, there is a bound depending only on the supports on the number of positive intersections of each pair of continuous transforms. The proof uses definable integration, uniform finiteness and Rolle’s theorem. It supplies neither a numerical value for the bound nor a bound on the number of discrete coincidences.

The [research roadmap](../hepp-bound/followup/research.md) identifies next steps, including constructive bounds and certified recurrences for the eight-loop comparisons.

## Reproducibility

Run these commands from this directory with Python 3.10 or later and SciPy. The reference run used Python 3.14.4 and SciPy 1.16.3. Keep assertions enabled. The scripts use exact integers and rational arithmetic for the combinatorial tests. Floating-point quadrature and scaled asymptotic comparisons are diagnostics.

~~~sh
sha256sum -c SHA256SUMS
python3 checks/check.py
python3 checks/adversarial.py
~~~

Compare with the [basic output](checks/expected.txt) and [additional output](checks/expected-adversarial.txt). The final digits of floating-point results may vary by platform. To rebuild the paper in a fresh directory with TeX Live and latexmk, run

~~~sh
build=$(mktemp -d)
latexmk -norc -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error -outdir="$build" sparse.tex
~~~

The text is primarily AI-generated. The contributor reports that no part has been checked and understood by a human. The proofs have not been formally verified.
