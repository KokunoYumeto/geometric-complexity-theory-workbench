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

# Finite ranges (Section 6.1 and Proposition 6.2)

`SER_COMPLEXITY_I_GCT_verify_coinvariants.py` carries out the finite computations of Section 6.1 of version 2 of
hexagon:2612.00476, *Gui's equivariant log-concavity holds in a growing range for coinvariant algebras*. Its docstring uses the
paper's working title and numbering. It needs Python 3 with NumPy and SymPy. Part C also needs PyCox (M. Geck, LMS J. Comput.
Math. 15 (2012), 231-256), whose folder is given in the environment variable `SER_GCT_PYCOX`. Run

    python -I -B SER_COMPLEXITY_I_GCT_verify_coinvariants.py

This takes about four minutes without PyCox; the argument `fast` runs smaller ranges. Integers are exact: products modulo 21-bit
primes, recombined by the Chinese remainder theorem.

- Part A: symmetric groups, n <= 22. Every adjacent difference D_nu(a,b), a >= b, is nonnegative.
- Part B: W(B_n), 2 <= n <= 12, and W(D_n), 4 <= n <= 12. B_2 = I_2(4) fails in degree 4, as Gui found.
- Part C: W(E_6), W(E_7) and W(E_8), W(F_4), W(G_2), W(H_3) and W(H_4), from PyCox's character tables, and the dihedral groups.
- Part D: the formulas against characters, for S_n with n <= 10 and W(B_n) with n <= 6. The formulas are Theorem 1.1; the
  program's "Proposition 3.1", which is Proposition 2.2 of the paper; and the program's "Theorem 1.3", which is Theorem 1.2 for r = 2.
- Part E: Proposition 6.2. For 2 <= n <= 38, every label with n - nu_1 <= 20 and every a >= b >= 1 with a + b <= 20, it uses
  the exact expansion of Proposition 2.2, truncated at total degree 20.
- Part F: multiplication by Omega = sum x_i (x) x_i on R (x) R, for small n.

Outputs:

- `SER_COMPLEXITY_I_GCT_coinvariants_output.txt`: the writing run's output (1-2 December 2026, with PyCox), as recorded. It ends
  during Part F.
- `replay_20261211_without_pycox.txt`: Claude Opus 5.5 (Anthropic) at effort max ran the program again on 11 December 2026,
  without PyCox. Parts A, B, D, E and F agree line for line with the recorded output, and Part F also completes n = 5. Part C
  was skipped. The failures in types F_4, H_3 and H_4 are also certified by `exceptional_coinvariants.py` above, from the
  reflection matrices.

Claude Opus 5.5 (Anthropic) at effort max wrote the program on 1 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, audited
it for portability and exactness. A separate instance of GPT-6 Astra refereed its algorithms and output
(`../../v1/checks/papers/REFEREE_VI.md`, item R6). One comment line was changed for publication: the auditor's credit now names
ChatGPT Pro mode.

Dedicated to the public domain under CC0 1.0.
