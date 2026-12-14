# A paired Monte Carlo check at 18 loops

The estimator here uses conductances and tree polynomials. It does not use the square identity, Mellin coefficients or the sign of the predicted difference. For the general tropical sampling approach see [Borinsky, Tropical Monte Carlo quadrature for Feynman integrals](https://arxiv.org/abs/2008.12310). The implementation here samples a hierarchy of vertex subsets and averages over terminal labels.

## Results

The main run comprised 1,024 batches of 1,000,000 samples. The random engine was mt19937_64 with one seed per batch starting at 20261214. The standard error is the sample standard deviation of the batch means divided by the square root of the number of batches.

| Quantity | Mean | Estimated standard error |
| --- | ---: | ---: |
| Parallel | 324547.309651 | 76.2697 |
| Swapped | 324546.958524 | 76.2805 |
| Parallel minus swapped, paired | 0.351127 | 0.250404 |
| Parallel using the unaveraged estimator | 324555.710632 | 80.1195 |

The first two quantities are strongly correlated. The third row uses the difference on each draw before averaging. The observed difference is 1.40 standard errors above zero. A normal approximation would give a 95% interval of about −0.14 to 0.84. The errors here are statistical estimates, without a bound on systematic error or a rigorous coverage guarantee. The run does not resolve the sign. A preliminary trial with 96 batches of 10,000 draws starting at seed 54 was used for testing and is excluded from the table.

## Reproduction

From the hepp-bound directory, with a C++20 compiler and OpenMP, run

~~~sh
g++ -std=c++20 -O3 checks/test_sample18.cpp -o test_sample18
./test_sample18
g++ -std=c++20 -O3 -fopenmp checks/sample18.cpp -o sample18
OMP_NUM_THREADS=20 ./sample18 1024 1000000 20261214
~~~

The recorded output is in [numerical-output.txt](numerical-output.txt). The arguments are the batch count, draws per batch and first seed. Run with arguments 96 10000 54 for the quick trial. The tests and production program use roughly 350 MiB each. The exact checks in run.sh are separate.

## How the samples are drawn

Write $a_e=1/x_e$ in the period and Hepp integrals. Let $T$ be the sum of spanning tree products in the conductances and $M$ the largest such product. The reciprocal Jacobian cancels the common monomial factor of the graph polynomial. The period and Hepp integrands are $T^{-2}$ and $M^{-2}$ relative to the same projective measure. Sample from $M^{-2}/H$ on the parallel graph. The ordinary estimator is $H(M/T)^2$.

Use Kruskal's algorithm in decreasing conductance order. For each non-singleton cluster $S$ of its binary merge tree, denote the children by $A,B$, the number of edges between them by $c$, and the joining conductance by $b_S$. Ties have measure zero. One of the $c$ edges is maximal and has conductance $b_S$. All others crossing that split can vary independently between zero and $b_S$. Indeed, at the time they could be processed their endpoints are already connected. Conversely, these constraints together with strictly increasing merge values from parent to child produce exactly that hierarchy. Different orders of unrelated merges require no further restrictions.

Choose the final merge value as the projective scale, $b_V=1$. The Jacobian from the crossing edges at each split contributes $b_S^c$ in logarithmic merge coordinates with ordinary Lebesgue measure for the other $c-1$ edge fractions. The tree weight contributes $b_S^{-2}$. For each non-root merge introduce $q_S=b_{\mathrm{parent}(S)}/b_S$. The logarithmic Jacobian is one. Summing powers over all merges inside $S$ gives $q_S^{w(S)}$ against $dq_S/q_S$, where $w(S)=2(|S|-1)-e(S)$ and $e(S)$ counts its induced edges. Thus the merge has mass $1/w(S)$ and $q_S$ is sampled as $U^{1/w(S)}$ for uniform $U$ in $(0,1)$.

The vertex recurrence of Appendix A now samples the children with probabilities proportional to $c\,h(A)h(B)$, taking the joining edge uniformly and all other crossing fractions independently uniform. The floating-point recurrence is checked against the exact Hepp value before sampling.

## Why averaging over six terminal permutations works

Use common edge coordinates for both blocks after deleting terminal 0. Write $T_\pi,M_\pi$ for their two tree functions for a gluing of the remaining three terminals. For each parity $b$ form the estimator

$$
Z_b=2H\frac{\sum_{\pi\text{ of parity }b} T_\pi^{-2}}{\sum_{\pi\in S_3} M_\pi^{-2}}.
$$

First, the even and odd sums of $M_\pi^{-2}$ agree pointwise. To see this, eliminate each internal vertex of a block by selecting its largest incident edge and contracting it, retaining the maximum among parallel edges. The maximum spanning tree cut property permits every such contraction, and the factors collected are independent of the terminal gluing. Each block reduces to a weighted triangle, allowing zero weights for absent edges. For the purpose of maximizing the weight of a tree of the union, the weakest edge of one triangle can be raised to the middle weight. If a maximizing tree uses that edge, removing it leaves a cut crossed by at least one of the other two edges at no smaller weight. Thus the maximum is unchanged. The modified triangle has two equal weights, so an odd transposition of its labels preserves it. This pairs even and odd maxima, including multiplicities.

Second, $Z_b$ is unchanged by cyclic relabeling of the second block, which is an actual graph automorphism. Its expectation under the parallel density therefore equals its expectation under the average of the three even densities. These are projective integrals, so an edge permutation that changes the edge used to fix scale is allowed. By the pointwise identity the averaged density equals $\sum_{\pi} M_\pi^{-2}/(6H)$. Multiplication by $Z_b$ gives the average of the three period integrands of parity $b$. Within each parity they have the same integral by rotation. This establishes the two expectations.

The implementation evaluates $T$ by eliminating each interior with a Laplacian Schur complement and accumulating its pivot factors. It evaluates $M$ by the contractions above. The two resulting triangles can then be combined in all six ways. The direct test compares 3,000 draws across all six gluings with full-graph Kruskal and a separate long-double Laplacian reduction eliminating the terminals first. It checks the parity identity, both estimators and the unaveraged parallel estimate. The direct test uses the same sampler. It tests the weight calculation, not the sampling distribution itself.
