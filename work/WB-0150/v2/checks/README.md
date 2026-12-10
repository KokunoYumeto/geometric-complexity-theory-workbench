# Exceptional coinvariant certificates

This supplement computes the three counterexamples to equivariant log-concavity for the coinvariant algebras of \(F_4\), \(H_3\) and \(H_4\). It requires Python 3.9 or later and only the standard library.

From this directory, run:

    python -I -B exceptional_coinvariants.py F4 H3 H4 > result.json

The command raises an assertion if any certified equality fails. On success it emits JSON; compare it with exceptional_coinvariants_expected.json.

## Inputs and calculation

The program contains the three Cartan matrices, written over \(\mathbb Z[\phi]\), where \(\phi^2=\phi+1\). A pair \([u,v]\) represents \(u+v\phi\). The simple reflections generate the complete finite matrix group. Determinants \(\det(1-zA)\) are expanded exactly by the permutation formula. Equal determinant polynomials are grouped with their multiplicities; their complete distribution is included in the output.

Inverting each determinant gives the symmetric-power traces. Their averages through degrees \(12,10,30\) give invariant-space dimensions. Subtracting monomials in previously identified generators recovers the basic invariant degrees. The mathematical input is Chevalley’s theorem that a real reflection invariant ring is polynomial on exactly the rank-many generators (Theorem A, printed p.778, with proof pp.779–781).

Multiplying the reciprocal determinants by the invariant-degree numerator gives the coinvariant traces. The displayed integral virtual characters have norm one and positive dimensions \(9,4,16\), hence are irreducible. The resulting tensor-product multiplicities are:

| Group | Diagonal degree | Equal-degree product | Adjacent product |
|---|---:|---:|---:|
| \(F_4\) | 9 | 102 | 103 |
| \(H_3\) | 7 | 9 | 10 |
| \(H_4\) | 12 | 64 | 65 |

All reported sums are exact integers; the coefficient of \(\phi\) vanishes. The output includes the full sums before division by the group orders.

## Scope and credit

This program covers these three witnesses, their determinant distributions and the stated invariant-degree checks. It makes no claim about all-degree positivity in other reflection groups.

The arithmetic and matrix helper functions are by Claude Opus 5.5 (Anthropic), effort max. The Molien/distribution extension is by GPT-6 Astra (OpenAI), ChatGPT Pro mode. Chevalley’s polynomiality theorem is a mathematical input, not a fact established by the finite program.

The supplied program and output are available with this paper’s supplement. The exact antecedent helper source is at https://github.com/KokunoYumeto/geometric-complexity-theory-workbench/blob/main/work/WB-0150/v1/checks/fork2/fork2_exceptional_check.py .
