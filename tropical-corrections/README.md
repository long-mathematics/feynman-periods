# Rank sequences and tropical corrections to the Hepp bound

Christopher D. Long · Submitted to Hexagon · 15 December 2026 UTC · `2612.02241v1` · [Submission record](submission.md)

[Paper, 17 pages](tropical.pdf) · [LaTeX source](tropical.tex) · [Literature comparison](LITERATURE.md) · [Mathematical audit](REVIEW.md) · [Final review](final-review/FINAL-REVIEW.md)

## What do rank sequences determine?

Order the edges and record a one whenever the next edge increases the rank, a zero otherwise. Derksen’s invariant counts how often each word occurs over all orders. Panzer showed that these counts determine the unit-index Hepp bound. We ask how much more they tell us about the integral near the tropical limit.

Let $M$ have $m$ elements, rank $h$, basis polynomial $B_M$ and $\lambda=m/h$. Fix one variable to one. For $\lambda r(U)>|U|$ on every nonempty proper subset, the paper studies

$$
J_M(s)=s^{m-1}\int_{x_{e_*}=1,\ x_e>0}
\frac{\prod_e x_e^s}{B_M(x)^{\lambda s}}
\prod_{e\ne e_*}\frac{dx_e}{x_e}.
$$

For a graph with $m=2h$, $J_M(0)$ by continuity is the Hepp bound and $J_M(1)$ is the physical period. **For binary matroids the word counts determine every coefficient of $J_M$ through degree five, and this is sharp even for graphs.** The 18-loop deletions in the [earlier counterexample](../hepp-bound/) have identical word counts, yet in identity-minus-transposition order

$$
J_+(s)-J_-(s)=\frac{8454272}{3}\zeta(3)^2s^6+O(s^7).
$$

The coefficient is for the difference of $J$ before division by the common Hepp bound. It gives the sign near zero. The [comparison at one](https://hexagonmath.org/2612.01992v1) uses a separate argument.

## Where to find the results

| Part | Result |
| --- | --- |
| Sections 2–3 | A convergent expansion by consecutive minors, an explicit local remainder estimate, the universal quadratic term and a rank-word formula for the cubic term. The order bound in (2.3) is a lower bound, since a contribution may vanish identically. |
| Section 4 | For the cyclic three-terminal self-gluings considered there, the sixth coefficient of the difference is $(32/3)\zeta(3)^2(A_D-A_S)^2$. The two signed counts distinguish doubled and subdivided paths. |
| Section 5 and Appendix A | Two proofs of Lemma 4.1. Section 5 cancels the poles of an alternating Mellin sum. Appendix A differentiates once per edge in log coordinates, leaving only absolutely convergent integrals. |
| Section 6 | The exact half-graph weights are $A_D=23395/9$ and $A_S=28021/9$. Their difference is $-514$. |
| Section 7 | All 40 deletions of the four eight-loop completions agree through cubic order within the proposed pairs. Both period identities at $s=1$ remain open here. |

The [preliminary note](../hepp-bound/followup/tropical.md) explains the original six-element obstruction to linear inversion. The paper establishes that the discrepancy survives integration. The [research roadmap](../hepp-bound/followup/research.md) identifies open comparisons.

## Reproduction

Run from this directory with Python 3.10 or later and assertions enabled. Only the optional quadrature requires NumPy. The supplied `.txt` files record the expected outputs. Floating-point results may vary slightly.

~~~sh
sha256sum -c SHA256SUMS
python3 checks/rotor.py
python3 checks/triples.py
python3 final-review/terminals.py
python3 checks/local.py
python3 checks/ray.py
python3 final-review/faces.py
python3 checks/cubic.py
OPENBLAS_NUM_THREADS=1 python3 checks/local.py --quad
~~~

The [component matching](checks/rotor.py), [unordered triples](checks/triples.py) and [terminal partitions](final-review/terminals.py) computations use different ways to identify the signed counts. The [face and moment check](final-review/faces.py) verifies all four local cases and both coefficient tables. The quadrature in [local.py](checks/local.py) is a diagnostic. The [cubic check](checks/cubic.py) uses unordered blocks and can be compared with the [earlier rank-word computation](../hepp-bound/followup/eight.py).

Build the paper with TeX Live and latexmk.

~~~sh
build=$(mktemp -d)
latexmk -norc -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error -outdir="$build" tropical.tex
~~~

The [final review](final-review/FINAL-REVIEW.md) documents the 14-page draft. The submitted version incorporates the wording correction and its [standalone alternative proof](final-review/alternative-proof.pdf) as Appendix A. The review and verification programs are repository supplements.

The manuscript is primarily AI-generated. The contributor reports that no part has been checked and understood by a human. No formal verification is claimed.
