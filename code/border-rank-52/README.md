# Exact certificates for the four-factor coefficient-tensor bounds

The standalone verifier proves the finite matrix statements used for the bounds
\(52\) in characteristics \(0,2,3\) and \(44\) in every characteristic. All mathematical
input consists of the literal projection matrices and the tensor definition in
the source files. No matrix downloads, original-draft paths, historical results,
or generated input data are needed.

## Replay

From this directory, with Python 3.12 and a g++/Clang-compatible C++17 compiler available:

```sh
python -m pip install -r requirements.txt
python replay.py --jobs 2
```

The driver compiles the C++ sources into a temporary directory, runs every retained
certificate, and writes JSON certificates and execution receipts to `results/`.
Use `--results /absolute/path/to/new_results` to preserve the included run, or
`--jobs 1` for sequential execution. Assertions are essential: do not use Python's
`-O` or compile with `-DNDEBUG`. The audited modular source rejects `-DNDEBUG` at
compilation.

The completed run supplied here used Python 3.12.16, NumPy 2.3.5,
python-flint 0.9.0, and g++ 14.2.0. It completed all checks successfully on
9 December 2026. Individual timings and exact commands are recorded in
`results/replay_manifest.json` and the individual `*_execution.json` files.
On the audit machine the substantive calculations took tens of seconds each;
parallel execution changes timings. Approximately a gigabyte of available memory
is a comfortable allowance for two simultaneous packed matrix calculations.

## Results and what they establish

| Calculation | Exact finite-field rank or uniform lower bound | Pure-tensor cost | Tensor border-rank bound |
|---|---:|---:|---:|
| Binary matrix, both signs | \(22666\) | \(441\) | \(52\) |
| Determinant matrix over \(\mathbb F_3\) | \(22560\) | \(441\) | \(52\) |
| Permanent matrix over \(\mathbb F_3\) | \(22666\) | \(441\) | \(52\) |
| Integral determinant blocks, every characteristic | at least \(17348\) | \(400\) | \(44\) |
| Integral permanent blocks, every characteristic | at least \(17352\) | \(400\) | \(44\) |

An exact binary rank provides a nonzero integer minor modulo two and therefore a
nonzero minor in characteristic zero. It does **not** by itself prove the same
rank in every odd characteristic. The integral block certificate supplies that
separate conclusion at the weaker bound. The numbers \(17348\) and \(17352\) are
uniform rank lower bounds, not asserted exact ranks in each field.

### Files used by the standalone replay

- `modular_certificate.cpp` computes the three headline modular ranks. It verifies
  equality of two coefficient constructions over the integers before reduction,
  checks symmetry in the last two indices, tests every scalar case of its
  ternary bitplane addition rule, and exports original row indices and pivot
  columns. It also executes pure-tensor and zero-matrix controls over
  \(\mathbb F_3\).
- `double_koszul_binary_independent.cpp` is a new independent binary implementation.
  It constructs columns, orders exterior subsets lexicographically, processes
  rows in reverse order, and uses the highest pivot. This differs from the
  numerical-mask subset order and lowest-pivot algorithm in the other verifier.
  It independently obtains rank \(22666\) and records its full pivot certificate.
  Its pure tensor has rank \(441\) and its zero tensor has rank \(0\).
- `integral_certificate.py` reconstructs each of the thirty graded blocks. It
  directly verifies the signed transpose relation in every complementary pair.
  Its integral unit pivots are valid in every characteristic; its selected
  residual minors are evaluated as exact integer determinants. It records their
  gcd, the residual ranks at every prime divisor of that gcd, and the resulting
  uniform rank lower bound. It also compares its binary residual ranks with
  FLINT, tests small matrices with genuine rank drops at \(3\) and \(5\), and checks
  the explicit bounds preventing signed-64-bit overflow.
- `small_exact_controls.py` independently checks the projection coefficient
  counts, all ternary scalar additions, the two eight-dimensional format ceilings,
  the printed small binary minors, and propagation arithmetic. The propagation
  recurrence is an arithmetic check using stated seeds; it does not prove a seed
  theorem. The direct consequences of the fourth-order seed are checked
  separately. Extra nine-dimensional ceiling checks are retained as audit
  controls and are not needed for the headline bounds.
- `replay.py` is the portable entry point. Its manifest records the SHA-256 of
  every source it executes, the literal commands, exit codes, stdout, stderr,
  timestamps, and hashes of the resulting JSON files.

The JSON integral certificates contain the fifteen representative degrees, block
shapes, unit-pivot counts, residual shapes, all selected row and column lists,
exact determinants as decimal strings, gcds, exceptional-prime ranks, and integer
growth data. The residual matrices are reconstructed deterministically from the
literal tensor and the unit-elimination algorithm; no saved residual matrix is
trusted as input.

### Why the integral certificate covers all characteristics

An integral pivot \(\pm1\) splits off one rank over every field. If the remaining
matrix has binary rank \(r\) and selected \(r\times r\) integer minors with gcd \(g\),
then at every prime not dividing \(g\) at least one of those minors stays nonzero.
Only the prime divisors of \(g\) require separate rank calculations. Thus, with
\(u\) unit pivots, a valid block lower bound is

\[
u=u+\min\bigl(\{r\}\cup\{\operatorname{rank}_{\mathbb F_\ell}R:\ell\mid g\}\bigr).
\]

Complementary blocks have equal rank, so twice the sum of the fifteen values
\(\nu\) gives the displayed uniform bound. An empty residual contributes zero. The JSON uses `minor_gcd: 0` as an
internal sentinel when no residual matrix remains; the paper normalizes this to
\(g=1\) using the empty-minor convention. Both mean that no exceptional prime test
is required.
No floating-point calculation enters any rank certificate in this kit.

## Provenance and audit-only material

The modular and integral verifiers are substantively audited adaptations of the
supplied AI-produced programs. Their source headers identify the original
SHA-256 values. The adaptations add independent coefficient construction,
controls, exact complementary-block comparisons, structured minor certificates,
arithmetic safeguards, and portable output. The independent binary verifier and
the small exact controls were written afresh for this audit. The mathematical
method is the standard multiple-Koszul construction; the article supplies the
attribution and explains the explicit projections and resulting new bounds.

The `main52_input_*_receipt.json` and `main44_input_*_receipt.json` files record the
initial fresh executions of the original supplied programs. They are audit
history, not dependencies of the standalone replay. The first independent-run
receipts outside `results/` likewise document the separate initial control.

`audit_original_dependencies.py` concerns the much longer input draft. It verifies
its original file manifest and syntax and extracts ten embedded helper programs
into a separately supplied runtime directory. It does not execute or certify the
large residual orbit/profile/flag classifications. It is not invoked by
`replay.py`. Those independent programs were cut from the focused publication;
no historical execution claim for them is adopted as a fresh result.
