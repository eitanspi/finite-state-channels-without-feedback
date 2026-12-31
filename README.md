# Single-Letter Bounds for Finite-State Channels Without Feedback

**Eitan Spivak and Haim H. Permuter** · Ben-Gurion University of the Negev  
Preliminary version · 29 December 2026 · Work in progress

[Read the paper](https://eitanspi.github.io/finite-state-channels-without-feedback/paper.pdf) · [Project page](https://eitanspi.github.io/finite-state-channels-without-feedback/) · [DOI 10.5281/zenodo.25757426](https://doi.org/10.5281/zenodo.25757426) · [Code and certificates](anc/)

## Exact capacity at low noise

**[Exact Capacity of the Low-Noise Ising Channel Without Feedback](https://eitanspi.github.io/finite-state-channels-without-feedback/ising-exact/)**  
Eitan Spivak and Haim H. Permuter · 31 December 2026

For the binary Ising channel, the output copies the previous input with probability *p* and the current input otherwise. For **0 ≤ p ≤ 0.147**, the no-feedback capacity equals the base-two logarithm of the spectral radius of a scalar transfer operator.

[Read the low-noise paper](https://eitanspi.github.io/finite-state-channels-without-feedback/ising-exact/paper.pdf) · [DOI 10.5281/zenodo.25823675](https://doi.org/10.5281/zenodo.25823675) · [LaTeX source](docs/ising-exact/main.tex)

## Capacity bounds and exact examples

| Channel | No-feedback result in the bounds paper |
| --- | --- |
| Binary Ising, *p* = 1/2 | 0.54441 ≤ C ≤ 0.54450 bits per use |
| Fair trapdoor | 0.57495366 ≤ C ≤ 0.57496354 bits per use |
| Z-channel with no consecutive ones | Exact capacity up to erasure probability 1/2, with a strict feedback gain above 1/2 and below 1 |
| Fair-selector noisy POST | A two-state autonomous source achieves capacity |

## Abstract

We give two one-transition characterizations of the capacity of indecomposable finite-state channels without feedback. One optimizes over autonomous input sources. The other minimizes a maximum over stationary transition laws. A periodic simulator proves tightness of the converse by sampling a physical state once per block. The optimizations allow arbitrarily large finite memories.

We obtain certified intervals for the binary Ising and fair trapdoor channels. For trapdoor, a test on nine future outputs strictly improves the ordinary window bound at fixed order. We also obtain exact no-feedback capacities for the no-consecutive-ones Z-channel up to erasure probability 1/2 and for a fair-selector noisy POST family. A finite-window test proves a strict feedback gain for the constrained Z-channel above 1/2 and below 1.

## Reproduction

[Download the repository](https://github.com/eitanspi/finite-state-channels-without-feedback/archive/refs/heads/main.zip) and run `pdflatex main.tex` twice from the extracted folder. The [reproduction notes](anc/README.txt) accompany the numerical certificates and exact-arithmetic checks.

## Citation

Use the DOI matching the result you cite. [BibTeX for both papers](papers.bib) is available alongside the source.
