# Learning Bosonic Phase Memory

A memory can return every photon number correctly and still lose the quantum state. Start with [a qubit that passes every number test](anchor.md#a-qubit-that-passes-every-number-test). Then ask how much a better encoding can save, first in one oscillator and then in a fixed block with independent noise.

The educational anchor is **Mark M. Wilde, [_Quantum Information Theory_](https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438), second edition, Cambridge University Press (2017)**. The [source bridge](anchor.md) selects the relevant sections, explains the notation and connects §9.5, _Fidelity of a Quantum Channel_, to the proofs. The same book provides the background for [Bosonic Phase-Noise Capacity](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity), where the question is how many qubits per use can be sent reliably over long blocks.

## Reading routes

| Question | Example or explanation | Authoritative account |
|---|---|---|
| How do we test a memory with an entangled input? | [The reference test](anchor.md#what-the-fidelity-test-measures) | [Model and error measures](../science/01-model-and-question.md) |
| Why does one angular cell determine the optimum for symmetric unimodal noise? | [The fidelity budget](anchor.md#one-oscillator-and-a-density) | [Universal bound](../science/02-exact-benchmark.md) and [matching decoder](../science/03-constructive-achievability.md) |
| How do photon resources and loss affect a real code? | [What the photons cost](anchor.md#what-the-photons-cost) | [Finite resources](../science/04-finite-resources.md) and [noise laws](../science/05-noise-laws-and-architecture.md) |
| What if the phase distribution has no density? | [A half-turn probe](anchor.md#a-probe-that-distinguishes-a-half-turn) | [Singular phases and the cutoff law](../science/07-singular-phases.md) |
| How does a decoder handle either of two dephasings if neither is announced? | [Eight levels per oscillator](anchor.md#eight-levels-per-oscillator) | [Two-use theorem and proof](../science/08-two-oscillators.md) |
| When does a record of the failed locations change the storage law? | [A missing location report](anchor.md#a-missing-location-report) | [Fixed-block regimes](../science/09-fixed-blocks.md) and [joint recovery](../science/10-common-recovery.md) |
| How does fixed-error storage compare with quantum capacity? | [A dimension and a rate](anchor.md#a-dimension-and-a-rate) | [Operational comparison](../science/08-two-oscillators.md#one-use-two-uses-and-capacity) and [prior work](../science/06-prior-work.md) |

## Thirty milestones

The [milestone map](milestones.md) gives each question an understanding target, dependencies, a conceptual connection and source pointers. Its two phases follow the structure of the science.

- **Background and preliminaries, [M01–M12](milestones.md#m01).** Number states, relative phase, quantum channels, recovery, reference tests and resource constraints together define the two memory tasks.
- **Narrative and innovation, [M13–M30](milestones.md#m13).** The argument goes from a code’s response to the exact one-mode optimum, the photon cost and the limits of the physical interpretation. [M28–M30](milestones.md#m28) connect singular phases, the joint decoder, imperfect records and the comparison with long-block coding.

[Science map](../science/README.md) · [Bibliography](../references/references.bib) · [Verification guide](../verification/README.md) · [Repository overview](../README.md) · [LLM reading guide](../llms.txt)

## What if the Cantor digits are biased?

Draw three generations of the Cantor tree with unequal branch weights. Cylinders of equal length carry different masses. Compare the number needed to retain most of the probability with the total number present.

[Follow the argument](../science/biased-cantor.md) · [Check the example](../verification/check_biased_cantor.py)
