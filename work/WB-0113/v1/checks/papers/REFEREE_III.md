# Independent whole-paper referee report: Paper III

**Manuscript:** *Multiplicity gaps and degree bounds in Mulmuley and Sohoni’s permanent–determinant program*.

**Reviewer:** GPT-6 Astra (OpenAI), separate instance `/root/nonstandard_audit`. **Effort setting:** not exposed. **Date:** 1 December 2026. **Role:** whole-paper mathematical referee; this reviewer did not author or edit the manuscript. The mathematical source reviewed is `SER_COMPLEXITY_I_GCT_III_multiplicity.tex` together with every recursively included input. The exact final source inventory, line counts, and SHA-256 values are recorded in `/workspace/scratch/38d124227d47/analysis/referee_III/FINAL_MANIFEST.json`.

## 1. Decision and exact scope

**I found no remaining blocking mathematical defect in the reviewed source snapshot.** The three previously unfinished large finite verifications—canonical $h_{6,7}$, the last-row-thirteen restriction, and rectangle fifteen—now have complete, current replay reports. I opened the final reports, checked their exact scope, independently checked 171 explicit retained-file hash bindings, compared the entire printed $h_{6,7}$ table with its replay, and checked the formal arguments that turn these ranks into the stated conclusions. The independent all-size permanent-dimension proof has also passed this referee’s formal review and fresh executions of its three local certificates and its finite bridge through size 24.

This decision does **not** close the explicitly unproved determinant-equation target of $8{,}312$ copies at $(69,16,16,16)$. It does not supply an expanded polar eliminant, an exact permanent multiplicity where only a lower bound is proved, or a practical small-degree padded multiplicity separator. Those distinctions are now explicit in the manuscript’s final sections.

The review comprises:

- A line-by-line reading of the main file and every mathematical input, including the literal graph and highest-flag lists, all displayed finite tables, and the complete embedded sixth-map verifier. All changed mathematical passages were subsequently reread. The initial reading and intervening checks are recorded in `analysis/referee_III/READ_LOG.md`; the final deltas are retained in `analysis/referee_III/final_delta/`.
- Checking the stated hypotheses, proof dependencies, endpoint cases, representation conventions, full-multiplicity assertions, and the transitions from formal arguments to finite calculations.
- Independently searching the literature under standard names and opening the actual cited primary passages. `analysis/referee_III/SOURCE_COVERAGE.tsv` records the personally opened locations and file hashes for all bibliography items. This is passage coverage, not a claim to have re-proved every theorem in every cited article.
- Personally writing and running small exact checks directly from the manuscript’s literal specifications. Their scope is recorded in `analysis/referee_III/INDEPENDENT_SMALL_CHECKS.json`.
- Reviewing the completed large computation reports supplied by the separate computational auditor. I did not independently implement and rebuild the billions of entries in the largest maps. That work belongs to the computational auditor’s current replay records; my independent role was to check their mathematical use, completeness claims, bindings, and selected literal data.
- Reading the separate statement-only reproof records for higher-row generic freeness, the two strict padding endpoints, and the uniform dimension theorem. The latter was developed without reading the manuscript proof and uses a substantially different family.

The final PDF’s complete visual inspection is the authoring instance’s separate task. My mathematical reading is of the complete TeX source. No human review, formal proof-assistant verification of this manuscript, or computation-free proof of every finite assertion is claimed.

## 2. Issues found, repairs requested, and resolutions

| Item | Exact manuscript location | Issue or distinction | Resolution in the reviewed snapshot |
|---|---|---|---|
| R1 | `_homological.tex`, `prop-iii-tor-defect`, first paragraph of proof | The previously cited ELSW theorem numbers belonged to a different source version. | Corrected to arXiv:1504.05171v3, Theorem 3.1, p. 3, proof pp. 3–5. The specialization giving $2m-2$ linear syzygies was checked against that exact source. |
| R2 | `_discriminant.tex`, `thm-iii-discriminant`; `_homological.tex`, final paragraph | Current literature strengthens the permanent critical-locus input to exact codimension $2m$. A sharp upper endpoint needs an argument as well as a nonvanishing construction. | Xie’s Corollary 1.2 is cited with exact pages; the range is $5\le k\le2m$. The source proof was read. The manuscript also proves vanishing for $k>2m$, including rank-deficient restriction maps. The homological depth bound uses height $2m$. |
| R3 | `_higher_rows.tex`, `lem-iii-higher-common-free` and `thm-iii-higher-boundary` | The broader rectangular boundary statement requires generic trivial projective stabilizer, not merely finite stabilizer or a moment-zero point. The selected smooth branch must be invariant under the finite stabilizer before applying the slice argument. | A complete lemma was inserted for $M\ge4$, $6\le r\le2M-2$. It proves block recovery, branch invariance, faithful normal action, an invariant affine GIT chart, and existence of nearby stable free points. The resulting larger rectangular and boundary scopes are justified. |
| R4 | `_canonical.tex`, paragraph immediately before fixed-dimension propagation | A September 2026 companion already proves the abstract sixth-power Foulkes multiplicity comparison. It must not be presented as if the paper’s finite canonical assertion were the first abstract embedding result. | The companion is now cited and its existence of an equivariant embedding is explicitly distinguished from injectivity of the prescribed canonical $h_{6,7}$ and the four-variable $h_{6,6}$ kernel calculation. |
| R5 | `_tail_sixteen.tex`, final lower-partner table, two $B_1$ rows | Residues 76 and 93, and injected-copy counts 9 and 3, were printed although the completed chain deliberately does not replay or use these maps: both complete lower partners have multiplicity zero. | The unused ranks and residues were removed and replaced with dashes; the text now says no map rank or minor is needed. The bound $8{,}311$ is unchanged. This is a traceability repair, not a missing step in that bound. |
| R6 | `_flattenings.tex`, immediately after the final Young-map minors | Typographical `one01` in the denominator condition. | Replaced by $101$. |
| R7 | `_canonical.tex`, `_canonical_data.tex`, `_padding_tails.tex`, `_tail_fifteen.tex`, `_tail_sixteen.tex`, `_determinant_exclusions.tex` | Several reader-facing headings used internal workflow terminology such as “gate.” | Replaced with kernel, map, image-minor, and rank terminology. Internal labels may retain old identifiers without affecting rendered exposition. |
| R8 | Main file, “Method and availability”; abstract | The earlier text said the review was ongoing and did not distinguish reproof, targeted checking, and arithmetic replay. | The final text names the model, date, and unexposed effort, distinguishes the events, notes the different sparse-family dimension reproof, and states that no human has checked the mathematics. |
| R9 | Independent uniform proof, §9 and its frozen record | The checksum comparison refers to the separate **sparse** exponential checker, not to the generic-pencil rank file, whose checksum is correctly different. | The actual sparse outputs are identified in the post-freeze provenance addendum, which this referee read. It explicitly distinguishes transcription of previously observed stdout from a new replay. The frozen proof and its mathematical argument are unchanged. My fresh fast-bridge run independently reproduces all recorded size-17–24 ranks and checksums. |

The final abstract and the final Method and availability paragraph are explicitly approved. Their distinction between statement-only reproof, targeted proof checking, and arithmetic replay agrees with the retained record. The final bibliography-only delta was also read: all 46 entries remain covered, alphabetical ordering preserves their identities, and the OpenAI labels agree with the printed years (Border 2026a, Sixth 2026b, Quadratic 2026c). The final manifest includes this delta. The subsequent abstract-only definitions delta, recorded in analysis/root/iii_abstract_definitions_delta.json, was also read and approved: it defines the two sizes, integer stretch, partition direction, and second part on first use. Its mathematical scope agrees with the checked statements and is included in the refreshed final manifest.

No numerical claim has been accepted merely because a constructor completed. Historical partial-stage reports remain historical; the final complete reports are the controlling records. The manuscript’s unproved $8{,}312$-copy target remains labeled as unestablished.

## 3. Main theorem audit and dependency structure

### 3.1 Equal-size multiplicity families

Locations: `_front.tex`, `thm-iii-thm-family`, `cor-iii-cor-ray`, `thm-iii-thm-lmr`; `_equal_size.tex`; `_hessian_extensions.tex`.

For $n\ge3$, $R=n^2$, $q_0=R(n-2)$, $u\ge0$, and $a\ge k\ge0$, the paper’s label is

\[
d=a+uR,\qquad
\Lambda=(na+u(q_0+2)-k,\;2u+k,\;(2u)^{R-2}).
\]

The proof gives the three determinant-side equalities

\[
K_n(\Lambda)=\operatorname{sk}(\Lambda,(d^n))
=g(\Lambda,(d^n),(d^n))=h_n(k),
\]

and the permanent lower bound

\[
q_n(\Lambda)\ge\sum_{j=0}^{\min(u,k)}h_n(k-j).
\]

I checked the determinant character twist, the binary highest-weight calculation, the symmetric-versus-ordinary rectangular Kronecker identification in this family, and the independence of the permanent functions on the stated block slice. The ranges $u=0$, $k=0$, $k=1$, and the smallest size $n=3$ are consistent. The ray

\[
\lambda_n=(n(n-1)^2+1,3,2^{n^2-2})
\]

has a gap at every positive stretch; determinant multiplicity is zero at the first stretch and positive thereafter. The proof does not identify the permanent lower bound with the complete permanent multiplicity.

The cubic seven-row example correctly gives ambient, determinant, and permanent multiplicities $6,5,6$. The prior ambient-six and determinant-ideal-one assertions are already printed by Landsberg, Manivel, and Ressayre (2013, §3.2, p. 476); the manuscript explicitly credits them. Its permanent-side rank, explicit highest-weight functions, and explicit determinant relation are additional assertions. The current report `paper_i_lmr.json` includes the full ambient character count and the evaluation comparison.

The full-Hessian covariance and scalar identity are rederived in the paper. Muir’s publisher extract supports the historical exponent, but I did not have his complete 1905 article in this review. Mignon and Ressayre’s actual author PDF, p. 8, contains the claimed full-rank permanent Hessian witness. Thus the paper’s use of that point has direct primary support.

### 3.2 Weighted trace tail and necessary degree bounds

Locations: `_weighted_tail.tex`, `lem-iii-trace-stable-range`, `lem-iii-normalized-coefficients`; `_front.tex`, `thm-iii-weighted-tail`, `cor-iii-padding-degree`.

The strongest statement checked is

\[
n\ge2,\quad d\ge0,\quad\lambda\vdash nd,\quad nd-\lambda_1\le n
\quad\Longrightarrow\quad K_n(\lambda)=a_\lambda(d,n).
\]

The endpoint is inclusive. Polarization in characteristic zero converts an identity of word weight at most $n$ to a multilinear one. The permutation operators are independent by applying them to a tensor with distinct basis indices. Products of symmetrized traces are independent because their generators have disjoint cyclic-word supports. Newton identities give an invertible triangular change of variables. Finally, setting the leading coefficient to one is injective **on a fixed ordinary coefficient degree**. Omitting that last restriction would invalidate the conclusion, but the manuscript includes it.

This is an assertion about the entire coefficient space in the stated weighted range, hence every copy of the irreducible representation. It is not a construction of a few surviving vectors. Combined with the padding first-row condition and the bound of $m^2+1$ on the number of essential variables, it gives the necessary conditions

\[
md>n,\qquad m^2\lambda_2>n
\]

for a padded multiplicity gap.

The comparison with Bürgisser, Ikenmeyer, and Panova is accurate. Their arXiv v3 Proposition 2.4, p. 5, with complete proof pp. 18–19, already applies to **every** highest-weight vector when the tail is at most (md) and $md^2\le n$. It therefore already implies ambient multiplicity saturation in that range. The new comparison is the broader tail condition $nd-\lambda_1\le n$, and consequently the extension from $md^2\le n$ to $md\le n$ for padded labels. The trace-identity ingredient itself is classical and is properly credited to Procesi (1976, Theorem 4.3 and Corollary 4.4).

### 3.3 Exact image dimensions and the all-integer phase

Locations: `_padded.tex`, `lem-iii-p2ind-borderlemma`, `lem-iii-p2ind-baselemma`, `sec-iii-p2ind-uniform`, `thm-iii-thm-phase`; `_higher_rows.tex`, `prop-iii-higher-dimensions`, `thm-iii-higher-phase`, `cor-iii-higher-complete-comparison`.

The exact quaternary permanent-image formula is

\[
c_m=\min\!\left\{\binom{m+3}{3},\;4m^2-2m+2\right\}
\qquad(m\ge1).
\]

The manuscript’s bordered/tridiagonal propagation proof was read in full, including its projected normal columns, cofactor relations, first and second normal classes, ordinary character blocks, cut-edge row normalization, and insertion stability. The finite core ranks alone would not prove the uniform statement; the propagation argument is essential. The distinct independent sparse-family reproof is reviewed in §4 below.

The determinant dimension used is the affine-cone form of Reichstein and Vistoli’s theorem, with its projective-variable convention translated correctly. The permanent image is a family of restrictions of the permanent; it is not being identified with the orbit of a single quaternary form.

For $n>m\ge17$, a fixed full-row direction $\nu\vdash ns$, and $4\le r\le2m$, the strict-region quotient has exponent

\[
\Delta_{m,n,r}=rm^2-(r-2)n^2-2m+r-1.
\]

I checked the common stable-point argument, the removal of residual scalar symmetries, the numerical-semigroup argument that fills every sufficiently large integer residue, and the Hilbert-function comparison. These steps justify the statement through **all integer stretches**, rather than only a Veronese subsequence. The integer argument excluding $\Delta=0$ in the theorem’s range is valid. In four rows the eventual positive range is $n^2\le2m^2-m+1$.

On the first-part equality face, the proof uses a different mechanism: Pieri removes the first row and gives a tail algebra in one fewer variable. A periodic upper Hilbert estimate for that algebra suffices; no unsupported period-one assertion is made for it. The dimension gap in the expanded boundary range has the required positive lower bound $m^2-3m$.

The final complete classification includes rectangles through $2m$ rows, and the separate rectangular reverse comparison extends through $\min(2n-2,m^2)$. The strict-region theorem itself remains restricted to $r\le2m$. At $r>m$, the positive rectangular interval is empty for integer $n>m$; the larger boundary theorem supplies eventual determinant dominance. This is consistent with the abstract and the open-problem discussion.

### 3.4 Generic freeness and the two strict endpoints

Locations: `_higher_rows.tex`, `lem-iii-higher-common-free`, `lem-iii-higher-unpadded-stability`, `prop-iii-higher-common-point`, and `thm-iii-higher-boundary`. Independent records: `INDEPENDENT_HIGHER_STABILITY_AND_BOUNDARY.md` and `INDEPENDENT_HIGHER_ENDPOINTS.md`.

The added common-family lemma is valid in its deliberately restricted range $M\ge4$, $6\le r\le2M-2$. The argument recovers the two factor blocks using the Hessian-center algebra. For a general-position product in at least three variables, pairwise hyperplane intersections force the center to be scalar; essentiality kills off-diagonal blocks. Thus a stabilizer preserves the blocks or exchanges equal-dimensional ones.

The addition map from the two Chow branches is locally immersive because the four relevant bidegrees are disjoint. The finite stabilizer preserves this selected branch. The two cross-normal summands are nonzero, and trivial action on both forces scalar actions on both blocks and then equality of their ratio. This gives a faithful finite-group action on the normal tangent. On an invariant affine chart, Luna’s slice theorem then makes each nonidentity fixed locus proper, so a nearby stable point is free. The argument does not assume that the full common image is smooth or normal.

I also checked the broader blind record’s five-variable case. There the binary block needs separate treatment: its Hessian-center primitive ranks are $1,1$, while the other block has rank $3$. Those ranks preserve the binary aggregate. The cross-normal quotients remain nonzero. The manuscript avoids needing this additional case by stating the new lemma only for $r\ge6$; its expanded boundary application has $r\ge18$. This restriction should be retained unless the binary branch argument is explicitly added.

For the strict endpoints $r=2m-1,2m$, the independent proof’s two-stage slice argument checks. Padding-line motion first supplies a closed normal orbit with finite isotropy. At the endpoints an off-cycle cofactor times an arbitrary linear form has bidegrees disjoint from the residual orbit tangent. Its pointwise stabilizer is scalar. A finite union of proper fixed loci cannot cover the resulting local slice family. The one-entry parameter family itself need not be invariant under the finite group; it is enough that no nonidentity element fixes its entire tangent image. Strong-étale transfer is applied on the appropriate invariant affine neighborhood, not on an unqualified nonaffine space.

### 3.5 Staircase, discriminants, and Tor

Locations: `_equal_size.tex`, `thm-iii-thm-jet`, `lem-iii-lem-mixedtrees`, `lem-iii-lem-compressedjet`; `_discriminant.tex`, `thm-iii-discriminant`; `_homological.tex`, `prop-iii-tor-defect`.

The mixed-tree determinant representations, nested highest-weight support, and compressed jets give the stated coarse and fine staircase restrictions. These are necessary conditions only. The equal-size full-Hessian weights vanish under proper independent padding for the stated essential-variable reason, and the proper partial-Hessian algebra already survives on the determinant side. Neither statement is extrapolated to all possible equations.

The discriminant construction is correct as a **specified-copy** result. For $m\ge3$, exactly $5\le k\le2m$ permits nonzero permanent restriction discriminants in the stated ambient range. Xie (2026, Corollary 1.2, p. 2; proof §6, p. 7) gives the codimension input; I read the complete underlying dimension argument. General linear sections avoid the singular locus at the inclusive endpoint. Above the endpoint every full-rank plane meets it, while a rank-deficient restriction is a cone and is singular. The scalar covariance and degrees are checked using Benoist’s general formulas, not the misprinted hypersurface specialization. Positive padding makes the discriminant vanish, as the paper says. This does not compare the complete determinant and permanent multiplicities at the rectangular label.

For the five-variable cubic witness I independently expanded the permanent, constructed all $73{,}500$ entries of the $210\times350$ Macaulay matrix, and recomputed the displayed $210\times210$ minor as $94\bmod101$. This directly verifies its smoothness certificate.

The Tor calculation correctly combines the complete $2m-2$ full-variable linear syzygies, their persistence on a general restriction, independent restricted cofactors, and the exact image dimension. It yields

\[
\dim\operatorname{Tor}_1^R(R/J_m,S)_m
=\max\!\left\{0,4m^2-2m+2-\binom{m+3}{3}\right\},
\]

with vanishing below degree $m$. The conclusion that the entire linear defining sequence cannot be regular follows separately from height $2m$. Vanishing of one graded Tor piece is not mistaken for vanishing of every Tor group.

## 4. Separate review of the independent uniform dimension proof

The frozen record is

`analysis/multiplicity_blind/INDEPENDENT_UNIFORM_DIMENSION_PROOF.md`

with SHA-256 `decc8db377bd0e7927a1d886e169305ec73507f4751a334e9adf89bbdbe9f409`.

It proves the formula for sizes 1–24 by explicit finite Jacobians and for every $m\ge25$ by a two-dense-row-and-column family with diagonal regular block. The uniform passage is an algebraic proof using three finite local certificates. It is not extrapolation from ranks at several sizes.

The decisive checks are as follows.

1. **Cofactor formulas.** Partitioning perfect matchings gives the stated permanent and off-diagonal cofactor formulas. The indexing of deleted regular row and column agrees with the $B$ and $C$ factors. Both absorption identities in equation (4.1) have the necessary factor $2$ from $v_{jj}=2C_{j1}C_{j2}$ or $u_{ii}=2B_{i1}B_{i2}$.
2. **Triple restrictions.** The 16-index system has 560 rows and 1,024 columns, with rank 528. Its explicit 496-dimensional kernel is exactly $Q_{ii}=d_iL_i$, $Q_{ij}=a_{ij}L_i+b_{ij}L_j$. Requiring this rank on every 16-index subset is a finite intersection of nonempty opens in one irreducible parameter space. Every ordered pair lies in such a subset, so the classification extends to every larger size.
3. **Pair compatibility and gluing.** The 23-index matrix has 253 rows and 368 columns, with rank 251. Its $5t+2$-dimensional kernel family really lies in the equations. On a shared index, reducing the two $B$ components modulo $L_i$ uniquely determines the local $s_i$ and common $\alpha$; the $C$ components determine $\beta$. An anchor subset and subsets containing one new index therefore glue to global parameters. Dimension counting alone would not suffice, but the proof supplies this uniqueness argument.
4. **Eliminating off-diagonal terms.** On each pair line the two quadratic numerators are coprime. The three-quadratic basis condition then forces all four parameters $a_{ij},a_{ji},b_{ij},b_{ji}$ to vanish. The remaining $s_i,\alpha,\beta$ are actual permanent-preserving row/column scalings and can legitimately be subtracted.
5. **Single residues.** The common matrix $E$ includes contributions from **all** regular indices. The four-index certificate nevertheless treats its sixteen coefficients as arbitrary unknowns. Thus its rank 32 forces $E=0$ along with the four selected $p_i,q_i$. At each remaining index, the four products obtained by omitting one of four pairwise nonproportional factors are independent. This kills all remaining $p_i,q_i$, then $\delta H$. No additional polynomial-part argument is needed once the normalized variation is zero.
6. **Genericity and dimension.** All denominator, basis, coprimality, position, and rank conditions are finite nonempty opens in the same coefficient space for each fixed size. Their separate numerical witnesses need not coincide. The sparse support graph is connected, so the scaling tangent has exactly dimension $2m-2$, including at the sparse point.

I read all three local certificate programs and the complete fast sparse cofactor implementation. I recompiled and reran the local programs, obtaining ranks $528,251,32$ and exactly the frozen matrix checksums. I separately checked primality of 65,521 by trial division. I then recompiled and reran the fast Jacobian bridge for every $m=17,\ldots,24$, obtaining ranks

\[
1124,1262,1408,1562,1724,1894,2072,2258,
\]

with all deterministic fields and matrix checksums matching the frozen records. The executed program also compares every cofactor against permutation enumeration for sizes 2–7, including zero-diagonal cases, and checks row Euler identities at every evaluation point.

These are separate referee executions of the independently written programs, not a claim that I wrote a third independent rank algorithm. The exact results are retained in `analysis/referee_III/uniform_replay/REPLAY.json` and `BRIDGE_REPLAY.json`. The uniform independent-reproof requirement is now mathematically closed, subject to the same explicit computer-assisted scope as the proof itself.

## 5. Canonical maps, padding filtrations, and complete multiplicities

### 5.1 Canonical maps

Locations: `_canonical.tex`, `prop-iii-prop-fixed-row-mckay`, `thm-iii-sixkernel-thm-main`, and the four-type/seventh-degree subsections; `_canonical_data.tex`.

The fixed-dimension propagation proof has the correct adjoint and norm identity. It does not require injectivity in all dimensions. The complete $h_{6,6}$ rank calculation gives a **four-type upper bound** on the possible kernel, not an assertion that all four modules occur. The separately exhibited $(25,5,5,1)$ integer kernel has zero image and raising operators and a nonzero sextic evaluation; its 1,145-dimensional weight block has the claimed one-dimensional kernel. The Weyl dimension is 31,185.

The $h_{6,7}$ reduction covers all 140 Pieri labels and now has complete replay. I independently checked every printed label, multiplicity, prime, and minor against the final replay; all agree. Together with propagation and the two-product construction, this supports the degree-through-twelve determinant equation exclusion in four variables.

Cheung, Ikenmeyer, and Mkrtchyan’s fifth-case result and Ikenmeyer’s propagation theorem supply the older inputs. OpenAI’s September 2026 quadratic stabilization starts at $b=30$ when the small symmetric power is six. Its companion sixth-case theorem is an abstract embedding for every $b\ge6$, not canonical $h_{6,7}$ injectivity. The final manuscript correctly separates these statements.

### 5.2 Complete padding filtrations

Locations: `_padding_tails.tex`, `_tail_fifteen.tex`, `_tail_sixteen.tex`.

I checked the centered coefficient construction, all leading profiles, and the successive cancellation arguments. In particular:

- The even-size equal-tail contraction is nonzero with the displayed coefficient, and the two quadratic types are independent. The asymmetric calculation covers all twelve source vectors in six types; it is not a sample subspace.
- The tail-thirteen argument uses the full polynomial source and its combined linear/quadratic correction map. A leading kernel alone is not being treated as an actual relation. The complete character count and all 54 finite systems are covered by the current independent report.
- The tail-fifteen argument includes the entire $(3,1)$ and $(2,2)$ kernels, the septic-zero and septic-one transfers, all five-high-factor correction profiles, and all 139 complete cancellation blocks for the reconstructed septic-one system. The $(2,2)$ septic-zero map is used only after the entire linear nonic part has vanished. This ordering is essential and is respected.
- The tail-sixteen reduction begins with the complete leading allowance, subtracts the polynomial-module contribution with corrections allowed, and then performs the three permitted further removals. The arithmetic $6{,}779+1{,}501+31=8{,}311$ is the stated complete kernel upper bound. The two zero-partner $B_1$ maps are unnecessary and are no longer asserted numerically.

The first stable degree for one equal-tail family and the degree-29 simultaneous stabilization over all tails are kept distinct. The single degree-28 exception in the latter inventory is not lost. The bounded-tail finite test is proved at the full coefficient-space level.

### 5.3 Determinant-side exclusions

Locations: `_determinant_exclusions.tex`, `lem-iii-lem-weighted-graph-criterion`, `thm-iii-thm-last-row-thirteen`, `thm-iii-thm-padded-row15`, `thm-iii-thm-padded-row14`; `_rectangle_flags.tex`.

The weighted graph argument handles the actual nonlinear lower-coordinate corrections and uses the full conormal space. The rectangle argument uses the corrected class in the **actual high $y$ coordinates**, with closure under translation and differentiation; possible fifth-degree terms do not invalidate the fourth-jet conclusion. The highest-gradient step captures the affine parameter dependence that a merely homogeneous argument would miss.

The reflection argument is also correctly scoped. It moves the rank condition to the swapped point and obtains opposite charges as nonempty opens on one irreducible family. It does not presume reflection symmetry of the unchanged numerical witness. All 31 opens can therefore meet. The sixteen nonnegative-charge determinants and all upstream coefficient modules now have completed replay.

I independently parsed all 183 literal flag records and all 583 flags. Their word lengths, each factor’s degree, and every highest weight are correct; the degree distribution is $14,146,423$. This literal incidence check is distinct from the separate full coefficient/rank replay.

## 6. Quotients, surfaces, arcs, and polar equations

These modules were all read, including the arguments after their main statements.

| Module and principal label | Formal points checked | Exact limitation retained |
|---|---|---|
| `_ternary_pair.tex`, `thm-iii-ternary-pair-deficit` | Pair algebra dimension three versus the ambient dimension four; explicit Aronhold dependence on the omitted cubic coefficient; actual Isaev normalization. | A missing generator in the pair algebra is not a permanent/determinant multiplicity obstruction. |
| `_flattenings.tex`, `prop-iii-prop-padded-nonic-single-koszul`, `prop-iii-prop-padded-young-nonic-200` | Universal rank bounds, complete ordinary map list, all 18 normalized Pieri pairs under the dimension cap, exact Gelfand–Tsetlin operators and coefficient factors. | These exclude the stated single-map rank tests, not arbitrary relations among minors or unrestricted Young flattenings. |
| `_quotient.tex`, `prop-iii-prop-catalecticant-quotient` and related propositions | The 165-dimensional quotient; four-dimensional translation/scaling fibers; complete cubic source; irreducible reduced catalecticant divisor; rank-one jets and exact pole cancellation. | The degree-38 and degree-73 functions are surviving functions, not determinant equations. Ordered-word traces are distinguished from symmetrized traces. Rank-nine completion is excluded by dimension; rank ten is not settled by that count. |
| `_surfaces_arcs.tex`, nonic normal projection and Picard arguments | The rank-two lattice, two representation classes, finite low-coefficient projection, explicit reconstruction constraints, and generic rank of the normal projection. | A dimension comparison alone is not used as a reconstruction theorem. |
| Same file, quartic divisor calculation | Reduced divisor degree 320,112; the two Picard classes causing the factor two; the Maulik–Pandharipande coefficient and nodal correction. | The primary printed expansion’s 50,016 is a typo; my direct convolution gives 5,016. The coefficient relevant here is 640,224, divided by two for the reduced divisor. |
| Same file, `prop-iii-prop-no-exact-picard-one-padding` | Kernel line bundles on a smooth Picard-one component give the size lower bound $2D-1$; other factors of the determinant are permitted. | Sheshadri’s theorem has different hypotheses: irreducibility of the whole polynomial and a globally free rank-one cokernel. The distinction is stated. |
| High-cofactor all-order theorem | Cokernel, Hilbert numerator, grade-three Gorenstein resolution, constant equivalence to an alternating matrix, the $I^2$ resolution, rank/grade exactness, and smoothness of the entire local base ideal. | All-order control follows from smoothness and the base ideal, not extrapolation of a tangent calculation. |
| Closed centers and local height-two theorem | Explicit generic stable pencil, valuative replacement after extension, preservation of projective output; primitive local syzygy and iterative row elimination. | The required local unit hypothesis is retained; residue rank alone is not sufficient. |
| `thm-iii-thm-all-order-balanced-center`, `thm-iii-thm-first-order-boundary` | Balanced kernel degrees; curve and zero-dimensional base schemes; local duality; Chern/length inequalities; the three adjugate-factor cases. | The first-order incidence is not promoted to an unrestricted all-order boundary theorem. The explicit higher-order example correctly limits its scope. |
| `_polars.tex`, `thm-iii-thm-polar-hypersurface`, `prop-iii-prop-polar-norm`, `prop-iii-prop-polar-character` | Dense 163-parameter chart, irreducible hypersurface image, finite function-field extension, square-free characteristic polynomial, primitive homogenization, and relative character inequalities. | The finite norm is an exact definition, not an expanded equation. One surviving ideal copy does not establish a full multiplicity gap. |

For the first-order linear-factor case I independently checked every nonnegative pair $a+b=7$. The required zero-dimensional length is $9(a-b)^2+21$, while Bézout permits at most $a^2+b^2$; their difference is $(17(a-b)^2-7)/2\ge5$. This checks the nearest endpoint $a,b=3,4$, not just an asymptotic inequality.

## 7. Exact-computation and complexity claims

Location: `_computation.tex`, `prop-iii-fixed-dimension-algorithm`.

The integral Gram construction and its compressed coefficient formula were checked, including the factorial normalization, row-weight decomposition, exact Weyl alternation, and the relation between rank and multiplicity. The spectral lower bound is applied to an integer positive-semidefinite matrix with a valid height estimate. The precision argument preserves the exact positive/zero separation; it is not an unsupported floating-point rank test.

The complexity conclusion is polynomial in the numerical degree when the ambient dimension is fixed. It is not a polynomial bound uniform in $N=n^2$, nor a bound polynomial in the bit length of the degree. The zero form and $N=1$ do not break the construction. The algorithm concerns the orbit closure of its specified input form; it is not silently substituted for the full permanent-pencil image.

The bounded-binary64 calculations in the separate large replay records are explicitly integer calculations with intermediate magnitudes below $2^{53}$, not tolerance-based numerical ranks. The formal maps, source multiplicities, and selected minors remain essential to the proof.

## 8. Completed finite reports and personal checks

The following are the controlling complete records under `analysis/multiplicity/certificates/`. Full hashes and binding results are in `analysis/referee_III/SEAL_BINDINGS.json`.

| Record | Certified scope | SHA-256 |
|---|---|---|
| `foulkes66_regenerated/COMPLETE_REPLAY.json` | All 457 components; four-type kernel upper bound, not equality | `856ed631ed8f16ef809bbc36c0bd66702b2690af4fb50193ca7a59efe7a2c52b` |
| `foulkes67_regenerated/COMPLETE_REPLAY.json` | All 140 full blocks and 2,393,625 entries | `a912121b4dc083ddf0a523e3cba9fe9119239587fec9bc97fedaaa6d83073ed7` |
| `weighted13_regenerated/COMPLETE_REPLAY.json` | All 47 charges; 139,246 rows; 2,281,406,464 reconstructed entries | `b4418178a1bcf2f5c2a2ad3ab1ad94d95cdaac6df177efaa406395f8a0be5b73` |
| `weighted13_regenerated/WEIGHTED13_COMPLETE_DEPENDENCY_SEAL.json` | 111 current retained files linking foundation and final replay | `fd781866d5419183dfff0271c0f8130438a69c60b82da45d3a1780acc967a441` |
| `rectangle15_regenerated/COMPLETE_REPLAY.json` | Sixteen complete selected squares; 178,395,599 entries; all exact determinants; full source-curve and 183-module prerequisites | `1ddc62e7eb6cab221fc6fd0fd16e3bd352e4e6ab04bbf42ef80b944a5465c11e` |
| `tail15_regenerated/TAIL15_COMPLETE_DEPENDENCY_SEAL.json` | Complete tail-fifteen filtration, including reconstructed septic-one system | `83cf62069cc3f1df74fa06c2761cb4b1ffa5f5f5901c66f2ab5da40d559640e2` |
| `tail15_regenerated/TAIL16_COMPLETE_DEPENDENCY_SEAL.json` | Complete upper bound 8,311; unused zero-partner maps excluded | `2e55a4eb3181aeb2386d59536db90695b038e013cc4dc9daa92f3d572e60eeb4` |
| `catalecticant_tail_regenerated/COMPLETE_REPLAY.json` | Complete cubic source, all 75 types/2,813 copies, rank-one jets | `5ccd2ba8f31d0e045ff841b7cf436f810dbe0d8b3853461e1062ebc9d342e196` |
| `normal_projection_regenerated/COMPLETE_REPLAY.json` | All 53,460 Jacobian entries, 220 coefficients, and six selected minors | `ab6157129df1ca37c58d068340924dd38fa11cb020bdc09c5ad92bfb84fa96d1` |
| `small_character_counts_COMPLETE.json` | Complete stated character inventories and capacities, using exact recurrences | `754c390ab5b0de3e1f52aaf0a144e8adda6123749162046703d79b9ab48da044` |

I also inspected the current reports for the cubic seven-row comparison, small staircase arithmetic, tridiagonal cores, 156 graph generators, determinant slice, quartic representation, exact sixth-map kernel, asymmetric maps, all tail-thirteen systems, Koszul/Young maps, catalecticant geometry, binary cubic Hessian pair, symbolic cross-return identities, and polar projection. Their hashes and exact reported scopes are collected in `analysis/referee_III/ADDITIONAL_FINITE_REPORTS.json`.

My separately written `independent_small_checks.py` verifies all 156 graph words, all 583 rectangle flags, the entire printed $h_{6,7}$ table, the cubic Macaulay certificate, the quartic theta coefficients, and the first-order Chern/Bézout extremes. All checks passed. The large arithmetic has not been recast as my own independently implemented replay.

## 9. Literature assessment and source limits

The source coverage is complete at the level needed for the paper’s **claims about those sources**. The report file `SOURCE_COVERAGE.tsv` lists each bibliography key, exact primary URL, local source file, SHA-256, opened locator, and actual reading scope. Source text is kept outside deliverables. The principal comparisons are:

- Mulmuley and Sohoni (2008) supply the multiplicity necessary inequality and the obstruction framework. The paper does not claim that framework as new.
- Mignon and Ressayre (2004), Landsberg, Manivel, and Ressayre (2013), and the September 2026 cubic-border preprint establish earlier geometric separation context. The new equal-size contribution is a representation-level comparison with explicit functions, not the bare fact of equal-size separation.
- Bürgisser, Ikenmeyer, and Panova (2019) already prove an all-copy small-degree saturation statement, as well as their no-occurrence theorem. The improved degree restriction is carefully compared with the former, not merely with the headline no-occurrence theorem.
- Reichstein and Vistoli (2017) give the determinant-image dimension. Their theorem does not give the new permanent-image formula. Xie’s critical-locus dimension is also a different invariant and does not replace that formula.
- The canonical Foulkes calculation is narrower in ambient dimension but stronger about a specified map than the newly found abstract sixth-power embedding result. The revised contextual paragraph states this correctly.
- Kadish and Landsberg’s arXiv v1 first-part assertion is not used beyond what its proof supports. The manuscript gives an explicit binary counterexample to its overbroad first branch and retains the valid necessary conditions and normalization description.
- Classical results on determinantal surfaces, grade-three Gorenstein ideals, matrix identities, invariant bounds, and Hilbert functions are cited with the hypotheses actually used. The recent Sheshadri, Bernardi–Jelisiejew–Reig Fité, and Xie preprints are not described as having proved stronger statements than their opened primary versions.

Fresh searches also located Sarkar’s October 2026 preprint, arXiv:2610.07929v2. Its Theorem D, p. 3, concerns stable **ambient** plethysm coefficients under an inner-degree condition $m\ge\lambda_1$. This is adjacent context for the coefficient-stability discussion. It does not prove determinant or padding restriction ranks, and its inner-degree condition fails for the nonic tails 10, 13, 15, and 16 used here. The exact primary PDF and receipt are retained under `analysis/referee_III/external_not_for_delivery/sarkar_2026v2/`. This is a contextual literature observation, not an additional dependency of the manuscript’s finite-map theorems.

Search coverage cannot prove a universal absence of earlier work. I found no primary result in the searched literature that already asserts the exact quaternary permanent-image formula, the complete fixed-direction comparison in the stated range, or the specific finite restriction conclusions here. The novelty assessment is limited to the exact comparisons and primary statements opened, not an assertion that every related publication has been exhausted.

## 10. What remains unproved, and what is merely a verification limitation

The following are mathematical questions explicitly left open by the manuscript:

1. At coefficient degree 13 and label $(69,16,16,16)$, exhibiting at least 8,312 independent determinant equations in the **complete** highest-weight space. The established padded kernel upper bound 8,311 alone does not provide this.
2. The exact padded multiplicity and determinant multiplicity at that label.
3. The polar hypersurface’s numerical degree, highest weight, expanded coefficients, and complete multiplicity comparison.
4. Complete permanent multiplicity formulas beyond the explicit lower bounds, practical low-degree padded gaps, and a classification of strict directions with more than $2m$ rows.
5. Uniform control of all early stretches while the partition direction varies. Eventual reverse comparison in each fixed direction does not settle this.

They are not unfinished proof obligations for an asserted theorem. Conversely, the previously pending h67, last-row-thirteen, rectangle-fifteen, endpoint, and uniform-dimension independent checks are now completed in the precise senses recorded above.

The remaining review limitations are methodological: this is an AI referee; full external papers were not all independently re-proved; the largest finite arithmetic is relied on through the separate complete replay records; and the mathematical source review is distinct from full PDF layout inspection. The final method statement is consistent with those limits. No manuscript edit was made by this referee.

## 11. Reproducibility record

The following original referee files accompany this report:

- `analysis/referee_III/READ_LOG.md`: chronological reading and formal-check record.
- `analysis/referee_III/FINAL_MANIFEST.json`: exact final main/input snapshot, source hashes, and line counts.
- `analysis/referee_III/SOURCE_COVERAGE.tsv`: exact primary-source passage coverage; no external source text.
- `analysis/referee_III/SEARCH_LOG.md`: independently issued search queries, date, relevant primary URLs, and scope distinctions.
- `analysis/referee_III/independent_small_checks.py` and `INDEPENDENT_SMALL_CHECKS.json`: independently implemented small exact checks.
- `analysis/referee_III/inspect_seal_bindings.py` and `SEAL_BINDINGS.json`: 171 retained-file bindings, no mismatches or unresolved paths.
- `analysis/referee_III/SEAL_REVIEW_SUMMARY.json` and `ADDITIONAL_FINITE_REPORTS.json`: personally inspected final report summaries and hashes.
- `analysis/referee_III/uniform_replay/REPLAY.json` and `BRIDGE_REPLAY.json`: fresh referee executions of the three local ranks and all finite bridge sizes 17–24.

External downloaded sources remain under directories explicitly marked `external_not_for_delivery` and are excluded from the deliverables.

## 12. Final additional statement-only reproofs

After the principal referee report was complete, two further independent records were frozen and read in full by this referee:

- ADDITIONAL_BLIND_DISCRIMINANT.md, SHA-256 8a27625a469174ecce9b284f3492d24f65fd842e4dff9815dbf2d7a6f4cad969.
- ADDITIONAL_BLIND_FIXED_AMBIENT_ALGORITHM.md, SHA-256 f9a3311367a9e2fc4c534e85fe69e0d046ae4fbd6531268c464bf2634f39063d.

Both are under analysis/multiplicity_blind/, with their precise freeze in ADDITIONAL_BLIND_FREEZE.md and ADDITIONAL_BLIND_MANIFEST.json. Their worker states that no manuscript or existing source proof was read. I reviewed the arguments; I did not participate in deriving them.

The discriminant proof is complete subject to its explicitly identified classical discriminant properties and Xie's theorem. The Grassmannian incidence calculation treats both intersections with the singular locus and tangency at smooth points. It gives the inclusive endpoint $k=2m$, and the separate kernel-vector argument correctly handles every deficient restriction map. The cyclic highest-weight vector generates one specified irreducible copy, so nonzero restriction implies injectivity of that copy without making a full-multiplicity claim. The Haar normalization, standard complex-Gaussian convention, integer-grid existence bound, and positive-padding vanishing are correct, including the smallest case $m=3$.

The fixed-ambient-dimension proof gives a complete, different exact algorithm via the orbit pullback into the polynomial ring in $N^2$ matrix entries. At each degree it retains actual products of the original generators, which prevents untracked coefficient-height growth. Weight blocks and simple-root kernels recover the multiplicity; exact elimination has polynomial bit complexity at fixed $N$. The cases $d=0$, $f=0$, $N=1$, and invalid labels are included. Its complexity is polynomial in the numerical value $nd$ and input bit length at fixed $N$, with no assertion of polynomial dependence on $\log d$ or uniformity in $N$.

These additions strengthen the independent proof record and require no change to the manuscript's mathematical scope. The small typographical expression for the conjugate Gaussian exponent in the independent note does not affect its immediately stated moment formula or any manuscript statement.
