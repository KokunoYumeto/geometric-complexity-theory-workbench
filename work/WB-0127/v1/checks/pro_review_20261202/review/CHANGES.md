# Hexagon version note

Version 2, reviewed 2 December 2026. The exterior-power criterion and the principal degree results are retained after a complete review of the submitted paper. Independent exact-cover computations reproduce the displayed cubic witness: 336 perfect matchings, 8,564,818 unordered factorizations, and absolute signed total 2690. The revision corrects the antecedent credit: results of Amanov and Yeliussizov already imply a weaker quadratic bound after restriction to symmetric tensors; the present construction improves its admissible range. The established Riemann hypothesis, combined with the explicit prime-interval theorem of Carneiro, Milinovich and Soundararajan, sharpens the upper bound to \(2^{2-D}n^2+O_D(n^{3/2}\log n)\). The revision supplies executable computation records and completely specified auxiliary examples, makes sign and hyperpfaffian conventions precise, replaces a repeated proof of Glynn's result by its exact source, and pins the cited versions and locators.

## Complete changes against the queued text

The identifiers below match the revision rows in [VERDICTS.tsv](../VERDICTS.tsv). Every source-diff hunk is mapped in [DIFF_COVERAGE.tsv](../DIFF_COVERAGE.tsv).

1. **C1-version-review-credit.** Advance the paper to Version 2, dated 2 December 2026; retain its title, CC0 declaration and historical attribution. Distinguish the authorship of Version 1 from this review. Add the actual reviewer identification, GPT-6 Astra Pro (OpenAI), and state that a separate mode and effort setting were not exposed by the runtime. Add the completed-check statement at the end of the paper.

2. **C2-priority-and-AY-antecedent.** Replace the materially false assertion that nothing more was known beyond the range of Bürgisser–Ikenmeyer's Proposition 3.24. State instead what that proposition leaves undetermined. Credit Amanov–Yeliussizov's exterior-power criterion and monotonicity at Theorem 8.4 and Corollary 8.5. Explain the checked consequence of their Corollary 8.5 and proof of Corollary 8.7: for even \(t\) with nonzero Latin-square parity difference, their degree-\(nt\) invariant restricts to a symmetric-form invariant nonzero on the power sum whenever \(n\le t\). This already gives a quadratic bound. Identify the present improvement as the enlarged range \(n\le2^{D-2}t\). This restriction argument is explicitly explained rather than attributed to a statement that the source does not make.

3. **C3-determinant-character-power.** Replace the unqualified statement that the determinant extends to the orbit closure by the assertion that an appropriate power of the determinant character extends regularly. Cite Bürgisser–Ikenmeyer, Theorem 3.4 and Section 3.1.

4. **C4-IK-size-condition.** Replace the vague reference to a similar size condition by the exact odd-degree hypothesis in Ikenmeyer–Kandasamy, Theorem 4.2:
   \[
   \binom{2(D-1)}{D-1}\ge2(n-1).
   \]
   State the change of notation from that source's variable count to \(n\).

5. **C5-quantitative-prime-bound.** Add to the abstract, Theorem 2(iii) and its proof the explicit finite bound, for \(N=\lceil2^{2-D}n\rceil\ge3\),
   \[
   e_D(n)\le n\left(N+\frac{22}{25}\sqrt{N+1}\log(N+1)\right).
   \]
   Apply Carneiro–Milinovich–Soundararajan, Theorem 5, at \(x=N+1\ge4\), using the established Riemann hypothesis. The resulting prime is odd and satisfies \(p-1\ge N\). Deduce \(e_D(n)\le2^{2-D}n^2+O_D(n^{3/2}\log n)\). Retain the original all-\(n\) bound, which also handles the small-\(N\) cases.

6. **C6-generic-invariant-bound-source.** Correct the justification of the lower bound for an arbitrary nonzero invariant, which need not be nonzero at the power sum. Use Bürgisser–Ikenmeyer, Corollary 7.2, and explain its counting interpretation. The central scalar action first makes \(m=Dd/n\) an integer; the corollary then gives \(d\le\binom mD\), hence \(n\le\binom{m-1}{D-1}\). The asserted growth order is retained.

7. **C7-hypercube-order-and-locators.** Specify lexicographic order within each slice when defining a Latin hypercube's sign. Index the hypergraph edges in the proof by the matching global lexicographic order. Ordering the collection of slices alone did not specify the signs of its bijections. Add Amanov–Yeliussizov, Corollary 7.9 and Proposition 7.14, and Li–Zhang–Xia, Section 5.

8. **C8-hyperpfaffian-normalization.** Qualify the identification of the signed unordered-factorization count with the hyperpfaffian by a fixed nonzero normalization factor. Cite Barvinok, Definition 3.4, and Ikenmeyer–Walter, Proposition 4.1 and the following discussion. Their normalization conventions differ; the nonvanishing equivalences are unchanged.

9. **C9-earlier-Dirichlet-GRH-status.** Identify the premise of the earlier Hessian–Cayley estimate specifically as GRH for Dirichlet \(L\)-functions and state that Alpöge's theorem discharges it. Explain that the present quadratic bound improves the earlier estimate. The review does not extend this theorem to other \(L\)-function classes and does not claim to have inspected the absent original Pro proof.

10. **C10-computation-provenance-and-companion.** Remove the unsupported assertion that the original power-sum programs and records are available in the named public workbench. Describe the independently written and executed revision programs accurately, and include their specified inputs, outputs, runners and execution receipts in [reproducibility/](reproducibility/). Record the direct-colour checks of the sign identity on small hypergraphs, including repeated-edge cases where both sides vanish. Preserve the workbench URL as a research-workbench reference.

11. **C11-FFT-source.** Supply Bürgisser–Ikenmeyer, Remark 3.13, as the exact spanning-contraction formulation of the first fundamental theorem used in the proof. Retain the checked contraction argument, including the vanishing when one symmetric factor meets a determinant twice.

12. **C12-latin-source-locators-and-scope.** Locate the column-sign formulation at Huang–Rota, Section 3, Remark on p. 234, and Bürgisser–Ikenmeyer, Proposition 3.25. Locate the prime-minus-one and prime-plus-one results at Glynn, Section 3, Theorems 3.1–3.2, and Drisko, Theorem 9. Locate the coverage of all even orders through 118 at Juenemann, Corollary 8.1, and identify orders 94 and 118 as computer-assisted cases. Give the precise Bürgisser–Ikenmeyer locator for the order-four Latin-cube computation.

13. **C13-Glynn-known-result-shortening.** Retain the lemma \(A(p-1)\equiv1\pmod p\). Replace the valid but repeated proof with the ordered-permutation coefficient calculation following Glynn's Theorem 3.1. Identify \(A(t)\) with the coefficient of \(\prod_{i,j}X_{ij}\) in \((\det X)^t\); this ordered normalization introduces no extra factorial.

14. **C14-specified-auxiliary-examples.** Replace the five auxiliary numerical claims whose input hypergraphs were absent with reproducible examples defined as the first \(n\) displayed groups of four triples, reading each physical table row from left to right. Two independent exact-cover implementations agree on the following results:

   | \(n\) | Unordered factorizations | Absolute signed total |
   |---:|---:|---:|
   | 11 | 1 | 1 |
   | 15 | 1 | 1 |
   | 18 | 149 | 13 |
   | 20 | 78,366 | 104 |
   | 21 | 383,273 | 599 |

   These specified fixtures replace the unspecified old examples. They do not establish that the old numbers were false for their undisclosed inputs.

15. **C15-bibliography-versions-and-authorship.** Add the operative Alpöge and Carneiro–Milinovich–Soundararajan entries. Add Nils Juenemann's authorship and the dated Hexagon v1 locator, 29 November 2026. Pin Amanov–Yeliussizov v2, Bürgisser–Ikenmeyer v2, Ikenmeyer–Kandasamy v1, Ikenmeyer–Walter v2, Li–Zhang–Xia v5 and Matomäki–Maynard–Shao v2. Identify the Glynn author manuscript dated 20 January 2010 as the version used for its theorem locators. The source ledger distinguishes actual retrieved bytes from source passages opened without a downloadable byte copy.

16. **C16-optimality-question-label.** Add the stable label “ques:optimal” for precise statement and event tracking. Preserve the question's open status, its \(k=1\) case and the scope of its conditional consequence.

17. **C17-groups-versus-rows.** Describe the displayed partitions as 22 groups of four triples rather than 22 rows. The typeset table has six physical rows. The 88 triples, their order and the main cubic witness are unchanged.

## Retained cubic result and named review dispositions

**M1-cubic-certificate — hold.** The 88-edge witness remains intact. Independent computations recover 336 perfect matchings, 8,564,818 unordered factorizations and absolute signed total 2690. Permuting colours preserves the sign because there are twelve vertices, so the invariant evaluation is \(\pm22!\cdot2690\ne0\). The checked exterior-power criterion and lower bound give \(e_3(n)=4n\) for \(11\le n\le22\).

The three supplied CHANGES.tsv rows are all disposed of in [VERDICTS.tsv](../VERDICTS.tsv). “E_CXA_08_POWERSUMS-diff” and “none” are accepted as packaging/provenance records only: the original Pro source was not present, and no comparison with that absent source is asserted. “E_CXA_08_POWERSUMS-fullreview” is revised because the complete present paper required the changes above. Each actual repair C1–C17 is marked revise.

## Review evidence and exact revision

The principal evidence is [VERDICT_PROOFS.md](../VERDICT_PROOFS.md), [math_audit.md](../math_audit.md), [REFINEMENT_CHECK.md](../math/REFINEMENT_CHECK.md), [AY_RESTRICTION_CONSEQUENCE.md](../source_audit/AY_RESTRICTION_CONSEQUENCE.md), [SOURCE_AUDIT.md](../source_audit/SOURCE_AUDIT.md) and [COMPUTATION_REVIEW.md](../computations/COMPUTATION_REVIEW.md). The revision includes [paper.tex](paper.tex), [paper.pdf](paper.pdf), [against_ours.diff](against_ours.diff) and the original computation companion.

The final reviewed paper.tex has SHA256:

    4ede7a4e440699197972f9ff3d668ab258dab51caa15132b4c2f00012a7ec946

Targeted separate-instance checks preceded insertion of the substantive refinements, and the final citation receipt binds its checks to this exact source hash. The source-byte ledger records original URLs, versions, locators, retrieval limitations and hashes only where actual bytes were obtained. Third-party source copies are excluded from the deliverables; missing provenance is not supplied by conjecture.
