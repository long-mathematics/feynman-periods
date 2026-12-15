# An irreducible counterexample to the Hepp-bound conjecture

Christopher D. Long · Published on Hexagon · 14 December 2026 · [2612.01992v1](https://hexagonmath.org/2612.01992v1) · [Publication record](submission.md)

[Paper](hepp-bound.pdf) · [LaTeX source](hepp-bound.tex) · [Mathematical review](REVIEW.md) · [Prior work](PRIORITY.md)

The paper studies [Panzer’s Conjecture 1.2](https://ems.press/content/serial-article-files/39461#page=4) for primitive four-dimensional $\phi^4$ graphs. The main example uses two copies of a four-terminal block. Swapping two terminals preserves the Hepp bound but changes the period.

| Loop order | Result | Where to look |
| --- | --- | --- |
| 18 | The parallel gluing has strictly larger period than the swapped gluing. Both have Hepp bound $11453861079557697988/1771875$. | Sections 2–6 and [graph files and checks](checks/) |
| 13 | The three pairs of [V. S. Baraiya](https://doi.org/10.5281/zenodo.24560046) have equal bounds and distinct doubled-edge Martin invariants within each pair. The squared extended graph permanent modulo 7 also separates all three pairs. Their period comparisons remain open here. | Section 7 and [all six graphs](thirteen/) |
| 107 | The two products have equal bounds. Period separation uses the point comparison hypothesis. | Appendix B and [graph files](graphs107/) |

Across the 24 gluings, the ordinary Martin polynomial distinguishes whether the gluing fixes terminal 0. The period distinguishes parity. Together these tests pick out the four isomorphism classes. See Section 6.3 and [the circuit enumeration](checks/circuits.py).

[Paired numerical check](NUMERICS.md) · [Output](numerical-output.txt). The estimated period difference was 0.351 ± 0.250 (one estimated standard error). This check is inconclusive about the sign.

The 18-loop proof is independent of the 107-loop hypothesis. Appendix A gives the finite calculations. The [review](REVIEW.md) describes the AI-assisted checks and the analytic steps that merit independent review. The text is primarily AI-generated. The contributor reports that no part has been checked and understood by a human.

## Follow-up notes

The [sparse reconstruction paper](../sparse-reconstruction/) shows that under the strict rank inequalities, any infinite subsequence of Martin values with known indices determines the full Mellin family.

These AI-generated notes are separate from the Hexagon paper.

[Research priorities and proposed papers](followup/research.md) ranks the analytic, combinatorial and arithmetic projects and lists the open steps for each.

- [Sparse uniqueness](followup/sparse.md) extends the reconstruction argument to positive Laurent polynomials with specified support conditions. This limits the possible coincidences of the Mellin families for all three 13-loop pairs.
- [A divisibility obstruction at 3](followup/diagonal.md) gives a polynomial example outside the graph class and a proof covering every multiplier in the test.
- [Reconstruction from the Martin sequence](followup/) gives a proof of the equivalence with equality of the full Mellin family and a deduction for the five-twist. The note credits the earlier announcement by Panzer and Yeats with Brown.
- [Tropical corrections](followup/tropical.md) explains the universal quadratic term and checks the cubic coefficient for all 40 vertex deletions of the four completions in two conjectured eight-loop identities. Equality at the physical parameter remains open here. For the 18-loop pair, the rank-sequence argument gives agreement through fifth order at the tropical limit.

To reproduce the follow-up computations separately, run the following from this directory with Python 3.10 or later.

~~~sh
(python3 followup/local.py && python3 followup/eight.py && python3 followup/diagonal.py) > actual-followup.txt
diff -u followup/checked.txt actual-followup.txt
~~~

## Reproduce the finite calculations

Run from the `hepp-bound/` directory on a Unix-like system with Python 3.10 or newer, g++ with C++20 support, and the Boost.Multiprecision headers. No external Python packages, network access or mathematical solver are required. The reference run used Python 3.14.4 and g++ 15.2.

~~~sh
sha256sum -c SHA256SUMS
sh run.sh > actual.txt
diff -u verified.txt actual.txt
~~~

The script checks the graph files and exact numbers using assertions. It writes transient files in a private temporary directory. The expected last line is “All finite checks passed.” Small differences in the order of printed data across Python versions can be checked against the assertions. The exact checks in run.sh do not evaluate Feynman periods numerically or formally verify the analytic argument. The optional Monte Carlo programs are run separately.

To build the paper use a TeX Live installation with latexmk, pdfLaTeX and TikZ.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error hepp-bound.tex
~~~

## Contents

- **checks/block.txt**, **parallel.txt** and **swapped.txt** in the same directory list unordered edges in decimal. The terminal order is 0, 1, 2, 3. Letters A and B in the paper mean 10 and 11.
- **checks/verify_block.py** reconstructs the cut table, symmetry and path counts. **check_ope.py** checks the harmonic path calculation. **audit.py** recomputes the endpoint contributions from ordered radii, checks the data against the C++ block and verifies the 13-loop relabelings.
- **checks/check18.cpp** computes the bound after deleting 0 and again after deleting 4 in both completions by the vertex recurrence. **check_martin.py** checks the duplicated-edge invariants. The default script includes the prime-five calculation.
- [checks/permanent.py](checks/permanent.py) compares integer coefficient extraction with finite-field sums at 3, 5 and 7 for all four pairs. It also checks all 24 gluings modulo 7. The squared extended graph permanent modulo 7 classifies periods within this 18-loop family.
- **checks/appendix.py** checks the Appendix B block table, the triangles that survive the product and the Tate exponents.
- [thirteen/](thirteen/) contains the six graph records, a Python checker for all three pairs, and separate Python and C++ checks for pair 3. Its README gives sources, licenses and reproduction instructions.
- **graphs107/** contains completions and deletions. **checks/check107.py** rebuilds both chains, verifies cuts, and evaluates the fourteen distinct block bounds by edge subsets. **crosscheck.py** uses vertex subsets. For an optional provenance check, run the following command with the [Panzer–Schnetz ancillary file](https://arxiv.org/abs/1603.04289) and Panzer's table as separate local files.

~~~sh
python3 checks/crosscheck.py /path/to/Periods /path/to/HeppBoundsPhi4.txt
~~~

See the paper for source citations and the contributor and AI disclosure. The [checksums](SHA256SUMS) cover the paper, source, documentation, data, scripts and reference outputs in this directory.
