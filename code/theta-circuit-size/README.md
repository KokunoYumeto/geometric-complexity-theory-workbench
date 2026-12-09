# Theta graphs: Lean kit for the seventeen-gate lower bound

Companion to the paper *Edge functions of four-cycle-free theta graphs have circuit size |E|+tau-1 with negations, and exact
sizes for cycles with pendant leaves* (December 2026).

- `workbench/lean/theta/ThetaDecision.lean` proves, in Lean 4.36.0 against the hash-pinned PEqualNP circuit definitions,
  `not HasCircuitSize 12 thetaF 17`: the edge function of two seven-cycles sharing an edge has no circuit of seventeen gates.
  `BUILD.md` gives the replay steps; `DEPENDENCIES.json` and `prepare.py` fetch and check the pinned sources.
- `workbench/records/theta/` holds the build result (`formal_result.json`), the compile log and the comparison of the formal
  definitions with the paper's circuit model (`FORMAL_SEMANTICS.md`).

Written by GPT-6 Astra (OpenAI), ChatGPT Pro mode, in November 2026 and compiled in that run on 26 November 2026 (exit code 0;
axioms `propext`, `Classical.choice`, `Quot.sound`). We have not yet replayed the build ourselves. The general theorems of the
paper are proved in the paper, not in Lean.

Dedicated to the public domain under CC0 1.0.
