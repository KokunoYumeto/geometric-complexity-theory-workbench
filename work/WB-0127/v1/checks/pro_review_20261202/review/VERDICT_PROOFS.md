# Complete justification of held and revised decisions

GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. 2 December 2026. These are targeted checks after reading the submitted proofs. Full stepwise checks of every theorem and proof are in `math_audit.md`; exact algorithm proofs are in `computations/COMPUTATION_REVIEW.md` and `computations/DLX_PROOF_CHECK.md`. No blind independent mathematical re-proof is claimed. Independent implementations are identified as computations.

## 1. Antecedent and priority correction

Amanov and Yeliussizov (2023, Theorem 8.4 and Corollary 8.5, pp. 27–30) identify coefficients of the powers of their even-degree exterior element with values of degree-nt tensor invariants on the unit tensor. In the proof of Corollary 8.7, nonzero Latin-square parity at an even order t gives a nonzero t-th power. If its n-th power were zero for n≤t, multiplying by its (t−n)-th power would contradict that nonvanishing. Their Corollary 8.5 therefore supplies a degree-nt polynomial F, invariant under SL_n^D, with F(I_n)≠0.

The diagonal SL_n preserves Sym^D(C^n) inside (C^n)^{⊗D}. The restriction f of F remains homogeneous of degree nt and invariant under that diagonal action. Its value at w_n=Σe_i^{⊗D}=I_n is unchanged and nonzero. Thus nt∈E_D(n) for n≤t. Taking even t=p−1, Glynn’s nonvanishing and the prime number theorem give e_D(n)≤(1+o(1))n². This is a short deduction in a representation not explicitly stated by that source, not a second proof of its tensor theorem. The present construction improves n≤t to n≤2^{D−2}t. Consequently the universal claim that nothing more was known outside the first degree range is false; the precise statement about BI Proposition 3.24 itself is retained. The source agent wrote this deduction; root and the mathematical agent separately checked it before insertion.

## 2. Invariant-theoretic qualifications and lower bounds

The determinant-character extension is exactly the qualified statement in Bürgisser and Ikenmeyer (2017, Lemma 3.2(3), Theorem 3.4 and §3.1): an appropriate positive power extends regularly. The revision does not assert that the first power always extends. Ikenmeyer and Kandasamy (2020, Theorem 4.2, arXiv v1 p. 7) use binomial(2(D−1),D−1)≥2(n−1), with n denoting their number of variables. Stating this exact hypothesis is a source-scope correction, not a new theorem.

For duality put m=2Dk and d=2nk. The SL_n first fundamental theorem spans invariants by m determinant contractions; a determinant receiving two indices from one symmetric factor gives zero. The surviving contractions are exactly the incidence lists J used in the paper. BI Remark 3.13, v2 p. 13, supplies this spanning statement. In the factor-major exterior product the change to vertex-major order contributes a fixed sign depending only on J; evaluation then gives the product of incidence-colour signs. In the colour-major ordering, a nonzero colour class has at most 2k disjoint D-subsets, and the total d=2kn forces every class to contain exactly 2k. The shuffle and the block wedge values give q_k^n with the standard ordered-block wedge convention. Thus there is no missing factorial. Nonzero basis coefficients have the required n-fold incidence at every vertex, so the implication works in both directions. `math_audit.md §3` supplies the fully separated steps.

For the least degree d of an arbitrary nonzero invariant, nonvanishing at w_n is not available. The central scalar action gives n|Dd, hence m=Dd/n is an integer. BI Corollary 7.2 (v2 p. 33) bounds the invariant-space dimension by the number of d-element sets of D-element subsets of [m] having the prescribed incidences. If that space is nonzero, at least one such set exists, so d≤binomial(m,D). Because d=nm/D, division gives n≤binomial(m−1,D−1). The elementary estimate binomial(m−1,D−1)≤m^{D−1}/(D−1)! yields

\[
d\ge\frac{((D-1)!)^{1/(D-1)}}D\,n^{D/(D-1)}.
\]

The upper comparison e(D,n)≤e_D(n) follows since a polynomial nonzero at w_n is nonzero. The revised explanation therefore uses the known generic obstruction at its actual scope and does not infer a generic claim from a special evaluation. All source hypotheses and the central-scalar integrality were separately checked.

## 3. Quantitative consequence of RH and historical GRH

Carneiro et al. (2019, Theorem 5, arXiv v2 p. 5) show under RH that every interval [x,x+(22/25)√x log x], x≥4, contains a prime. The supplied established zeta RH discharges precisely that premise. Let N=ceil(2^{2−D}n)≥3 and apply the theorem at x=N+1. The resulting prime p is odd and satisfies

\[
N\le p-1\le N+\frac{22}{25}\sqrt{N+1}\log(N+1).
\]

Since 2^{D−2}(p−1)≥n, the already proved prime-minus-one construction supplies a nonzero invariant of degree n(p−1). Therefore

\[
e_D(n)\le n\left[N+\frac{22}{25}\sqrt{N+1}\log(N+1)\right].
\]

For fixed D, N=2^{2−D}n+O(1). Substitution gives e_D(n)≤2^{2−D}n²+O_D(n^{3/2}log n). The earlier elementary maximum bound remains valid for N=1,2. Thus no unverified small-x use is concealed. Root proposed this deduction; the mathematical reviewer independently opened the exact source and checked the thresholds and algebra before insertion.

The earlier historical Hessian–Cayley estimate uses GRH only for Dirichlet characters. The attached catalogue entry E:ALPOGE_GCT:P-F49 records that estimate and its exact scope. The supplied all-moduli/all-characters theorem therefore discharges its hypothesis. The original ALPOGE_GCT manuscript is absent, so the attribution is retained as supplied historical provenance, not relabelled as a proof independently inspected here. `../records/RH_SCOPE.md` distinguishes the checked formal statements and published verification records from a fresh Lean kernel run, which was not performed. No simplicity claim, general Hecke GRH or Artin conjecture is imported.

## 4. Slice signs and the optimality question

In the complete D-partite incidence graph indexed by x∈[t]^D, a colour assignment is proper exactly when it is a bijection on each coordinate slice. An order on each slice is necessary to define its permutation sign. Ordering all x lexicographically induces exactly the lexicographic order on each slice; hence the determinant evaluation and the product of slice signs coincide. A different fixed collection of slice orders multiplies every colouring sign by the same sign, so nonvanishing is unchanged. The revision specifies the convention consistently in the definition and proof.

If the signed count is nonzero, duality gives ν_D(t/2)≥t^{D−1}. Given an increasing unbounded sequence t_j with t_{j+1}≤Ct_j, choose the first j with n≤t_j^{D−1}. For j>1, t_j≤Ct_{j−1}<Cn^{1/(D−1)}, giving e_D(n)≤nt_j≤Cn^{D/(D−1)}. Finitely many smaller n are absorbed in the constant. The dimension lower bound gives the matching order.

Let M=binomial(2Dk,D) and r=M/(2k)=binomial(2Dk−1,D−1). Equality in the dimension bound is equivalent to q_k^r≠0, and the latter is a nonzero top-degree form in the one-dimensional space Λ^M(V*). Expanding in the D-subset basis gives signed partitions of the complete hypergraph into perfect matchings. A permutation of entire 2k-blocks has positive sign, so ordered partitions contribute r! times the unordered signed count. Barvinok’s Definition 3.4 uses an additional convention-dependent nonzero factor; Ikenmeyer–Walter Proposition 4.1 also states the invariant up to scale. Thus nonvanishing, but not a normalization-free literal equality of numerical coefficients, is invariant under these conventions. For k=1 each D-subset has a unique complement, so the factorization is unique. The general nonvanishing question is not asserted solved; all three equivalences and its stated consequence are checked. D006 governs this distinction.

## 5. Glynn and parity citations

Write t=p−1. Expanding (det X)^t as t labelled determinant factors, the coefficient of ∏_{i,j}X_{ij} is a sum over ordered permutation matrices whose sum is the all-ones matrix. These are exactly Latin squares with the corresponding ordered columns; the coefficient weight is the product of their column signs. It is therefore A(t) with the manuscript’s normalization. Glynn’s author manuscript, §3, the ordered-permutation calculation following Theorem 3.1, gives this coefficient as 1 modulo p. This exact known result replaces its repeated proof.

Huang and Rota (1994, §3, Remark on p. 234) give, for even t, the ordinary row-times-column signed sum as (−1)^{t(t−1)/2}A(t). Thus the nonvanishing conventions are equivalent, with no factorial discrepancy. Drisko’s original Theorem 9 (1997, pp. 33–34) proves prime-plus-one nonvanishing for every odd prime; it is not the different later powers-of-two claim. Juenemann’s Corollary 8.1 (2026, v1 p. 32) is the stated coverage through 118, and the source explicitly describes orders 94 and 118 as computer-assisted. The review opened those locators. It also checked the finite coverage bookkeeping by exact arithmetic, while making no claim to have rerun the cited large external certificates.

## 6. Cubic witness, changed examples, and computation provenance

The printed 88 distinct triples form 22 groups, each a partition of twelve points. Every vertex therefore has degree 22. Each proper 22-colouring is a decomposition into 22 perfect matchings with assigned colour labels. Relabelling the colours multiplies the product of twelve determinant signs by (sgn π)^12=1. Hence each unordered decomposition contributes 22! times its sign.

The review’s independent bitmask and dancing-links programs both enumerate 336 matchings, 8,564,818 unordered decompositions and exterior signed total +2690. A separate direct incidence-colour sign recursion gives −2690; the fixed factor-major/vertex-major orientation sign of the printed edge order is −1, so these agree. They give

\[
P_J(w_{22})=-22!\,2690=-3023561957721764659200000\ne0.
\]

The exact-cover induction chooses a deterministic uncovered edge. Every decomposition contains exactly one matching through it, so branching on those matchings counts each decomposition once. The wedge sign at a branch is its point-permutation sign times (−1)^{Σ_j(rank_R(i_j)−j)}, where i_0<⋯<i_3 are its edge indices. The subtracted sum is 6, even. The independent DLX version implements the same parity with XOR prefix masks, with separately generated input/matchings and no cache. The colour recursion instead adds, for each newly coloured incidence (i,v), the number of already coloured edges j>i through v. All earlier labels are smaller, so this is exactly the new inversion count and depends only on the already used edge set. Full-key cache comparisons never identify distinct states; eviction changes speed only. Explicit overflow guards and exact factorial multiplication protect every integer used. Full algorithms, termination/uniqueness and sign arguments are written in `computations/COMPUTATION_REVIEW.md` and `computations/DLX_PROOF_CHECK.md`; root separately checked both final C++ sources.

Duality now gives q_2^22≠0 and hence q_2^n≠0 for all n≤22. Thus 4n∈E_3(n) in this range. The k=1 symplectic calculation gives ν_3(1)=binomial(6,3)/2=10, so 2n does not occur when n≥11. Every positive degree is a multiple of 2n. It follows that e_3(n)=4n for 11≤n≤22, while the known first-degree range gives 2n for 2≤n≤10.

The five historical smaller inputs are not specified and were not found in the cited repository. Their numbers cannot be regenerated from a regular degree alone, and no contradiction with them is inferred. Under D009, the corrected source instead defines the first n printed groups and gives their actual independently rerun counts: for n=11,15,18,20,21, respectively, decomposition counts 1,1,149,78366,383273 and absolute signed totals 1,1,13,104,599. Both exact-cover implementations and the direct sign method agree. The historical numbers and the precise missing-input limitation remain in the computation audit. The revised paper makes only fully specified numerical claims and includes the programs and inputs that reproduce them.

## 7. Bibliography, versioning and review records

The original title, CC0 dedication and research-workbench link are retained. The closing sentence records the actual model, the unavailable separate effort/mode field, the date and the substantive changes. Every arXiv reference is pinned to the version actually read; the author-manuscript pagination for Glynn is explicit. The new CMS and Alpöge references identify the exact inputs used. Every source’s locator, retrieval format and available SHA256 are in the source ledgers. Barvinok’s primary definition was opened through the cached source; direct byte retrieval failed, so no hash is fabricated. This is a retention limitation, not an unread-citation claim.

## References for the principal corrections

Amanov, A., & Yeliussizov, D. (2023). *Fundamental invariants of tensors, Latin hypercubes, and rectangular Kronecker coefficients* (arXiv:2202.11059v2). https://arxiv.org/abs/2202.11059v2

Bürgisser, P., & Ikenmeyer, C. (2017). Fundamental invariants of orbit closures. *Journal of Algebra, 477*, 390–434. Checked text: https://arxiv.org/abs/1511.02927v2

Carneiro, E., Milinovich, M. B., & Soundararajan, K. (2019). Fourier optimization and prime gaps. *Commentarii Mathematici Helvetici, 94*(3), 533–568. https://doi.org/10.4171/CMH/467

Glynn, D. G. (2010). The conjectures of Alon–Tarsi and Rota in dimension prime minus one. *SIAM Journal on Discrete Mathematics, 24*(2), 394–399. https://doi.org/10.1137/090773751

Huang, R., & Rota, G.-C. (1994). On the relations of various conjectures on Latin squares and straightening coefficients. *Discrete Mathematics, 128*, 225–236. Checked scan: https://gilkalai.wordpress.com/wp-content/uploads/2017/02/huang-rota.pdf

The complete 14-reference bibliography is in `next_version/paper.tex`; exact locators and the remaining references are in the source audit.
