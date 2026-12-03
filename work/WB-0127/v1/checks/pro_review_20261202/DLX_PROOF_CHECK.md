# Independent DLX execution and targeted correctness check

**Item:** E_CXA_08_POWERSUMS. **Date:** 2 December 2026.  
**Reviewer / implementation author:** GPT-6 Astra Pro (OpenAI), run `/root/p01_math`; a separate mode and effort setting are not exposed by the runtime.  
**Classification:** exact integer computation using a separately written implementation, with a targeted correctness check. This is not a machine-checked formal proof certificate and is not an independent mathematical re-proof after reading the paper.

## Input and independence

`count_cubic_dlx.cpp` was written without reading the other computational reviewer's implementation. It uses standard dancing links for Algorithm X without memoization, and independently generates the perfect matching rows from the printed triples. Its independence is at the code and execution level: it uses the same submitted graph and the already read exterior-sign identity of the paper.

The 88 triples were independently extracted from the original TeX table in displayed order, reading each row from left to right and each group of four triples in its printed order. Their token sequence agrees with the other reviewer's input. No unpublished historical program or missing auxiliary graph is claimed recovered.

- Original manuscript SHA-256: `58e338ef5fa73b6209584b5d4fadb29330d6ce30a211f832c875da6301512db9`.
- DLX input SHA-256: `7b283509679c69ce6a7ec6a69f12094596204c5e72c252c7698a95bd657d5c83`.
- Final C++ source SHA-256: `b67d5a9304be89049c7bca14edaa1e5f192a4ef07f83f1c4d35c00cca17388f8`.
- Compiler: GNU g++ 14.2.0; flags `-std=c++17 -O3 -DNDEBUG -Wall -Wextra -Wpedantic`.

The final guarded source compiled without diagnostics. Each of the six executions exited successfully. `DLX_RECEIPT.json` records executable, input, source, output and log hashes, start times and measured runtimes. `dlx_input_receipt.json` records extraction provenance. No binary is needed in the portable reproducibility bundle: the supplied source can be rebuilt.

## Matching generation

For parameter n, retain the first 4n triples of the full input. Each edge has three distinct vertices, written in increasing order. The program checks that all retained edges are different and that each of the twelve vertices has degree n.

To generate the perfect matchings, select the least uncovered vertex and try every edge through that vertex avoiding the vertices already covered. Repeat until all twelve vertices are covered. Every perfect matching is obtained exactly once: at each stage it has a unique edge containing the selected vertex, so the choices within that matching are forced. Conversely every completed branch is a perfect matching. Explicit depth and coverage checks rule out any other row length.

Each generated matching is stored as its four sorted global edge indices. A duplicate-row check follows the final sort. For the full graph there are exactly 336 rows. These form the exact-cover matrix with 88 columns, one per hypergraph edge, and four ones per row.

## Exact-cover recurrence

An exact cover of these columns by matching rows is precisely an unordered factorization of the entire edge set into perfect matchings. The DLX header list represents uncovered columns, and the vertical lists represent rows compatible with prior choices. Cover removes one column and all rows meeting it from the other column lists; uncover restores the changes in reverse order. Row links remain fixed.

At each search node, a deterministic column of minimum current size is selected. Every exact cover of the remaining columns has exactly one available row meeting that column. Branching over those rows therefore divides the solutions into disjoint exhaustive cases. Inductively every unordered cover is visited once, even though its rows were not ordered beforehand. A live column of size zero gives no solution; an empty header list gives one complete cover.

Two bit masks separately record the remaining edge columns and remove each chosen row. The DLX invariant guarantees that every chosen row is contained in the remaining edge set. Thus the active masks agree with the live headers throughout. Initially they cover exactly 4n columns, and every successful leaf has selected n rows.

## Exterior branch sign

Order the basis wedges by the printed edge order. For a selected matching with sorted edge indices e0 < e1 < e2 < e3, its local q2 value is the sign of the twelve-vertex sequence obtained by concatenating its four increasing triples. The program counts inversions in that sequence.

Let ri be the zero-based rank of ei in the current remaining edge list. Moving the four selected edges to the front, preserving the internal and remaining orders, has sign

\[
(-1)^{\sum_{i=0}^3(r_i-i)}=(-1)^{\sum_{i=0}^3r_i},
\]

because 0+1+2+3=6 is even. Each rank counts active columns below that edge index. The parity of the sum of those ranks is the parity of the active mask intersected with the XOR of their four prefix masks. This is exactly the program's two-word parity calculation, including every low-word bit's contribution to a high-word prefix.

Multiplying the shuffle sign by the matching's vertex sign gives its branch contribution. The product at a leaf is the coefficient sign of that unordered factorization. The selection order may depend on earlier choices, but interchanging whole blocks of four arguments has sign (-1)^(4·4)=1. Thus this sign is independent of the block-selection order. Every leaf contributes its correct sign once.

## Exact arithmetic and completed runs

The node counter has an explicit overflow guard. Before adding a successful cover, the unsigned total is checked against the maximum signed 64-bit integer. Since the absolute signed accumulation is always at most the unsigned count, this prevents overflow of the signed accumulator too. Bit positions stay below 88; the low/high split avoids shifting by the word width. The DLX arrays have an explicit capacity check. Input parsing, regularity and duplicate checks execute in the final build; the proof of these invariants does not rely on enabled debug assertions.

| n | Edges | Perfect matchings | Unordered factorizations | Signed exterior total | Search nodes |
|---:|---:|---:|---:|---:|---:|
| 11 | 44 | 32 | 1 | -1 | 12 |
| 15 | 60 | 85 | 1 | +1 | 37 |
| 18 | 72 | 157 | 149 | +13 | 1,894 |
| 20 | 80 | 243 | 78,366 | -104 | 708,380 |
| 21 | 84 | 278 | 383,273 | +599 | 3,705,794 |
| 22 | 88 | 336 | 8,564,818 | +2,690 | 77,949,968 |

The final n=22 execution took about 14.02 seconds in this environment. Runtime is descriptive, not part of the mathematical conclusion. No sampling or probabilistic pruning is used.

For the printed order, the fixed sign between the contraction and exterior conventions follows from the two reorderings in the proof of Theorem 1. Its exponent is

\[
\sum_{u<v}\#\{(c,d)\in J_u\times J_v:c>d\}
+\binom{12}{2}\binom n2.
\]

For n=22 the sign is -1. Therefore

\[
P_J(w_{22})=-22!\cdot2690
=-3023561957721764659200000\ne0.
\]

The paper correctly states this up to its unspecified global sign. The receipt also records exact values for all five prefix fixtures.

All six completed outputs were compared with the other reviewer's exterior recurrence and incidence-colour recurrence. Unordered counts agree exactly. Exterior signs agree directly; incidence-colour signs agree after the fixed orientation conversion; all exact contraction values agree. `DLX_COMPARISON.json` records these comparisons. This compares completed outputs, without claiming that the DLX code directly implements the incidence-colour formula.

## Consequence and limits

The nonzero signed exterior total proves q2^22 is nonzero, and hence its lower powers are nonzero. The duality theorem supplies degree4n invariants nonzero at the cubic power sum for every n≤22. The checked dimension and degree-period lower bound excludes degree2n for n≥11, proving the exact minimum4n for11≤n≤22. The range2≤n≤10 is the known complementary-pair case.

The original smaller auxiliary graphs were not specified. The five smaller fixtures in this revision are explicitly the first n printed groups and are reproducible from the complete input. Their different counts do not numerically refute counts for unspecified earlier graphs. The final source makes this replacement explicit.

**Outcome:** PASS for the independent exact execution and the targeted code-to-mathematics check, with agreement across all three completed computational modes. No conclusion about the general all-k hyperpfaffian nonvanishing problem is claimed.
