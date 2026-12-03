# Review of Invariants of power sums of odd degree and powers of wedge forms

GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. 2 December 2026.

**Decision: post the corrected Version 2.** The duality theorem and the resulting lower/upper bounds are sound. The cubic certificate establishing e_3(n)=4n for 11≤n≤22 is reproduced. The corrected paper strengthens the quantitative upper bound using established RH, repairs a material priority claim, supplies the correct generic-invariant justification, and replaces unspecified auxiliary computations by explicitly identified, independently checked examples.

## 1. Supplied changes and scope

The folder is marked Claude-origin and contains no located Pro original and no automatic source diff. All three named CHANGES.tsv records are adjudicated in VERDICTS.tsv. The full current paper, all six numbered statements including Question 5, every proof, all numerical claims and all twelve original bibliography entries were reviewed. No unseen original proof or source comparison is claimed. The missing P-F47 versus P-F49/P-F50 provenance remains disclosed in the source audit. The current proof can be judged in full without reconstructing that missing document.

## 2. Mathematical findings

Theorem 1’s determinant/exterior comparison has the correct global sign and factorial normalization. Theorem 2’s Latin-square construction has the stated 2^{D−2} amplification, including t=2. Its dimension lower bound, prime-degree criterion, Bertrand endpoints and almost-equal-prime additive argument all pass. The generic invariant lower bound is true, but its proof must use BI Corollary 7.2 rather than assume nonvanishing at the power sum. The revision makes that dependency explicit.

The already cited tensor paper of Amanov–Yeliussizov implies the weaker bound e_D(n)≤(1+o(1))n² after restriction to symmetric tensors. This is material prior work. The universal negative claim about known bounds has been replaced, and the present improvement in the admissible range and leading constant is stated accurately.

Using Carneiro–Milinovich–Soundararajan Theorem 5 and the supplied established RH, the revision proves, for N=ceil(2^{2−D}n)≥3,

\[
e_D(n)\le n\left(N+\frac{22}{25}\sqrt{N+1}\log(N+1)\right)
=2^{2-D}n^2+O_D(n^{3/2}\log n).
\]

The original small-N bound remains. The earlier Dirichlet-GRH-dependent historical estimate is now explicitly unconditional at its stated scope. No general Hecke or Artin hypothesis, or simplicity of zeros, is imported.

The Latin-hypercube proposition and all equivalences of Question 5 pass. Slice orders and hyperpfaffian scaling are now precise. The general top-wedge nonvanishing question remains a question in the paper: the review certifies its equivalences and implications, not a solution of that open programme. This is the consistently recorded scope decision D006.

## 3. Computation findings

Two independently written exact-cover implementations reproduce 336 perfect matchings, 8,564,818 unordered decompositions and signed exterior total +2690 for the explicit 88-edge witness. A direct incidence-colour sign recursion produces −2690, matching the fixed orientation sign −1. Thus the exact invariant value in the printed order is −3023561957721764659200000. Every main theorem consequence follows with the stated 22! normalization.

The original five smaller graphs were absent from the source and public repository records. Their numerical anecdotes are not declared false. The revised paper specifies row-prefix inputs instead and reports only their actually rerun counts. The former claims, unavailable-input diagnosis, failed intermediate resource attempts and all final exact results remain documented. The revised source includes offline code, explicit input, commands and successful execution receipts. The code review and algorithm proof distinguish independent implementations from blind mathematical re-proofs.

Small exact checks cover 24 sign-identity cases, Latin orders 2 and 4, three explicit constructions, the smallest Latin cube, dimension thresholds and 3996 rounding cases. External cited Latin-cube and large Alon–Tarsi results are checked at their primary locators; no fresh replay of those external certificates is claimed.

## 4. Source, correction and build gates

All twelve original citations were opened at their relevant primary locators. The two new analytic/RH references are recorded by root. Glynn’s full reproduced author manuscript was read in HTML; Barvinok’s original definition was opened through the cached primary PDF but its bytes could not be retained. Retrieval formats and hashes are accurately distinguished. The original known Glynn proof is replaced by the exact published coefficient calculation with the short normalization identification required here.

Every mathematical insertion was checked by a separate instance before insertion; the exact final source was then checked again by the mathematical, source and computation reviewers. Root read both final computation programs and their proofs. No unresolved proof step is accepted as proved. The corrected 7-page PDF builds successfully and every page was rendered and visually inspected. The four remaining underfull bibliography warnings are harmless spacing warnings; no undefined references or overfull boxes remain.

VERDICTS.tsv identifies every named change and review correction. VERDICT_PROOFS.md, math_audit.md and the computation proof reports provide complete supporting arguments and exact references. STATEMENT_COVERAGE.tsv, PROOF_COVERAGE.tsv, DIFF_COVERAGE.tsv and CHECK_EVENTS.tsv bind the review scope. Exact source/PDF hashes and separate final receipts are recorded in FINAL_DIFF_CHECK.md and build/BUILD.json.

post the text in `next_version/`
