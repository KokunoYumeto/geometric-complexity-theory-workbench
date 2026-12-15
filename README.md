# Geometric complexity theory

Mulmuley and Sohoni's programme separates the permanent from the determinant, algebraic counterparts of NP and P,
through the representation theory of orbit closures. This workbench holds our work on that programme: its hypotheses,
obstructions, plethysm and Kronecker coefficients, and border rank.

**Every result here was produced by AI (GPT-6 Astra in ChatGPT Pro mode, and Claude; each record names the model, its effort and the date), and has been checked only by AI unless a record names a human who checked it.**

## Work here

| Number | Work | State |
|---|---|---|
| [WB-0002](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0002.md) | [The hypotheses of Mulmuley's flip for permanent and determinant, after Kumar and Bürgisser–Ikenmeyer–Panova](work/WB-0002/v0.1/NOTE.md) | research note with proofs, 22 November 2026; paper in preparation |
| [WB-0015](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0015.md) | [Mulmuley's polynomial positivity and saturation bounds fail for cubic plethysm via Kempf–Ness theory and Luna's slice theorem](https://hexagonmath.org/2611.01046) | deposited, version 3 | [`work/WB-0015/v3`](work/WB-0015/v3/README.md) |
| [WB-0127](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0127.md) | [Wedge powers detect invariants nonzero on odd-degree power sums](https://hexagonmath.org/2612.00268) | deposited, version 2 | [`work/WB-0127/v2`](work/WB-0127/v2/README.md) |
| [WB-0150](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0150.md) | [Gui's equivariant log-concavity holds in a growing range for coinvariant algebras](https://hexagonmath.org/2612.00476) | deposited, version 2 | [`work/WB-0150/v3`](work/WB-0150/v3/README.md) |
| [WB-0113](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0113.md) | [Multiplicity gaps and degree bounds in Mulmuley and Sohoni's permanent-determinant program](https://hexagonmath.org/2612.00479) | deposited, version 1 | [`work/WB-0113/v1`](work/WB-0113/v1/README.md) |
| [WB-0173](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0173.md) | [Border rank at least fifty-two for the 4×4 determinant and permanent coefficient tensors via Hauenstein–Oeding–Ottaviani–Sommese flattenings](https://hexagonmath.org/2612.00984) | deposited, version 1 | [`work/WB-0173/v1`](work/WB-0173/v1/README.md) |
| [WB-0177](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0177.md) | [Edge functions of four-cycle-free theta graphs have circuit size \|E\|+τ−1 with negations, and exact sizes for cycles with pendant leaves](https://hexagonmath.org/2612.00990) | deposited, version 1 | [`work/WB-0177/v1`](work/WB-0177/v1/README.md) |
| [WB-0183](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0183.md) | [Known explicit points of the asymptotic spectrum give only tree metrics on wires, and the rank metric that decides Anthropic's contracting hypothesis is CAT(0) but not Euclidean](https://hexagonmath.org/2612.01168) | deposited, version 1 | [`work/WB-0183/v1`](work/WB-0183/v1/README.md) |
| [WB-0213](https://github.com/KokunoYumeto/mathematics-workbenches/blob/main/works/WB-0213.md) | [Two-hub circuit bounds with a mean-width charge have optimal bridge width $\Theta(B^{3/2}/(\log B)^{1/4})$](https://hexagonmath.org/2612.01884) | deposited, version 2 | [`work/WB-0213/v1`](work/WB-0213/v1/README.md) |

The note shows that RH, the first hypothesis of GCT VI's theorem on explicit obstructions, is false for every
m > n ≥ 2; that PH1 on the determinant's side is false as stated; and that OH contradicts PH1's counting clauses for
m ≥ (n+1)^25. It credits what is Kumar's and what is Bürgisser, Ikenmeyer and Panova's. The literature search isn't
finished, and no priority is claimed.

## How this repository works

Each work has a permanent number and a permanent page in the [index of the workbenches](https://github.com/KokunoYumeto/mathematics-workbenches). Cite that page: it
follows the work if it moves. A deposited version's folder is never edited, and its `MANIFEST.sha256` identifies its
files independently of commits. `python -I -B tools/check_workbench.py` checks the repository.

## Rights

A workbench holds our own work. Other people's papers, texts and data are cited and linked, and never copied. Where we hold rights in what is here, they are dedicated to the public domain under CC0 1.0 (`LICENSE`).
