# The irreducible pair at 13 loops

These two completions have the same Hepp bound, different Martin invariants, and different point-count invariants modulo 3. The computation gives a conditional counterexample to the irreducible Hepp-bound conjecture. The equality or inequality of their real periods is a separate question.

The graphs are given by the edge lists `A.txt` and `B.txt`. Vertices are numbered 0 to 14. Delete 0 for a graph with 14 vertices, 26 edges, and 13 loops. The C++ checker embeds the equivalent Nickel indices, where the slash-delimited fields in order from vertex 0 list that vertex's larger neighbors in hexadecimal.

| Completion | Hepp bound | Martin invariant | Martin invariant after doubling all edges | c₂ at 3 |
|---|---:|---:|---:|---:|
| A | 5237427787193/1944 | 71544 | 268222963836147204096 | 1 |
| B | 5237427787193/1944 | 71604 | 268261011285444919296 | 0 |

## Reproduction

From the extracted directory, use Python 3.10+ with the standard library and assertions enabled. The Python run used about 82 MiB of RAM and 2.5 seconds. It reads the edge lists. See `verified_python.txt` for the result.

```sh
python3 check13.py
```

For a second check using independent algorithms for H and the first Martin invariant, run

```sh
g++ -O3 -std=c++20 check13.cpp -o check13
./check13
```

The C++ checker needs a C++20 compiler supporting GCC bit builtins and the Boost.Multiprecision header. The observed run used about 3.1 GiB of RAM and 12 seconds. The transcript is in `verified.txt`. No external data are read.

## Why the checks suffice

Each checker verifies degree four and tests every vertex subset having at least two vertices on each side for a cut of size below six. It also checks that every deletion of at most three vertices is connected. Thus both graphs are completed primitives and are irreducible.

### C++ edge-subset calculation

For the vertex deletion, let F be an edge subset and r(F) its graphic rank. A rollback forest computes w(F) = 2r(F) − |F|. All nonempty proper subsets have positive w, and the full set has w = 0. The Hepp bound is the sum over edge orders of the product of 1/w(F) for all nonempty proper prefixes, by [Panzer's Hepp sector formula](https://arxiv.org/abs/1908.09820). Group the permutations of F by the last edge. The exact recurrence starts at D(∅) = 1, sums the values for all one-edge deletions, and divides by w(F) except at the full set.

At size k, the weight is at most min(k,26−k) and has the parity of k, since it takes steps of size one from zero back to zero. The integer recurrence clears the least common multiple of all such positive weights at each level. The product of all these scales is 1318765982806463375752888320000000000000. Its product with 26! is less than 2^219, bounding all intermediate values since the unscaled contributions are at most one per permutation. The 256-bit integer calculation therefore has no overflow.

The first Martin invariant counts unordered pairs of complementary spanning trees. A subset of this deletion has w = 13 if and only if it is a spanning tree. Requiring the first edge in one member of the pair prevents double counting. For doubled edges, use the Martin recursion at an arbitrary vertex of degree eight. Pair the eight distinguishable half-edges, discard loops, join the paired endpoints, and delete the vertex. Edge multiplicity above four implies a vanishing answer, since it forces a loop at an endpoint under every pairing. Stop with value one on the loopless three-vertex graph. The number of recursion histories is at most 105^12, safely below 2^256. Memoization preserves the sum. For either completion G, the second Martin invariant divided by 9 reduces modulo 3 to c₂ of G minus a vertex. These steps use [Panzer and Yeats, Definition 1.1 and Theorems 1.3 and 1.8](https://arxiv.org/abs/2304.05299).

### Python vertex-subset calculation

The faster calculation uses the flat flags in [Panzer, Proposition 3.14](https://arxiv.org/abs/1908.09820). Let e(S) count induced edges. Put h(S)=1 on singletons and zero on disconnected subsets. On larger connected sets use

    h(S) = sum over unordered bipartitions A,B of S of
           (e(S) − e(A) − e(B)) h(A) h(B) / (2(|S|−1) − e(S)).

At the full vertex set replace the denominator by one. The result is H.

To see this, each cover in a maximal flat flag merges two connected blocks. Its numerator is the number of edges between them. Group by the last merge A,B. All earlier merges interleave two flat flags internal to those two blocks. Write x_i and y_j for the successive denominator weights of the two flags, starting with x_0=y_0=0. Additivity of rank and edge count gives x_i+y_j at the combined stage. For fixed internal flags let W(i,j) sum the products of reciprocal denominators over interleavings of their prefixes. Then W(0,0)=1 and

    W(i,j) = (W(i−1,j) + W(i,j−1)) / (x_i + y_j)

with zero for negative indices. Induction gives W(i,j)=1/(x_1⋯x_i y_1⋯y_j). The intermediate weights are positive by primitivity whenever the corresponding prefix is nonempty. This proves the recurrence, including the case where either side is a singleton.

The Python program checks both Martin invariants by the pairing recursion, with degrees four and eight respectively. It uses arbitrary-precision integers and fractions throughout.

## Logical status

If equal periods imply equal c₂ at 3, the periods here differ. The same conclusion follows if equal periods imply equal first Martin invariants. Conversely, an implication from equal Hepp bounds to equal periods on irreducible completions would refute both of those predictions. See [Panzer and Yeats, Conjectures 1.10 and 6.5](https://arxiv.org/abs/2304.05299). The pair alone does not decide which conjecture fails.

## Provenance and attribution

The graphs studied here are pair 3 in [Vishal Singh Baraiya, version 1.1, 26 November 2026](https://doi.org/10.5281/zenodo.24560046). The original lead was a [public announcement](https://x.com/TheVixhal/status/2125992267689410746). The files A.txt and B.txt were identified independently in the underlying census. The file graphs.json is an unmodified copy of [Baraiya's six graph records](https://github.com/vixhal-baraiya/hepp-martin-conflict/blob/24fa0a70feca923deef28c3562882efc9ad4607e/data/graphs.json), CC BY 4.0. The new check_all.py recomputes all three pairs and also compares their ordinary circuit polynomials. See PRIORITY.md at the top level.

The edge lists are reformatted from Paul-Hermann Balduf, [Feynman periods in phi4-theory](https://doi.org/10.5683/SP3/NLEDGH), version 1.0, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). In [periods_13.csv.bz2](https://borealisdata.ca/api/access/datafile/719002), MD5 9473eb0afd76340ed5c7b104b3902e0d, use lines 477963 and 525621 after decompression, counting from one including headers. The quoted Monte Carlo estimates in these rows are 20696.30256 ± 5.30786 and 20699.62000 ± 5.50000, respectively. The uncertainties are one standard deviation and overlap. They do not certify separation.

The data provider requests references to [Balduf, JHEP 11 (2023) 160](https://arxiv.org/abs/2305.13506) and [Balduf and Shaban, JHEP 11 (2024) 038](https://arxiv.org/abs/2403.16217).
