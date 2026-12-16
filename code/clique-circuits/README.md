# Finite calculations for clique circuits

These programs accompany Chapters VIII and IX of *Clique circuit lower bounds separate VFPT from VW[1] over every field*. They reproduce the finite computations in those chapters. The asymptotic arguments and the proof of the clique lower bound are in the book.

## Running the calculations

Use Python 3.10 or later with assertions enabled. All three programs use only the standard library and construct their inputs from the definitions.

```sh
python -I -B compound.py
python -I -B digits.py
python -I -B verify.py
```

Compare the output of each command with the text file of the same name. The order of equally frequent entries in a counter is immaterial.

| Program | Section | Calculation |
| --- | --- | --- |
| [compound.py](compound.py) | VIII.9 | Enumerate the binary coefficient vectors for orders 1 through 6. Each tuple gives the total cost, the two ranks and a minimizing vector. The direct minor tests cover 16 and 1,296 choices. The two exterior multiplication ranks are 8 and 66. |
| [digits.py](digits.py) | VIII.10–13 | Compute the digit determinants in characteristic two, the character pieces, the two-point reconstruction certificates and the local Smith data. The opening lines specify the bit order. |
| [verify.py](verify.py) | IX.3, IX.7–8 | Compute two coprime minors of the six-site Jacobian, check the signed matching identity at all 4,096 coordinates and evaluate the binary four-cycle minor and invariants over the integers. |

[SHA-256 digests](MANIFEST.sha256) identify the files. From this directory, the command `sha256sum -c MANIFEST.sha256` checks the downloaded bytes.

## Authorship and terms

The underlying arguments are by GPT-6 Astra (ChatGPT Pro) and GPT-6.3 Astra (Codex, max and ultra), OpenAI. The programs are AI-generated. No human has checked the proofs. The book gives the mathematical sources and conventions for each calculation.

To the extent we hold rights in these files, we dedicate them to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
