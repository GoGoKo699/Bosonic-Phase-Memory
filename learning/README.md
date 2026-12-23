# Learning Bosonic Phase Memory

One oscillator has infinitely many energy levels. The question here is how well those levels can preserve an arbitrary quantum register through an unknown phase rotation. Understanding the answer requires connecting three ideas: the coherence that a phase shift changes, the information that recovery can extract without measuring the register, and a bound that applies to every possible encoding.

## One anchor and a project-defined map

The single educational anchor is **Steven M. Girvin, [Introduction to Quantum Error Correction and Fault Tolerance](https://arxiv.org/html/2111.08894v4)**, *SciPost Physics Lecture Notes* 70 (2023), DOI [10.21468/SciPostPhysLectNotes.70](https://doi.org/10.21468/SciPostPhysLectNotes.70). The reading route uses arXiv version 4, dated 6 January 2023.

For singular noise, start with the [half-turn example](girvin-bridge.md#a-probe-that-distinguishes-a-half-turn), then read [the separation theorem](../science/07-singular-phases.md) with M29 and M30.

The [Girvin-to-project bridge](girvin-bridge.md) identifies the useful sections on quantum operations, recovery, oscillator states, photon loss, and bosonic error correction. It translates their notation and explains the additional ingredients supplied by this project. The primary research papers in the [bibliography](../references/README.md) support attribution and specialist proofs; Girvin remains the educational anchor.

The [milestone map](milestones.md) contains exactly **30 understanding targets**. Its allocation follows the scientific story:

| Phase | Milestones | What the phase connects |
|---|---|---|
| Background and preliminaries | M01–M12 | Number states, phase coherence, channels, recovery, reference-assisted errors, and resources become one precise memory problem. |
| Narrative and innovation | M13–M30 | The fidelity-response bound and modular-phase code give the exact optimum, the sharp mean-energy law, and architectural consequences. |

Each phase moves from individual objects and mechanisms to a synthesis. Each milestone states its central question, understanding target, dependencies, conceptual connection, and source pointers. The map is shared scientific material; its targets do not depend on a reader's prior knowledge.

## Reading routes

| Starting point | Route |
|---|---|
| Build the physical picture | Read the [bridge](girvin-bridge.md), then follow [M01–M12](milestones.md#m01) alongside the [model](../science/01-model-and-question.md). |
| Understand why the bound is universal | Follow [M13 onward](milestones.md#m13) with the [exact benchmark](../science/02-exact-benchmark.md) and [matching construction](../science/03-constructive-achievability.md). |
| Connect the ideal limit to resources | Follow [M22–M26](milestones.md#m22) and the [mean-energy theorem](../science/04-finite-resources.md#sharp-mean-energy-law). Compare the mean budget used for phase memory with the hard cutoff used in the loss bound. |
| Interpret the architectural consequences | Read [noise laws and architecture](../science/05-noise-laws-and-architecture.md), then the [prior-work comparison](../science/06-prior-work.md) and the map's final synthesis. |
| Check the numerical examples | Use the [verification guide](../verification/README.md); the general claims remain grounded in their written proofs. |

The route connects the exact phase-alias floor to the photon cost of approaching it. The mean-energy theorem applies to one phase-only interval at fixed register dimension and noise law with nonzero slope at the phase-cell boundary. The loss chapter gives guarantees for explicit finite codes under the additional noise mechanism.

[Scientific account](../science/README.md) · [Repository overview](../README.md) · [LLM reading guide](../llms.txt)
