# Single-Letter Bounds for Finite-State Channels Without Feedback

**Eitan Spivak and Haim H. Permuter**  
Ben-Gurion University of the Negev  
Preliminary version · 29 December 2026 · Work in progress

[Project page](https://eitanspi.github.io/finite-state-channels-without-feedback/) · [Read the paper](Single-Letter-Bounds-for-Finite-State-Channels-Without-Feedback.pdf) · [Download LaTeX, code, and certificates](https://github.com/eitanspi/finite-state-channels-without-feedback/archive/refs/heads/main.zip)

## Abstract

We give two one-transition characterizations of the capacity of indecomposable finite-state channels without feedback. One optimizes over autonomous input sources. The other minimizes a maximum over stationary transition laws. A periodic simulator proves tightness of the converse by sampling a physical state once per block. The optimizations allow arbitrarily large finite memories.

We obtain certified intervals for the binary Ising and fair trapdoor channels. For trapdoor, a test on nine future outputs strictly improves the ordinary window bound at fixed order. We also obtain exact no-feedback capacities for the no-consecutive-ones Z-channel up to erasure probability 1/2 and for a fair-selector noisy POST family. A finite-window test proves a strict feedback gain for the constrained Z-channel above 1/2 and below 1.

## Reproduction

Extract the source archive and run pdflatex on main.tex twice. The archive includes the ancillary files for the numerical bounds and exact-arithmetic checks for noisy POST in anc/.

## Related preprint

[Exact Capacity of the Low-Noise Ising Channel Without Feedback](https://eitanspi.github.io/finite-state-channels-without-feedback/ising-exact/) — Eitan Spivak and Haim H. Permuter, 31 December 2026.

## Citation

Eitan Spivak and Haim H. Permuter. “Single-Letter Bounds for Finite-State Channels Without Feedback.” Preprint, December 2026.
