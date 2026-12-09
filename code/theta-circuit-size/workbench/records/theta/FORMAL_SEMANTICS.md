# Literal HasCircuitSize audit and successful build

## Result and exact scope

`ClosingTheta.not_hasCircuitSize_seventeen` proves `¬ PEqualNP.MetaComplexity.HasCircuitSize 12 ClosingTheta.thetaF 17`. It has no hypotheses. Its source is the original 302-line file `workbench/lean/theta/ThetaDecision.lean`; the returned-file SHA-256 is `7215e5fd015615b1db13d9b6a126446280f62cce18e31b121f52b2d19c08a1ad`. A successful recompile of this exact returned file finished on 26 November 2026 at approximately18:53UTC. The proof and its generic group-to-cover lemma print only the axioms `propext`, `Classical.choice`, and `Quot.sound`.

The theorem is a literal lower bound on every circuit admitted by the definition, not an upper-witness check or a conditional graph lemma. The exact-size upper bound is separate mathematical and exhaustive finite work; this formal file does not claim to formalize all theta graphs or all decorated cycles.

## Comparison with the attached statement and model

The attachment contains the mathematical model and the previous audit of the public definitions, but no `.lean` file in the extracted source tree. Its prior final audit, `ours/THETA_CIRCUIT_SIZE/workbench/research/final_mathematical_audit.md`, lines38–50, and its paper Section1 specify the following literal model. The actual imported public definitions were read directly and compared field by field:

| Feature | Imported definition and locator | Comparison |
|---|---|---|
| Gate data | `CircuitLowerBounds.lean`, lines45–50: operation and ordered list of natural indices | Allows repeated indices and arbitrary references. |
| Circuit data | same, lines52–56: gate list and natural output index | No extra well-formedness hypothesis is silently imposed. |
| Evaluation | same, lines59–65: left fold, append one value, `getD false` | Future and out-of-range operands read false, and out-of-range output reads false. |
| Empty and unary gates | same, lines35–41: conjunction/disjunction of entire operand list; NOT negates `headD false` | Empty AND is true; empty OR is false; empty NOT is true; NOT ignores later operands. |
| Size | same, lines68–69: list length | Every gate, including NOT, costs one; inputs are free. |
| Allowed basis/fan-in | `MetaComplexity.lean`, lines26–30: AND, OR, NOT and operand-list length at most two | Excludes MOD and MAJ even though the general operation type defines them. No external negation is free. |
| Existence predicate | same, lines37–40: a circuit, `FanInTwo`, size at most the bound, equality on every `Fin n → Bool` input | Exactly the predicate requested; no sampled-input or acyclic-normal-form substitution occurs in its statement. |
| Concrete function | original proof, lines108–113 | Thirteen labelled edges of theta(1,6,6), including the direct hub edge and both length-six paths. |

The imported definition files at public revision `f5238c8b9a5fe0bb379403d109cc933ea1e8302b` are byte-identical to those at the attachment's cited revision `554253c04c90db722fc689346a6947081d8c4dbc`:

- `CircuitLowerBounds.lean`: SHA-256 `695e454d3e424e2cae4fa4677741681eac11de0462d0d9bc087a0e6a6ba03f69`.
- `MetaComplexity.lean`: SHA-256 `863a9682c4e45a88aa71112f51d40cd2e308d2790acbcbcc4cf388cc8e8ce303`.

The source URLs, lengths, and hashes of all74 fetched project files are in the Lean folder's `DEPENDENCIES.json`. None of those external files is in the returned workbench.

## What supplies each proof step

The original proof constructs the no-four-cycle ordered-group cover, the labelled graph, the six disjoint edge witnesses for the cover lower bound, the semantic comparison of edge lists, and the final all-gate contradiction. It imports and applies jiaxun530's proved circuit normalization, first-group independence/residual-twin and branching-budget infrastructure, rebuilt from `L_meta_1549.lean` at the pinned revision. It imports fengqiaoqu's proved monotone theta theorem, rebuilt from `L_meta_615.lean` at the pinned revision. Neither imported theorem is postulated as an axiom. The final printed axiom dependency list excludes all unproved axioms and `sorryAx`.

The inference is exact: a hypothetical circuit of size at most17 can be minimized in the literal semantics; its first-branch graph gives at least six branches; the budget forces zero NOT gates; the proved monotone theta lower bound then requires at least18 gates. The generic covering lemma itself is proved here in Lean, rather than passed as an assumed property.

## Commands and reproducibility

The reusable fresh-build instructions are `workbench/lean/theta/BUILD.md`. In this workspace the exact successful final invocation was run from `theta-tools/project`, with the Lean4.36.0 `bin` directory prepended to PATH:

```sh
lake env lean /workspace/scratch/4146cedf6a01/deliverable/workbench/lean/theta/ThetaDecision.lean
```

Before that invocation, `lake build PEqualNP.Outside.L_meta_1549 PEqualNP.Outside.L_meta_615` rebuilt both external proofs and their project definition dependencies successfully. Mathlib's official cache at its pinned revision was used. The returned successful log is `formal_compile_final.log`, and `formal_result.json` records the exact hash, toolchain, and scope. An earlier failed elaboration used insufficient recursion depth and an implicit decidability instance; it was corrected before the successful theorem. No failed output is reported as a successful proof.
