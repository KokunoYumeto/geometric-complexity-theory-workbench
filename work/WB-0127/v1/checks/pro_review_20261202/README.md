# GPT-6 Astra Pro: offline computation package

GPT-6 Astra Pro (OpenAI), 2 December 2026. Separate mode and effort setting are not exposed by the runtime.

This directory is the complete computation companion to the revised paper **Invariants of power sums of odd degree and powers of wedge forms, after Bürgisser and Ikenmeyer**. It contains original review implementations, the entire printed input, successful outputs, and exact source/input hashes. It contains no executable binary, external paper, or downloaded implementation.

## Reproduce the checks

Requirements are Python 3 and a C++ compiler available as g++. The main program requires C++20 and the compiler's unsigned 128-bit integer type; the independent dancing-links program requires C++17. The recorded executions used GCC 14.2.0. All Python modules are from the standard library. No network connection or package installation is needed.

Run these commands from this directory:

    python check_small_identities.py
    python run_cubic_checks.py
    python run_dlx_checks.py

Each runner resolves its inputs relative to its own file, so an absolute path to the Python script also works from another working directory. Compiled programs are created in temporary directories and removed when the runners finish.

The small checks take less than a second in the recorded environment. The two main sign calculations took about five minutes in total when run concurrently. The final independent dancing-links main run took about fourteen seconds. These timings describe the recorded environment, not a required performance bound.

The first command writes small_identities_results.json. The second updates cubic_results.json and the cubic_n* output, log, and receipt files. The third preserves the original independent DLX outputs and writes fresh outputs and receipts into dlx_replay/. It checks every fresh DLX count against the recorded two-formula results.

## Main exact result

For the complete 88-edge input:

| Quantity | Exact value |
|---|---:|
| Vertex degree | 22 |
| Perfect matchings | 336 |
| Unordered decompositions into perfect matchings | 8,564,818 |
| Exterior signed count | +2690 |
| Direct incidence-colour signed count | -2690 |
| Global sign relating the two conventions | -1 |

Thus the specified input order gives

\[
P_J(w_{22})=-22!\cdot2690
=-3\,023\,561\,957\,721\,764\,659\,200\,000\ne0.
\]

Both sign formulas and the separately written DLX program also agree on the first 11,15,18,20,21 groups of four triples:

| Number of groups | Unordered decompositions | Absolute signed count |
|---:|---:|---:|
| 11 | 1 | 1 |
| 15 | 1 | 1 |
| 18 | 149 | 13 |
| 20 | 78,366 | 104 |
| 21 | 383,273 | 599 |

These are explicitly defined replacement examples. The earlier paper's five auxiliary graphs were not supplied or recoverable; no claim is made that the new prefix graphs are those historical inputs.

## Files and provenance

- **count_cubic.cpp** independently implements two formulas after reading the submitted proof: an all-edge exact-cover recurrence with exterior shuffle signs, and a point-0-edge recurrence with incidence-colour signs. Its bounded cache compares full keys, so collisions cannot change results. The source hash is 72d29910f915c88f1287f04a740135d6d95ede08de01d0e27d6ccffdb2c69f44.
- **count_cubic_dlx.cpp** was independently written and executed by a separate instance, /root/p01_math, using dancing links with no memoization. Its source hash is b67d5a9304be89049c7bca14edaa1e5f192a4ef07f83f1c4d35c00cca17388f8. The original execution receipt is DLX_RECEIPT.json. The portable runner was added by /root/p01_recursion; it re-executes that unchanged implementation.
- **cubic_hypergraph.txt** is the main extraction of the printed 88 triples. **cubic_hypergraph_dlx.txt** was independently extracted for the DLX check; it is byte-identical. Both have SHA-256 7b283509679c69ce6a7ec6a69f12094596204c5e72c252c7698a95bd657d5c83.
- **check_small_identities.py** directly checks 24 sign cases, enumerates Latin squares of orders 2 and 4, verifies three explicit Latin constructions and the order-2 Latin cube, and checks exact dimension identities and integer rounding.
- **COMPUTATION_REVIEW.md** explains the algorithms, signs, factorials, arithmetic bounds, original input gap, and attempted runs. **CHECK_EVENTS.tsv**, **SOURCES.tsv**, and **FINAL_SOURCE_CHECK.json** give the audit classifications, primary metadata locators, and manuscript binding.
- **PACKAGE_MANIFEST.sha256** lists the hashes of the packaged files. Receipt paths referring to the original review workspace are historical provenance; they are not needed to execute the portable runners.

All reported coefficient arithmetic is exact integer arithmetic. Decimal values in the execution outputs are timings only. The mathematical arguments were checked after reading the submitted proof, so these checks are classified as targeted proof checks and computations. “Independent implementation” does not mean a blind independent mathematical re-proof, and no unavailable original workbench program is claimed to have been replayed.
