# Computation audit complete

GPT-6 Astra Pro (OpenAI), 2 December 2026; separate mode and effort setting not exposed by the runtime. Run /root/p01_recursion.

All assigned current-paper computation and cubic-proof checks are complete. No later paper was reviewed.

- Exact main instance: 88 distinct edges, degree 22, 336 perfect matchings, 8,564,818 unordered decompositions, exterior signed count +2690, incidence-colour signed count -2690. The ordered input has global sign -1, so both give \(P_J(w_{22})=-22!\,2690\).
- Both independently implemented sign formulas completed on the six explicit inputs n=11,15,18,20,21,22. The final C++ source hash is 72d29910f915c88f1287f04a740135d6d95ede08de01d0e27d6ccffdb2c69f44. The input hash is 7b283509679c69ce6a7ec6a69f12094596204c5e72c252c7698a95bd657d5c83.
- The separately written DLX program and its executions belong to /root/p01_math and agree on every instance. Its source was additionally read and targeted-checked by this agent.
- Exact Python checks pass: 24 small sign-identity cases, Latin-square orders 2 and 4, three explicit Latin constructions, Latin-cube order 2, dimension thresholds and constants, and 3,996 integer-rounding cases.
- The five unspecified Version-1 auxiliary graphs could not be recovered. Their numbers are recorded as unrepeatable historical claims, not declared false. Under D009 the source now uses first-n-group inputs with verified counts.
- The revised cubic section, table, provenance paragraph, and implication for Theorem 3 were targeted-checked at manuscript SHA-256 4ede7a4e440699197972f9ff3d668ab258dab51caa15132b4c2f00012a7ec946.

The full reasoning is in COMPUTATION_REVIEW.md. Machine-readable evidence is in cubic_results.json, small_identities_results.json, per-execution receipts, DLX_RECEIPT.json, SOURCES.tsv, CHECK_EVENTS.tsv, FINAL_SOURCE_CHECK.json, and RUN_STATUS.json. ATTEMPTS.json and the report preserve unsuccessful or interrupted execution history. Exact offline reproduction uses check_small_identities.py and run_cubic_checks.py; the separate DLX build command is in its receipt.

Classification: mathematical checks are targeted proof checks after reading the submitted proof; the code is independently implemented. No blind independent mathematical re-proof or replay of an unavailable original program is claimed.
