# Public literature and data check

14 December 2026

**Finding.** I found no other public proof of a counterexample to [Panzer's Conjecture 1.2, p. 34](https://ems.press/content/serial-article-files/39461#page=4) in its stated four-dimensional primitive \(\phi^4\) setting. This is a search result, not a guarantee of priority. In particular, I did find earlier published examples that test stronger combinations of invariants than the originally cited social post suggests.

## Three earlier pairs

Vishal Singh Baraiya, [Zenodo v1.1, 26 November 2026](https://doi.org/10.5281/zenodo.24560046), [repository with code, data, numerical logs and Lean files](https://github.com/vixhal-baraiya/hepp-martin-conflict/tree/24fa0a70feca923deef28c3562882efc9ad4607e), reports three 13-loop pairs. The original manuscript's 13-loop example is exactly pair 3, down to the vertex labels. The repository's [statement of the result](https://github.com/vixhal-baraiya/hepp-martin-conflict#result) and [discussion of the numerical uncertainty](https://github.com/vixhal-baraiya/hepp-martin-conflict#which-conjecture-fails) distinguish the incompatibility of conjectures from a proof of different real periods. The reported Monte Carlo difference on pair 3 is \(0.18\pm1.42\). I did not rerun these Monte Carlo estimates or audit the Lean implementation.

I independently recomputed the exact Hepp bounds, first two Martin invariants and mod-3 residues from [the six graph records](https://github.com/vixhal-baraiya/hepp-martin-conflict/blob/24fa0a70feca923deef28c3562882efc9ad4607e/data/graphs.json). I also tested connectivity after up to three vertex deletions and counted circuit partitions to compare the ordinary Martin polynomials. The last column below comes from this additional calculation.

| Pair | Common Hepp bound | First Martin values | Doubled-edge Martin values | \(c_2^{(3)}\) | Ordinary Martin polynomials |
|---|---:|---|---|---|---|
| 1 | 318225505609903/145800 | 79588 each | different | 0, 0 | equal |
| 2 | 64887321751/25 | 73720 each | different | 2, 2 | different |
| 3 | 5237427787193/1944 | 71544, 71604 | different | 1, 0 | different |

For pair 1 the common numbers of transitions producing 1 through 7 circuits are 5148736, 6038428, 2586836, 521385, 51291, 2204 and 27. Their sum is \(3^{15}\). The recursion pairs the four distinguishable stubs at the next vertex in all three ways. A lone loop can close as its own circuit once or splice into the other two stubs in two ways. Two loops at a vertex form two circuits once or one circuit twice. The complete check and all six distributions are in **thirteen/check_all.py** and **verified.txt**.

**Implication for the manuscript.** A Hepp collision accompanied by equality of the ordinary Martin polynomial already occurs in publicly released data. The contribution to emphasize is the analytic proof of strict inequality of the real periods at 18 loops, together with the rank sequence bijection and the classification on this gluing family. The three earlier pairs and the 107-loop conditional construction should not be counted as unconditional disproofs.

## Other checks

- I examined the titles returned by the [INSPIRE citation query](https://inspirehep.net/literature?q=refersto%3Arecid%3A1751121) (46 records) and [OpenAlex citation query](https://api.openalex.org/works?filter=cites:W2969599943&per_page=100&select=title,doi,publication_date,id) (51 records) for Panzer's article. The lists overlap. Searches also covered arXiv, the INSPIRE full-text index, DataCite, Zenodo, GitHub repository descriptions and READMEs, GitHub issues and indexed public web discussions. Terms included variants of “Hepp bound”, “Hepp period”, “Hepp-period identity”, “Martin sequence”, “Feynman periods”, names of the authors and exact numbers from the pairs. These are searches of public records, not an exhaustive review of every paper, repository and social platform.
- In Matas Danilaitis's [12-loop data](https://doi.org/10.5281/zenodo.24182599), I grouped all 81,305 rows of **martin_hepp_12loops.txt** by the recorded Hepp residue and separately by the recorded pair of Martin values. Both partitions coincide, with 55,546 classes. The modulus for the Hepp and doubled Martin entries is \(2^{61}-1\). This cannot establish equality of real periods or a minimum loop order.
- In Danilaitis's [five-twist data](https://doi.org/10.5281/zenodo.24290673), I compared the two rational Hepp columns in **fivetwist_pairs.tsv**. All 120 rows agree, including all seven tagged as having a \(\phi^4\) target. These checks concern the published tables, without independently recomputing the entire census.
- The [five-loop counterexample in section 1.6 of Recursive computation of Feynman periods](https://doi.org/10.1007/JHEP08(2022)291) concerns cubic theory in six dimensions. It does not answer the four-dimensional question.

The searches can miss an unindexed manuscript, a private circulation, a new posting, or work under unrelated terminology. No claim of first discovery or minimum loop order is recommended.
