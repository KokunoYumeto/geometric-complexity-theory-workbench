# Independent referee record: coinvariant paper VI

**Referee event:** AI mathematical reproof and manuscript/code audit, not human peer review or formal verification. **Worker:** GPT-6 Astra (OpenAI). **Effort setting:** not exposed. **Date:** 1 December 2026 UTC. **Parent:** root manuscript worker. **Paper:** `deliverables/papers/SER_COMPLEXITY_I_GCT_VI_coinvariants.tex`.

## Scope and chronology

1. **BLIND_REPROOF:** Before opening any existing coinvariant manuscript, project proof, or project program, I independently proved the three supplied theorem statements and saved `BLIND_REPROOF.md`. The proof uses branching over the constant letter and Pieri, rather than the manuscript's alternant row-deletion proof.
2. **INDEPENDENT_CODE_BEFORE_READING:** I wrote `blind_symmetric_check.py` from scratch using Murnaghan–Nakayama, the coinvariant graded trace, and exact rational inner products. It tested all adjacent differences in all nonzero degrees for S_n, n=1,...,8, and found no negative multiplicity. Character orthogonality was checked exactly.
3. **MANUSCRIPT_REVIEW:** I read the original 412-line manuscript in full, then the revised 548-line version including all new material in lines 330–548, and finally every revised mathematical statement/proof and computation-description change in the final endpoint revision. The final source-format correction identified below was subsequently inspected and closed.
4. **NEW_INDEPENDENT_ENDPOINT_PROOFS:** The parent proposed D_n total degree n+1 without disclosing its proof. I independently derived the endpoint corrections and sent the proof before disclosure. I subsequently proved the same stronger bound for monotonicity and mixed-corner positivity. Full details are in `INDEPENDENT_D_ENDPOINT_ADDENDUM.md`.
5. **NEW_RESULT_DURING_REFEREE_REVIEW:** Examining the first type-A correction led me to prove effectivity and the corner assertions through ceil(n/2)+1, and monotonicity in that range for n>=2, while retaining the original constituent-wise identity range. This was discovered after manuscript reading, not a blind reproof. It is recorded in `INDEPENDENT_A_ENDPOINT_ADDENDUM.md`. A separate plethysm-audit worker independently derived the same effectivity endpoint, and the parent incorporated it. The final proposition and corollaries were read and checked.
6. **INDEPENDENT_FOLLOW_UP_IMPLEMENTATION:** I wrote `independent_bivariate_check.py` without copying project code. It compares exact Sn character inner products to Jacobi–Trudi models for every label n<=8, checking the refined range, first correction, monotonicity, and mixed coefficient positivity. For G(r,1,n), it compares exact colored Schur character series with the positive model for every multipartition with r=2,3,4 and n=1,2,3,4. All checks passed. The wreath checks share the classical colored Schur formula with the proof and are not an independent character-table derivation.
7. **CODE_REVIEW_AND_RERUN:** I read all 90 original lines of the self-contained exceptional-witness program and reran it. The exact matrix-based computation reproduced F4 multiplicities 102 versus 103, H3 9 versus 10, and H4 64 versus 65. This is a separate rerun and code audit, not an independently written exceptional-group implementation.
8. **PUBLIC_LITERATURE_AND_LOCATOR_AUDIT:** I independently opened the current public Gui arXiv v2 PDF/HTML, Gui–Xiong v3 HTML, Homan v1 HTML/current metadata, Szendroi v1 HTML/current metadata, MMPR v2 PDF/published metadata, Macdonald's book PDF, Chevalley's original paper PDF, and Geck's v2 HTML/current metadata. Broader public searches covered arXiv, journals, author pages, ECCC, MathOverflow, Zenodo, and Hexagon as described below.

## Final mathematical assessment

The original three principal theorems are correct. Every algebraic proposition, boundary correction, refined-range proof, monotonicity statement, and corner proof in the initial manuscript was checked and found correct. The incorporated D_n strengthening to n+1 is correct, including the delicate mixed-corner endpoint. The incorporated type-A strengthening to ceil(n/2)+1 is correct, including monotonicity for n>=2 and both corners; the constituent-dependent exact-model identity retains its original range. The exceptional counterexamples have a valid self-contained exact computational proof; its virtual-character norm-one test correctly establishes irreducibility. The initial bibliography had incorrect public Gui locators and omitted Homan's 2026 journal publication; these were reported to the parent and corrected. The final decomposition/trace locator cites (2.2)–(2.3).

No mathematical objection remains to the final proved assertions. The broader finite computation algorithms and completed Parts A–E output have been read in full. The two description/check-scope mismatches were corrected; the H3/H4 row-sum assertion and the parent's targeted exceptional replay ending [24, 0] were inspected. That targeted replay is a parent-run event, not an independently executed rerun by this referee. My independent implementation covers only the explicitly stated smaller ranges. The initial overly broad n=1 monotonicity sentence in my endpoint addendum was corrected following the parent's counterexample, as explicitly recorded in R10. No human has checked these proofs in this workflow.

## Referee points and response state

### R1. Public Gui locators — CLOSED

The initial manuscript cited Gui (2022), §5.1, equation (4), and equation (5). The public arXiv:2205.05408v2 PDF and HTML use §4.1 for Other Coxeter groups, equation (2.3) for the graded character, and equation (2.4) for duality. Conjectures 1 and 7 and Theorem 6 were already correct. The polynomial/coinvariant decomposition itself is equation (2.2); a citation covering both decomposition and trace should preferably say equations (2.2)–(2.3).

**Evidence:** https://arxiv.org/pdf/2205.05408v2 and https://arxiv.org/html/2205.05408v2 . The actual PDF, not merely its search snippet, was opened. **Parent response:** accepted; later text explicitly has §4.1 and (2.4). **Closure:** all substantive locator corrections are present, including (2.2)–(2.3) for the combined decomposition-and-trace sentence.

### R2. Homan publication metadata — CLOSED

Homan's current arXiv record links DOI 10.1080/10586458.2026.2727478. The publisher's indexed Experimental Mathematics latest-articles page states online publication on 17 September 2026. The bibliography initially listed only an arXiv preprint. Prefer the journal article with advance-online-publication status and retain the arXiv URL for accessible theorem locators.

**Evidence:** https://arxiv.org/abs/2602.21578 and https://www.tandfonline.com/action/showAxaArticles?journalCode=uexm20 . Direct publisher full-text access returned 403; the publication metadata was verified from the primary publisher's indexed page and the primary arXiv DOI field. Theorem 1.2 and Corollary 1.3, including total degree 19, were opened in full in v1. **Closure:** final bibliography inspected; it has Experimental Mathematics, advance online publication, the verified DOI, and the accessible arXiv URL.

### R3. Type-D endpoint is stronger — ACCEPTED AND INCORPORATED

The original n−1 bound is valid but unnecessarily weak. The exact relation B(q)=(1+epsilon q^n)D(q) gives D_j=B_j−epsilon B_(j−n) for j<2n. Through total degree n+1, the only new nonzero corrections to Delta are positive epsilon B_0 or epsilon B_1, and the pair (n,1) has cancellation. The same observation proves the improved monotonicity range. For the mixed corner, subtracting epsilon B_1 at (n,1) is safe because its multiplicity in K_B(n,1) is exactly 2, as proved from the bipartition ((1),(n−1)) model. The revised manuscript's endpoint proof matches the independently saved argument.

### R4. Invariant-degree input in exceptional certificates — CLOSED

The first witness program took the three invariant-degree lists as inputs. I recommended verifying them by averaging h_d over the enumerated groups through degrees 12, 10, and 30. Chevalley's theorem gives exactly rank many polynomial generators, so coefficients through the listed maximum identify all degrees. The parent added that check and the revised manuscript explains it. **Closure:** I read the added Molien lines and reran the modified program. All checks passed through degrees 12, 10, and 30. The rerun is saved as `exceptional_rerun_with_molien.jsonl`.

### R5. Type-A first extra degree — CLOSED

Uniform effectivity improves to ceil(n/2)+1. The exact model identity still generally fails at the first extra degree, but its correction is absorbed by explicit positive Schur summands. The accompanying monotonicity extension for n>=2 and mixed/top-corner extensions are also proved in the addendum. The n=1 monotonicity exclusion is necessary; see R10. Keep this logically separate from the unchanged constituent-dependent exact formula. **Parent response:** a separate plethysm-audit worker independently derived the same effectivity endpoint without seeing this addendum; the parent accepted it. **Closure:** final Proposition `prop-vi-extra-degree` and the accompanying main theorem, monotonicity, and mixed/top-corner statements/proofs were read. The three exceptional label families and the positive summands absorbing their corrections are correct, including m=1.

### R6. Broader finite checks — SOURCE AND OUTPUT AUDIT COMPLETED

The revised section claims all-degree nonnegativity for S_n up to 22; B_n for 3<=n<=12; D_n for 4<=n<=12; E6,E7,E8; formula checks for n<=10 in type A and n<=6 in type B; and all-n positivity through total degree 20 via finite checks n<=38 plus the algebraic bound. These are well-posed finite claims, and the CRT bound stated in the paper is mathematically sufficient. I read all 728 lines of the delivered checker and its completed Parts A–E output. The border-strip bitset recurrence, ordinary and signed-cycle class weights, quotient trace recurrence, CRT/Garner reconstruction, degree enumeration, Frobenius Schur evaluation, and total-degree-20 truncation are correct. For type D, the aggregation of split class pairs and the sum of split irreducible characters is valid because each graded quotient extends to B_n and the two multiplicities coincide. The fixed-width integer multiplication in Part E has an explicit absolute-sum bound below 2^62; modular dot products stay below 2^53. The output supplies completed success records for every main finite range. Part F's optional n=5 Omega computation was still running when inspected; the paper uses only the independently checked n=3 obstruction. These broad checks must not be described as independently reimplemented by this referee. My independent all-degree character computation covers only S_n through 8.

### R7. Honest review provenance — CLOSED FOR THE REVIEWED VERSION

The paper's method paragraph says a separate model instance subsequently refereed every argument. The mathematical, finite-computation, and new-section argument review is now complete for the version identified below. Distinguish: independent blind proof; new proof discovered during review; review of a supplied proof; independent implementation; rerun of an existing implementation; source/locator audit. This report uses these event types explicitly. No formal proof assistant or human check occurred here.


### R8. Part E algorithm description — CLOSED

The delivered checker computes Schur evaluations by the Frobenius character formula (s_lambda=sum_rho chi_lambda(rho)p_rho/z_rho), not Jacobi–Trudi. The initial text in the all-n degree-20 paragraph named Jacobi–Trudi. The underlying calculation is correct, but the description and locator should match the implementation. Macdonald I §7, (7.2) and the displayed identity after (7.6), printed pp.113–114, provide the relevant formula. **Closure:** final paragraph explicitly uses the Frobenius expansion and cites Macdonald I (7.2), (7.7). The equivalent displayed identity after (7.6) and the orthogonality identity (7.7) justify the expansion. The description now matches the program.

### R9. Noncrystallographic fake-degree row sums — CLOSED

The original H3/H4 branch verified integral nonnegative fake-degree coefficients and zero irrational parts, but did not check each fake degree sums to the corresponding character dimension, despite saying it did. The parent added that assertion and ran a targeted exceptional replay. This gap did not affect the new counterexamples, which were independently certified by the separate reflection-matrix witness program. **Closure:** inspected the identity-class selection and exact row-sum assertion at final program lines 366–367. The parent-run `SER_COMPLEXITY_I_GCT_exceptional_tables_output.txt` reports 24 checks, 0 failures, including the new H3/H4 assertions. I reviewed this output; I did not repeat that targeted run.

### R10. n=1 exception to the new type-A monotonicity endpoint — CLOSED

The first version of my A endpoint addendum mistakenly extended its monotonicity consequence to n=1. The parent detected the exact counterexample: R_1^A=C, so Delta(0,0)=1 and Delta(1,1)=0, although 0+0+2=ceil(1/2)+1. I corrected the addendum to n>=2 and explicitly retained this error/correction history. The effectivity theorem remains valid for n=1, and the actual corner theorem has only (a,b)=(0,0) because M=0. The final manuscript explicitly retains the n>=2 qualification and gives the n=1 counterexample in its proof. This closes the point.

## Detailed argument audit

The line references below refer to the first 412-line snapshot unless a revised line range is explicitly stated.

| Lines / result | Check performed | Finding |
|---|---|---|
| 42–55, definitions | Fixed-rank graded-piece convention, diagonal action, negative indices, semisimplicity, iteration to strong comparisons | Correct. Treat b=0 explicitly as done. |
| 57–78, type-A statement | Infinite graded GL2 model, total-degree bound, partition inequality, diagonal interpretation | Correct. Uniform bound is sufficient, not an optimal positivity threshold. |
| 80–111, wreath/type-D statements | Covariant color convention; empty alpha; r>=2; r(n+1) tail bound | Correct; improved D bound n+1 separately proved. |
| 129–165, row-deletion lemma | Alternant signs, exponents after deleting column k, finite-variable vanishing, infinite-zero extension, completion | Correct, including empty nu. |
| 167–201, exact multiplicity series | Tensor-space identification, Schur–Weyl, invariant Koszul factors, cancellation of pure powers, mixed generator weights | Correct. No GL2 action on the actual quotient is inferred. |
| 204–226, extraction and main proof | Telescoping two-row coefficients; all shifted coefficient degrees remain equal; lower bound on omitted shapes | Correct. |
| 229–238, S3 example | Direct decomposition and GL2 models | Correct: Delta(1,1)=trivial+sign. |
| 245–270, first correction | Unique minimal omitted label; tail absent when nu2>0; Schur vanishing for >2 rows; separate one-row collision | Correct. The one-row answer is −qt h_(n−1). |
| 272–285, refined range | Minimum tableau degree c(rho); row i has entry index>=i; row-constant filling attains it; nested omitted partitions | Correct; possible stronger tail estimates do not invalidate this conservative bound. |
| 292–330, colored truncation | Induction over color slots; regular sequence; weighted lower degree r(A−alpha2+1)+B; empty alpha | Correct. |
| 333–342, original D proof | B-stable quotient, epsilon twist, p regular, endpoint b=0 | Correct. It can be simplified to ideal agreement below degree n, but the stated exact sequence is valid. |
| 349–358, monotonicity | Injectivity of multiplication by the determinant polynomial generator; two distinct total degrees | Correct. |
| 361–380, top/mixed corners | Correct orientation after duality; determinant-square cancellation; weight versus Schur coefficient distinction; D restriction | Correct in the stated initial ranges. |
| Revised 337–355, D improvement | Exhaustive endpoint cases and cancellation | Correct. |
| Revised 362–371, D monotonicity improvement | Lower total degree<=n−1; upper correction effective | Correct. |
| Revised 393–402, D mixed improvement | xi label after color swap; no positive degree<4 after cancellation; cubic-linear contribution; coefficient 2 | Correct. |
| Revised 333–334, cyclic boundary | n=1 quotient C[x]/x^r; exact Delta=0; model S_(r,1) multiplicity 1 | Correct for every r>=2. The mixed summand has exactly one q^r t weight, since its second tensor factor must supply q. |
| Revised 423–481, exceptional proof | Exact matrix group enumeration, Newton recurrence, Z[phi] arithmetic, norm-one criterion, integer sums | Correct; original and updated Molien witness-program reruns agree; all degree checks pass. |
| Revised 506–526, polarized-invariant missing assertion | GL2-equivariant map; equivariant section by complete reducibility; degree induction for surjectivity; conditional cancellation; generator count | Correctly presented as an unestablished injectivity claim. The conditional implication is valid. Global generator dimension obstruction does not refute truncation. |
| Revised 528–541, Omega multiplication obstruction | Quotient presentation, bases, multiplication matrix, linear row relations | Independently checked: rows 1 and 4 equal rows 2+3, rows 2 and 3 independent; rank is 2. This only rules out this particular operator. |

## Final revision pass

- Main theorem and extra-degree proposition: the constituent-wise identity is unchanged; uniform effectivity is ceil(n/2)+1. The proof lists exactly the two-row even, two-row odd, and three-row odd exceptional labels. Its summands absorb the corrections for all m>=1.
- Type-A monotonicity: n>=2 appears in both statement and proof, with the necessary n=1 counterexample. Type-B and type-D endpoint statements retain their correct ranges.
- Mixed and top corners: the added type-A degree uses the genuine GL2 character of (1-qt)N at that degree. The delicate D endpoint subtracts one copy from a verified coefficient two.
- The missing polarized-invariant assertion remains explicitly unestablished. Its conditional consequence and the separate n=3 rank-two obstruction are correct.
- Frobenius description, exceptional row-sum assertion, Homan bibliography, and current Gui locators were checked in the final source.
- **R11, source-format gate:** the first final pass found one literal carriage return at TeX line 74 replacing the backslash-r in the right-ceiling command. This is a source-format defect in the main displayed uniform bound, not a proof defect. The parent restored the command and recompiled. I inspected the corrected source: no carriage return remains, and the intended right-ceiling command is present. R11 is closed. No manuscript file was edited by this referee.
- External PyCox input header was inspected: version 1r6p180, 27 January 2014, Meinolf Geck, GPL 3-or-later. This is source identification only; the mathematical table consistency checks are the ones described above. No external program was copied into this referee's delivery artifacts.

## Classical citation locators checked

| Citation | Verified locator and relevant content | Status |
|---|---|---|
| Gui (2022) | Conj. 1; Thm. 6; Conj. 7; (2.2) decomposition; (2.3) graded trace; (2.4) duality; §4.1 dihedral failures | Correct public locators recorded; initial three locators needed correction. |
| Gui & Xiong (2024) | Conj. 22 in arXiv v3; polynomial/exterior Lefschetz constructions; journal volume 657, 379–401; DOI 10.1016/j.jalgebra.2024.05.018 | Verified primary text and publisher metadata. |
| Macdonald (1995) | I (3.1), printed p.40, alternant | Verified. |
| Macdonald (1995) | I Appendix A (5.6), printed p.156; (7.2), printed p.160 | Verified Schur–Weyl tensor decomposition and Schur character. |
| Macdonald (1995) | I (5.12), printed p.73; preceding branching (5.9), printed p.72; Pieri (5.16), printed p.73 | Verified full relevant text including printed equation (5.12), p.73; preceding branching and Pieri checked separately. |
| Macdonald (1995) | I Appendix B (9.4)–(9.7), printed pp.177–178 | Verified wreath-product irreducible parametrization and characteristic. |
| Chevalley (1955) | Theorems A–B, pp.778–779; Lemma 3 and freeness argument pp.781–782 | Verified. A–B establish polynomial invariants, Hilbert series and regular representation; the paper derives graded trace from these and the symmetric-power identity. |
| MMPR (2023) | Thm. 1.7 in arXiv v2: total degree<=14 for A,B,C,D configuration representations, <=8 for M | Verified. Journal metadata 2023(5), 3885–3906, DOI 10.1093/imrn/rnab352. |
| Homan (2026) | Thm. 1.2 and Cor. 1.3, degree 19 | Verified; journal update discussed above. |
| Szendroi (2026) | Introduction (b)–(c), Theorems 3.2 and 3.4 | Verified degeneration and bigraded character; distinct from R⊗R. |
| Geck (2012) | §2, Design of PyCox; paper metadata 15, 231–256 | Verified; this is a software provenance citation, not itself proof of a particular loaded data file. |

## Literature screen through 1 December 2026

The mathematical novelty conclusion supported by this search is limited: I found no prior source proving these exact constituent-dependent positive models or the stated uniform wreath/type-D truncation ranges. An indexed search cannot certify universal novelty or that an open conjecture has not been solved in an unindexed source.

- **arXiv:** Current primary records/text for Gui 2205.05408v2, Gui–Xiong 2205.05420v3, Homan 2602.21578v1, Szendroi 2602.15017v1, MMPR 2104.00715v2. Queries included coinvariant+equivariant log-concavity, Schur multiplicity, and the exceptional type names. No competing positive-model result was located.
- **Journals:** Primary Journal of Algebra page for Gui–Xiong; Oxford IMRN page for MMPR; Experimental Mathematics publication listing for Homan. Homan's September 2026 publication was an actual update discovered in this audit.
- **Authors:** Rui Xiong's current publication page https://cubicbear.github.io/ was opened, and Tao Gui's institutional/public author entries were searched. No new coinvariant resolution was located. This was not correspondence with the authors.
- **ECCC:** Domain-restricted searches for coinvariant and log-concavity returned no relevant preprint. No claim is made that every ECCC record was enumerated.
- **MathOverflow:** Domain-restricted coinvariant/concavity and equivariant-log queries returned no relevant resolution. This was an indexed search, not an exhaustive site crawl.
- **Zenodo:** Domain-restricted coinvariant/equivariant/concavity searches returned no relevant resolution; unrelated equivariant matroid and representation records were excluded.
- **Hexagon:** Searched both coinvariant and equivariant-log-concavity terms. Opened the primary record for Darij Grinberg's *On a non-basis of the coinvariant algebra* (2609.00137v1), which concerns a proposed basis and not this positivity problem. Opened Suvrit Sra's *The q-Foulkes problem III* (2610.00724v1), which concerns graded plethysm maps, not these adjacent coinvariant tensor products. The indexed record *Polynomials over Symmetric Polynomials* (2609.00121v1) concerns classical freeness/regularity. Native Hexagon search/API requests returned inaccessible/403; this limitation is recorded rather than silently counted as an exhaustive search.

No theorem or proof in the present manuscript was attributed to these excluded adjacent-topic papers. No external source file was saved in a delivery directory; any retrieval files belong only in `external_not_for_delivery`.

## References used for this audit

Chevalley, C. (1955). Invariants of finite groups generated by reflections. *American Journal of Mathematics, 77*(4), 778–782. https://doi.org/10.2307/2372597

Geck, M. (2012). PyCox: Computing with (finite) Coxeter groups and Iwahori–Hecke algebras. *LMS Journal of Computation and Mathematics, 15*, 231–256. https://doi.org/10.1112/S1461157012001064

Gui, T. (2022). *On the equivariant log-concavity for the cohomology of the flag varieties* (arXiv:2205.05408v2). arXiv. https://arxiv.org/abs/2205.05408v2

Gui, T., & Xiong, R. (2024). Equivariant log-concavity and equivariant Kähler packages. *Journal of Algebra, 657*, 379–401. https://doi.org/10.1016/j.jalgebra.2024.05.018

Homan, B. (2026). Equivariant log concavity and the FI-sharp-module structure on H^i(Conf(n,R^d)). *Experimental Mathematics*. Advance online publication. https://doi.org/10.1080/10586458.2026.2727478

Macdonald, I. G. (1995). *Symmetric functions and Hall polynomials* (2nd ed.). Oxford University Press.

Matherne, J. P., Miyata, D., Proudfoot, N., & Ramos, E. (2023). Equivariant log concavity and representation stability. *International Mathematics Research Notices, 2023*(5), 3885–3906. https://doi.org/10.1093/imrn/rnab352

Szendroi, B. (2026). *The projective coinvariant algebra, Young invariants and bigraded coordinate rings of Segre embeddings* (arXiv:2602.15017v1). arXiv. https://arxiv.org/abs/2602.15017v1

## Completed computational audit details

- In `differences`, the first pair on each total-degree diagonal correctly has a zero predecessor (either b=0 or a=M), and successive rows subtract the immediately more unbalanced tensor product.
- Garner reconstruction uses pairwise distinct primes not dividing the group order. The order times maximal character dimension bound controls every exact adjacent difference, including the reducible split-character sum used in type D.
- The type-A bitset character algorithm is the standard beta-number rim-hook move: moving one occupied position by k adds a rim hook of size k, with sign determined by occupied intervening positions.
- The signed-cycle algorithm assigns each cycle to one of the two colors, multiplying the second-color contribution by the cycle sign, as required by the wreath-product characteristic formula.
- The all-n degree-20 calculation need only enumerate labels with tail size at most 20. The first-row term has no lower degree than its tail size, and every later deleted-row shape contains that tail, so omitted labels contribute zero in the truncation.
- The pure tail is included in Part E; its omission in Part D is valid because Part D stops at total degree n.
- The fixed-degree-20 stability cutoff n>=39 is correct from ceil(n/2)>=20. Adopting the improved endpoint permits a smaller cutoff, but does not invalidate retaining the original safe cutoff and existing n<=38 finite run.
- `ok` records failures rather than raising, so the final report/count, not process exit status alone, must be consulted. This is a reproducibility-interface observation, not a mathematical defect in a completed zero-failure output.

## Frozen completion record

**Frozen:** 1 December 2026, 09:16:56 UTC. All mathematical and source/code-description gates R1–R11 are closed for the files below. This referee reports no remaining objection within the stated scope. The literature screen has the access and coverage limitations explicitly recorded above. The separate output replay was inspected as a parent-run event; the self-contained exceptional witness program was independently rerun. No claim of human review, formal verification, exhaustive literature coverage, or independently reimplemented broad exceptional tables is made.

The parent performed PDF rendering/visual QA. This referee audited mathematical source, program logic, exact outputs, and public references; it does not claim an independent visual audit of the final PDF.

| File | SHA-256 |
|---|---|
| `deliverables/papers/SER_COMPLEXITY_I_GCT_VI_coinvariants.tex` | `3623c56f7e96806aa1947d5fdf5f6f318b93a941e3f93b5cf99133ca3f9f11db` |
| `deliverables/papers/SER_COMPLEXITY_I_GCT_VI_references.bib` | `e6cf2387bb98292eed2dbaf0d67ef7fee9b3b86d3aef62a07d958ec9bbfc2872` |
| `deliverables/code/SER_COMPLEXITY_I_GCT_verify_coinvariants.py` | `0841e3a5cc6b6fd8d1574946589462bdd93eda6b9b569d24c9eca5f6a52a8625` |
| `deliverables/code/SER_COMPLEXITY_I_GCT_exceptional_witness.py` | `4b79443331008af423dd1378d5da56182480acd1214db7d5b2a7cfd7fc8cdfbf` |
| `deliverables/code/SER_COMPLEXITY_I_GCT_exceptional_tables_output.txt` | `6b1d220749899550c6867b8108e942f778ff211f5198daf9601de84aa2643d35` |

## Publication closure by the manuscript author

1 December 2026, 09:30 UTC. All eleven referee points above were addressed. After the frozen mathematical review, the reference list alone was converted to APA author–date formatting in an original local TeX input. The mathematical body was unchanged. Source SHA-256 changed from `3623c56f7e96806aa1947d5fdf5f6f318b93a941e3f93b5cf99133ca3f9f11db` to `a472ab6e7ebe35809dce507a139449201d8609d8f2e010589c0189e389404da8`. Standard natbib remains in use; no apacite dependency is required.

All fifteen rendered pages were visually inspected. Following the bibliography revision, pixel comparisons showed pages 1–13 unchanged, and the changed pages 14–15 were inspected individually. Final pdfLaTeX build: 15 pages, zero overfull boxes, zero undefined references or citations. The PDF SHA-256 is `070fe3c966731d59973cc20e4103939633d0b92317ac607b6cbb2e9a3179314d`. These are author-run visual and build checks, not a second independent mathematical referee review.
