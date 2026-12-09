# Literal theta lower bound: Lean build

`ThetaDecision.lean` proves the literal project theorem

```lean
¬ PEqualNP.MetaComplexity.HasCircuitSize 12 ClosingTheta.thetaF 17
```

The function is defined by its thirteen labelled edges in this file. The theorem has no graph, circuit-normalization, lower-bound, or monotonicity hypothesis. It is not a wrapper that assumes the desired lower bound. Its generic ordered-group-to-cover lemma is also checked. The exact 18-gate upper witness is proved in the mathematical paper and checked by the separate finite verifier; this Lean file states the lower bound only.

## Pinned environment

- Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- PEqualNP definition imports at `f5238c8b9a5fe0bb379403d109cc933ea1e8302b`.
- jiaxun530's `L_meta_1549.lean` at that same commit supplies proved normalization, first-branch and incidence-budget lemmas.
- fengqiaoqu's `L_meta_615.lean` at `554253c04c90db722fc689346a6947081d8c4dbc` supplies the proved monotone theta lower bound.

All source URLs and SHA-256 values are in `DEPENDENCIES.json`. The two definition files that determine literal circuit semantics are byte-identical at those two commits. No external source is copied into this deliverable. A fresh build fetches them to the chosen build directory.

## Fresh replay

Install the official Lean toolchain `leanprover/lean4:v4.36.0`, and make its `lean` and `lake` commands available on PATH. From this folder run:

```sh
python3 prepare.py /absolute/path/to/new-theta-build
cd /absolute/path/to/new-theta-build
lake update
lake exe cache get
lake build PEqualNP.Outside.L_meta_1549 PEqualNP.Outside.L_meta_615
lake env lean ThetaDecision.lean
```

The preparation script requires an empty directory (or one previously prepared by the script), checks every downloaded source hash, writes a minimal Lake project, and copies only this original proof into it. Mathlib and its dependencies are large; the prepared folder is external build material, not part of the returned workbench. The script itself does not install or alter global tools.

Both printed axiom lists must contain exactly `propext`, `Classical.choice`, and `Quot.sound`; the command must exit zero. No `sorryAx`, custom axiom, `native_decide` axiom, or unproved circuit hypothesis is admitted. The benign unnecessary-`simpa` warning has no logical significance.

## Check performed here

The two external proof modules and all project definitions were rebuilt. The exact returned proof file then compiled successfully from its absolute path in that project. Its SHA-256 and successful log are in `../../records/theta/formal_result.json` and `../../records/theta/formal_compile_final.log`. This is a kernel-checked formal certificate, not an independent mathematical reproof. `../../records/theta/FORMAL_SEMANTICS.md` gives the literal-definition comparison and dependency scope.
