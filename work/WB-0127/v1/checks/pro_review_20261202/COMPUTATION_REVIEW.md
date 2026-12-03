# Exact computation and cubic-proof audit

GPT-6 Astra Pro (OpenAI), 2 December 2026. Separate mode and effort setting are not exposed by the runtime. Run /root/p01_recursion.

## Scope and provenance

This report concerns only E_CXA_08_POWERSUMS. I read the complete submitted paper, including its proof, before checking the mathematical argument. Mathematical checks below are therefore targeted proof checks. I wrote the C++ and Python implementations independently from the stated formulas, before inspecting the public workbench. That is an independent implementation, not a blind independent mathematical re-proof and not a replay of the original programs.

The submitted source is input/E_CXA_08_POWERSUMS/ours/paper.tex, SHA-256 58e338ef5fa73b6209584b5d4fadb29330d6ce30a211f832c875da6301512db9. The 88 triples were extracted directly from its displayed table. The input file cubic_hypergraph.txt has SHA-256 7b283509679c69ce6a7ec6a69f12094596204c5e72c252c7698a95bd657d5c83. Its order is left to right across the displayed groups, then down; a line of the extracted file contains one group of four triples. The vertex names A and B mean 10 and 11. Each triple is in increasing vertex order.

The check covers the cubic coefficient and its implication for Theorem 3; the five auxiliary computation claims; the sign identity on small hypergraphs; the explicit Latin-square construction; the elementary constants, dimension thresholds, and integer rounding in the bounds. Published large Latin-square/cube enumerations are distinguished from new executions below.

## Execution status

The complete 88-edge wedge calculation has reproduced 336 perfect matchings, 8,564,818 unordered decompositions, and signed count +2690. With the specified edge order, the invariant evaluation is

\[
P_J(w_{22})=-22!\,2690
=-3\,023\,561\,957\,721\,764\,659\,200\,000.
\]

Both formulas have now completed and agree on all six explicitly defined inputs, including n=22. The final exterior run took 109.863 seconds and the direct incidence-colour run took 301.289 seconds. The latter gives signed total -2690, exactly the exterior total after the fixed global sign. The final source hash is 72d29910f915c88f1287f04a740135d6d95ede08de01d0e27d6ccffdb2c69f44. Per-run receipts and cubic_results.json bind every execution to that source and the extracted input.

A separate model instance, /root/p01_math, independently implemented dancing-links exact cover without memoization. Its six outputs agree with the exterior signed counts; the final recorded main run took 14.0226 seconds. That is a separate implementation and execution, attributed to that instance, not to this agent. I subsequently read its full source and checked the cover/uncover recursion, unique enumeration, prefix-mask parity, and overflow guard. Its DLX_RECEIPT.json records the exact source, input, and output hashes.

For the source companion directory next_version/reproducibility, I added a portable runner for that unchanged DLX source and executed it there on all six inputs. This fresh replay also passes; the main replay took 14.0726 seconds. It is a replay by this agent of the separate instance's implementation, not a second claim of independent authorship. The packaged small-identity program was also rerun successfully. The companion directory contains no binaries or external source documents.

The actual revised cubic text and table were checked against these results. The 88 triples are unchanged. The checked manuscript SHA-256 is 4ede7a4e440699197972f9ff3d668ab258dab51caa15132b4c2f00012a7ec946; FINAL_SOURCE_CHECK.json records the scope. There is no remaining computation gate for this section.

## Exactly specified coefficient inputs and results

For the auxiliary checks, the input is the first n groups of four triples in the displayed order, not an unidentified graph with the same regular degree. The completed values are:

| n | Edges | Perfect matchings | Unordered decompositions | Signed wedge count | Signed colour count |
|---:|---:|---:|---:|---:|---:|
| 11 | 44 | 32 | 1 | -1 | +1 |
| 15 | 60 | 85 | 1 | +1 | +1 |
| 18 | 72 | 157 | 149 | +13 | -13 |
| 20 | 80 | 243 | 78,366 | -104 | +104 |
| 21 | 84 | 278 | 383,273 | +599 | +599 |
| 22 | 88 | 336 | 8,564,818 | +2690 | -2690 |

The sign relating the two columns is \(\alpha(J)\beta\) below; it is -1,+1,-1,-1,+1,-1 in the six cases. Thus opposite signs in the two conventions are expected and do not indicate disagreement.

### Input identification issue in the submitted auxiliary claims

The submitted paper states that graphs of regular degrees 11,15,18,20,21 have decomposition counts 1,2,99,2914,152765 and absolute signed counts 1,2,11,150,147. It does not specify their edges, say that they are prefixes, or attach a program or input file. Those statements cannot be rerun literally from a regular degree alone.

The public workbench was inspected through the GitHub tree, branches, tags, and commit APIs. At the observed commit 0777f8695de52aa871ec058e8586d6987f606256, the sole branch was main, there were no tags, and the recursive tree contained WB-0002 and WB-0015 but no power-sum programs or records. The API response hashes and URLs are recorded in SOURCES.tsv. Relevant attached catalogue entries likewise supplied no such input. The source agent separately found no additional current-paper graph record.

This does not refute the historical numbers: the original graphs could be different. It establishes an input/provenance gap. Under root decision D009, the corrected source replaces those five anecdotal counts by the explicitly identified prefix examples above, and records the original unrepeatable claims here. The principal 88-edge input is fully specified and its stated count has been reproduced.

## Exact algorithms and their proof

### Enumeration of perfect matchings

The program first verifies that every displayed group covers all twelve vertices exactly once, that all triples are distinct, and that every vertex has degree n. It recursively chooses the least uncovered vertex and tries every incident edge disjoint from the vertices already covered. When all twelve vertices are covered, it stores the four edge indices in increasing order.

Every perfect matching is obtained exactly once: at each recursive state its unique edge through the chosen uncovered vertex is forced within that matching. No floating-point comparison affects this enumeration. The main instance produces 336 matchings.

### Algorithm W: exterior shuffle signs

A state R is the 128-bit mask of edges still to be assigned to matchings. A deterministic scan seeks an uncovered edge with the fewest compatible perfect matchings, stopping once zero or one choice is found. If an unseen edge has zero choices after a one-choice pivot is selected, the forced branch subsequently returns zero; this early stop affects only work performed. For each compatible perfect matching M containing the selected edge, the program recurses on R minus M.

Every unordered decomposition is counted once, because precisely one member of a decomposition contains the selected edge, and the same assertion applies recursively. Let the four selected edge indices be \(i_0<i_1<i_2<i_3\). Their zero-based positions in the ordered remaining arguments are

\[
\operatorname{pos}_R(i_j)
=\#\{i\in R:i<i_j\}.
\]

Moving those four arguments to the front has sign

\[
(-1)^{\sum_{j=0}^3(\operatorname{pos}_R(i_j)-j)}.
\]

The value of q on the selected four basis vectors is the sign of the twelve-vertex sequence obtained by flattening their internally increasing triples. Multiplying these two signs gives the recursive weight. This is the exterior-product evaluation on the remaining ordered arguments.

Because q has even degree four, permuting entire matching blocks has sign +1. The usual exterior-product expansion of \(q^n\) sums over all ordered matching blocks, so its value is n! times the signed unordered sum produced by the recursion. No extra factorial is omitted.

### Algorithm C: incidence-colour signs

This recursion chooses a pivot only among uncovered edges containing vertex 0, taking one with the fewest compatible matchings. Thus its branching rule differs from Algorithm W's choice among all edges. Every perfect matching contains exactly one edge through 0, so a valid decomposition is still enumerated once.

The next selected matching receives the next colour. Suppose U is the set of previously assigned edges and M is the newly selected matching. For each edge i of M and each vertex v of i, the new inversion count is

\[
\#\{j\in U:v\in J_j,\ j>i\}.
\]

Indeed the old colour is smaller than the new colour; it gives an inversion in the incidence list precisely when its old edge occurs after the new edge. A matching uses each vertex once, so there is no pair within the new colour class to add. Multiplying these signs over the recursion gives exactly the product of the twelve incidence-colour permutation signs in the paper's equation (value), without using vertex-wedge signs.

Relabelling all n colours changes each vertex determinant by the same permutation sign. There are twelve vertices, so the total multiplier is the twelfth power of that sign, namely +1. Consequently every unordered decomposition contributes n! proper colourings of the same sign, regardless of the canonical adaptive matching order. The algorithm's signed result multiplied by n! is precisely \(P_J(w_n)\).

### Cache validity, pruning, and integer arithmetic

Both methods memoize only the remaining-edge mask. In the exterior recursion the future ordered argument list is determined by that mask. In the colour recursion the only interaction with the past is through the set U of used edges: every past label is less than every future label, and the inversion expression above does not depend on the decomposition of U into earlier colour classes. Therefore the cache key loses no information relevant to the suffix count.

The final program uses a fixed array of \(2^{20}\) cache slots and compares the entire 128-bit key before using an entry. A hash collision replaces a stored answer; it never equates different states. It changes runtime only. Necessary feasibility pruning in Algorithm C rejects a state only if some uncovered edge belongs to no perfect matching contained in the remaining edge set.

Counts are exact 64-bit integers with explicit overflow checks; all recorded counts are far below the limit. Signed totals are checked against the unsigned count. Factorial multiplication uses an unbounded decimal digit routine, so the displayed \(n!\)-multiple is exact. Floating-point values in the output describe elapsed time only.

## The coefficient-to-theorem implication

For an ordered edge list J, define

\[
\alpha(J)=(-1)^{\#\{(u,v,a,b):u<v,\ a\in J_u,\ b\in J_v,\ a>b\}},
\qquad
\beta=(-1)^{\binom m2\binom n2}.
\]

The first sign changes edge-major generator order into vertex-major order while keeping the incident edges in order. The second changes colour-major order into vertex-major order. The two exterior expansions in the submitted proof therefore give the more explicit identity

\[
P_J(w_n)=\alpha(J)\beta\,
q_k^n(e_{J_1},\ldots,e_{J_{2kn}}).
\]

For the cubic calculation m=12, so beta is always +1. The full graph has alpha=-1. A nonzero signed unordered count implies \(q_2^{22}\ne0\), hence \(q_2^n\ne0\) for all \(n\le22\): if a lower power vanished, multiplying it by the remaining power would force the twenty-second power to vanish. Theorem (dual) then gives \(4n\in E_3(n)\) throughout this range.

The symplectic k=1 case has
\[
\nu_3(1)=\tfrac12\binom63=10.
\]
Thus for \(11\le n\le22\), degree 2n does not occur, degree 4n does occur, and the previously established divisibility \(E_3(n)\subset 2n\mathbb Z\) excludes a smaller positive degree between them. The claimed \(e_3(n)=4n\) follows. This is a targeted check of the argument after reading it, supported by fresh exact computations.

## Small sign and Latin-construction checks

The independent Python program check_small_identities.py directly enumerates proper edge colourings and independently evaluates the wedge recursion. It checks the explicit alpha/beta sign and the n! factor in 24 cases: eight base hypergraphs, each in its original edge order, reversed edge order, and with a cyclic relabelling of vertices. The base cases include D=3,k=1,n=1,2,3; D=3,k=2,n=2; D=5,k=1,n=2; two repeated-argument cases whose signed values must vanish; and the smallest Latin construction. All 24 pass. These are targeted finite tests, not a proof by exhaustive checking of all hypergraphs.

Independent Latin-square enumeration gives:

| Order | Number of Latin squares | Column-sign sum A(t) | Row-column-sign sum | A(t) modulo t+1 |
|---:|---:|---:|---:|---:|
| 2 | 2 | -2 | 2 | 1 |
| 4 | 576 | 576 | 576 | 1 |

Thus the smallest two cases check the stated column-sign convention and Glynn congruence, including the negative A(2).

The explicit construction from Theorem (bounds)(ii) is then generated in the stated sigma,s,u order. Its perfect matchings are enumerated, each is checked to have constant sigma, and the coefficient is compared with

\[
\frac{n!}{(t!)^{2^{D-2}}}A(t)^{2^{D-2}}.
\]

| D | t | n | Edges | Perfect matchings | Unordered decompositions | Invariant value |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 4 | 8 | 4 | 1 | 24 |
| 3 | 4 | 8 | 32 | 48 | 576 | 23,224,320 |
| 5 | 2 | 16 | 32 | 16 | 1 | 20,922,789,888,000 |

All three agree exactly with the Latin-square formula. The complete 3-partite order-2 hypergraph additionally has 24 proper colourings and signed value 24, checking the paper's distinct Latin-cube definition at t=2.

The cited Latin-cube order-4 nonvanishing and published large Alon–Tarsi computations were not independently re-enumerated by this agent. Their exact source support is covered by the separate source audit. The current paper gives no large numerical cube count to reproduce; its use is the nonvanishing assertion of the cited result.

## Constants, thresholds, and rounding

The exact dimension identity is

\[
\frac{\binom{2Dk}{D}}{2k}
=\binom{2Dk-1}{D-1}.
\]

It follows directly by cancelling factorials, and is also checked with integers for twenty pairs D in {3,5,7,9}, k in {1,2,3,4,10}. The elementary estimate of the binomial coefficient gives the printed lower constant, which can be simplified to

\[
c_D=\frac{((D-1)!)^{1/(D-1)}}D,
\qquad
c_D^{D-1}=\frac{(D-1)!}{D^{D-1}}.
\]

The program checks this rational identity and obtains \(c_3^2=2/9\), hence \(c_3=\sqrt2/3\). For cubics the dimension thresholds at k=1,2,3 are exactly 10,55,136. These verify the printed intervals 11–55 and 56–136.

For the upper bound put \(a=2^{D-2}\), \(N=\lceil n/a\rceil\). If N=1, the odd prime 3 gives degree 2n. If N is at least 2, Bertrand's prime can be chosen with \(N<p<2N\); since p is an integer,
\[
p-1\le 2N-2<2n/a.
\]
The strict last inequality is the exact relation \(N-1<n/a\), so there is no ceiling error at multiples of a. Also \(p-1\ge N\), which verifies the required \(a(p-1)\ge n\). The asymptotic coefficient is \(1/a=2^{2-D}\), equal to 1/2 for cubics. The three-prime degree sum is \(n((2r+3)-3)=2nr\), giving coefficient \(3\cdot2^{2-D}\), equal to 3/2 for cubics.

The Python program performs 3,996 finite exact checks of these integer roundings for odd D in {3,5,7,9} and 2≤n≤1000, and checks that \(\lceil n/2^{D-1}\rceil\) is precisely the least k satisfying the conditional Alon–Tarsi construction's capacity. These tests are arithmetic guards; the displayed symbolic arguments establish the general identities and bounds.

## Reproducibility and attempted runs

From this directory, the complete offline commands are:

    python check_small_identities.py
    python run_cubic_checks.py

The second command builds count_cubic.cpp using g++ with C++20 and optimization, then runs the two methods on all six identified inputs. Python uses only its standard library; the C++ program uses only the standard library and the compiler's unsigned 128-bit integer type. No downloaded implementation, package installation, network request, or saved executable is required.

The first implementation tried unbounded memoization. One large colour run was killed with exit 137, and its paired wedge run was interrupted; neither yielded a claimed coefficient. The bounded-cache implementation completed the wedge main count. A fixed-order point-0 colour traversal was then interrupted for cost, after completed prefix results, and replaced by the equivalent least-available point-0 pivot. ATTEMPTS.json preserves the completed intermediate receipts. Final receipts bind executions to the exact source and input hashes. These unsuccessful executions are documented as attempts, not successful checks.

The original workbench programs were not available and were not replayed. The delivered computation programs are original review implementations. Fetched repository metadata and external source copies remain outside the return directory; their hashes and locators are sufficient to recover the provenance.
