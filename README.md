# Bosonic Phase Memory

**How accurately can one oscillator preserve an arbitrary quantum register through an unobserved phase-noise interval, even with the best possible encoding and recovery?**

For a logical register of dimension $`d`$ and a phase density $`p`$ that is symmetric about zero and nonincreasing on $`[0,\pi]`$, the exact answer is the probability in one angular cell of width $`2\pi/d`$. A known symmetry center can first be rotated to zero:

```math
\begin{aligned}
w_d(p)&=\int_{-\pi/d}^{\pi/d}p(\theta)\,d\theta,\\
\sup_{\mathcal E,\mathcal R}F_e(\mathcal R\mathcal D_p\mathcal E)
&=w_d(p),\\
\inf_{\mathcal E,\mathcal R}\frac12
\lVert \mathcal R\mathcal D_p\mathcal E-\mathrm{id}_d\rVert_\diamond
&=1-w_d(p).
\end{aligned}
```

The optimization allows arbitrary deterministic encoders and recoveries, with no photon-number limit. The oscillator is the only quantum memory through the interval; no external record reveals the realized phase, and no correction occurs during the interval. Retained classical encoding records do not improve the optimum.

The converse applies to every allowed code. A finite-support number-phase construction approaches it, with its full logical channel converging to an explicit mixture of logical phase errors. If the density is continuous and strictly decreasing on $`(0,\pi)`$ and $`d\gt 1`$, the limiting optimum is not attained by a normal code. The project establishes the universal optimum for this memory task and uses an established number-phase construction to approach it. [Prior work](science/06-prior-work.md)

For fixed $`d\ge2`$ and a fixed continuously differentiable, symmetric unimodal density with $`p'(\pi/d)\lt0`$, the best fidelity deficit below $`w_d(p)`$ and the best excess half-diamond error above $`1-w_d(p)`$ both scale as $`\Theta(E^{-2})`$. The photon budget $`E`$ caps the encoded mean for every logical input, averaging over the retained classical record. The converse covers arbitrary deterministic codes, including those with arbitrarily high photon-number tails. The cyclically twirled sine code achieves the same order. [Sharp mean-energy law](science/04-finite-resources.md#sharp-mean-energy-law)

## How many oscillator levels suffice for a multimodal density?

When several phase peaks compete, there may be no preferred central interval to decode. A finite optimization still gives a certified approximation to the unrestricted entanglement fidelity. For a fixed register and a smooth density, the worst remaining gain from all higher levels is at most a constant divided by the square of the cutoff size.

[Cutoff theorem and proof](science/extension.md) · [Window and compression checks](verification/check_extension.py)

## What changes with two or three oscillators?

Each oscillator has $`N`$ levels. Independently, a fair coin leaves it alone or completely dephases its number basis. Nobody sees the coins. At entanglement fidelity $`3/4`$, one oscillator can hold a qubit for $`N\ge2`$. With two oscillators, the largest joint logical dimension satisfies

```math
d_N=\sqrt{2N}+O(1).
```

The [two-oscillator proof](science/08-two-oscillators.md) gives a balanced encoding and one recovery that works without knowing which oscillator dephased. It also bounds every deterministic joint code. For eight levels per oscillator, the four-label example reaches $`0.7508543591`$.

**Three oscillators store a register of dimension proportional to $`N`$.** The [explicit cyclic code](science/09-fixed-blocks.md#an-explicit-three-oscillator-code) uses multiples of three as Fourier labels. With 24 levels per oscillator, it stores three logical qubits at fidelity $`407/512`$. For every $`N\ge3`$ the optimum at target $`3/4`$ lies between $`\lfloor N/3\rfloor`$ and $`(N+1)/(2-3/N+1/N^2)`$.

Why do two oscillators behave differently? The target $`3/4`$ is exactly the probability of at most one failure in two uses. In three uses it falls between the probabilities of at most one and at most two failures. At an exact threshold, even the reliability of a record of the failed locations changes how much can be stored.

For fixed $`m`$ oscillators let $`B_r`$ be the probability of at most $`r`$ failures. If the decoder receives a classical or quantum record prepared solely from the failed subset, let $`e_r`$ be the best guessing error from that record alone among the equally likely size-$`r`$ subsets. At $`1\le r\lt m`$, the [optimal dimension](science/09-fixed-blocks.md) obeys

```math
d_*(B_r)=\Theta_m\!\left(\frac{N^{m-r}}{\sqrt{1+Ne_r}}\right).
```

Without a record this costs half a power of $`N`$ compared with any fixed target strictly between $`B_{r-1}`$ and $`B_r`$. A binary syndrome code attains the scaling. The [converse](science/10-common-recovery.md) covers joint processing of the record and the oscillators.

The sister project [Bosonic Phase-Noise Capacity](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity) evaluates the same channel over many independent uses. Its exact cyclic capacity formula lets us compare the total information stored in two uses at fixed fidelity with the rate per use at vanishing error.

## What if the phase has no density?

Suppose the angle comes from infinitely many random ternary digits, each either 0 or 2. Every individual phase has probability zero, yet the possible angles occupy zero total length. With enough levels, **one oscillator can preserve any fixed register arbitrarily well** under this noise.

More generally, let $`s`$ be the probability carried by the singular part of the law, and $`f`$ the normalized remaining density. The optimal entanglement fidelity is

```math
F_d(\mu)=s+(1-s)F_d(f).
```

The receiver gets no indication of which component occurred. Irregularly spaced copies of a reversible code let it identify and correct the singular component while keeping the original recovery for the density. With a hard cutoff of $`N`$ levels and an Ahlfors regular phase law of dimension $`\alpha`$, the largest register dimension at fixed error scales as $`\Theta(N^{1-\alpha})`$. [Theorem and proof](science/07-singular-phases.md)

## Main results

| Result | Meaning | Authoritative account |
|---|---|---|
| Exact fidelity and diamond benchmark | More oscillator energy cannot eliminate the phase-alias error at fixed register dimension and noise law. | [Theorem and converse](science/02-exact-benchmark.md) |
| Explicit finite-support decoder | Quotient-and-remainder decoding extracts modular phase without measuring the logical state. | [Achievability](science/03-constructive-achievability.md) |
| Sharp mean-energy law | The phase-cell boundary forces an inverse-square gap to the unlimited-energy benchmark, and the finite sine code matches the order. | [Mean-energy theorem and example](science/04-finite-resources.md#sharp-mean-energy-law) |
| Controlled photon-loss penalty | A cutoff-dependent exact loss-distance bound and a sharper bound for the explicit codes give finite-resource guarantees under joint noise. | [Loss robustness](science/04-finite-resources.md) |
| Exact dependence on the phase law | Equal adjacent-level Ramsey coherence need not imply equal optimal logical error, and the ordering can depend on register size. | [Noise laws and architecture](science/05-noise-laws-and-architecture.md) |

## Read the science

Start with the [memory task, model, and error measures](science/01-model-and-question.md). The [science map](science/README.md) connects the proofs, constructions, resource estimates, and physical interpretation.

The central proof has two parts. Uniform phase averaging completely dephases the oscillator's nondegenerate number basis and is entanglement breaking. This places an integral budget on every code's fidelity response. A concentration bound then selects the central phase cell. The matching code resolves phase modulo that cell, and its unresolved aliases give the exact limiting error. At finite mean energy, the response cannot switch abruptly at either end of the cell. Integrating the resulting transition against the slope of the density gives the universal energy penalty.

| Reader question | Route |
|---|---|
| What exactly is optimized, and which side information is excluded? | [Model and question](science/01-model-and-question.md) |
| Why can no other encoder do better? | [Universal converse](science/02-exact-benchmark.md) |
| What is the actual encoder, measurement, and recovery? | [Constructive achievability](science/03-constructive-achievability.md) |
| How close can a mean-energy budget bring us to the phase-alias floor? | [Sharp mean-energy law](science/04-finite-resources.md#sharp-mean-energy-law) |
| What changes when photons can also be lost? | [Finite-resource bounds](science/04-finite-resources.md) |
| Which errors can be corrected on sets of zero angular length? | [Singular phases and the cutoff law](science/07-singular-phases.md) |
| What does this imply for register size and storage time? | [Noise laws and architecture](science/05-noise-laws-and-architecture.md) |
| Which ingredients are established, and which comparison is new? | [Prior work](science/06-prior-work.md) and [bibliography](references/references.bib) |
| Which calculations can be reproduced? | [Verification](verification/README.md) |

## Learn the project

The educational anchor is Mark M. Wilde, [*Quantum Information Theory*, second edition (2017)](https://doi.org/10.1017/9781316809976). The [source bridge](learning/anchor.md) connects channel dilations, fidelity and quantum coding to the oscillator models.

The [30-milestone map](learning/milestones.md) has two connected phases. The **12 background milestones** build the physical and operational model. The **18 narrative milestones** develop the converse, matching construction, resource bounds, and the transition from one oscillator to a fixed block with imperfect records. The targets belong to the project and apply to any reader.

Start at the [learning entrypoint](learning/README.md) for the guided route, or use the [scientific reading guide for LLMs](llms.txt) to locate authoritative statements and preserve the distinctions between the exact optimum, finite constructions, and physical implementation.

## A measurable coherence does not determine the whole memory

![Optimal phase-memory error for wrapped Gaussian and wrapped Cauchy laws at equal adjacent-level Ramsey coherence.](figures/equal_ramsey_error.svg)

These two phase laws have the same adjacent-level Ramsey coherence, $`\widehat p(1)=e^{-0.01}`$, but their exact optimal register errors differ and their ordering reverses as the logical dimension grows. The [noise-law analysis](science/05-noise-laws-and-architecture.md) gives the formulas and qualifications; the [CSV](figures/equal_ramsey_error.csv) contains the plotted values.

## Reproduce the finite calculations

From the repository root, with Python 3.10 or later:

```sh
python3 verification/check_finite_resources.py
python3 verification/check_singular_phases.py
```

These two programs use the standard library. With NumPy, run `python3 verification/check_fixed_blocks.py` for [three-use codes and classical and quantum flags](verification/README.md#fixed-blocks-and-records). The [two-oscillator checks](verification/README.md#two-independent-oscillators) also use NumPy. The [verification guide](verification/README.md) explains the independent formulas compared, records the expected output, and gives the plotting command and pinned dependency. Finite numerical checks complement the written proofs.

## Scope

The central-cell theorem concerns one oscillator, one unobserved random phase interval, a known symmetric unimodal density, and preservation of the entire logical register, including entanglement with an inaccessible reference. The mean-energy law gives the order of approach at fixed dimension and fixed density with nonzero boundary slope. The joint loss bounds apply to the specified finite codes and to the stated hard-cutoff and phase-only comparisons.

Two modes under the same collective phase have degenerate fixed-total-number subspaces and can evade the single-mode bound. External phase information and continuous correction change the problem. The separation theorem leaves the optimum for an arbitrary multimodal density open. The [model](science/01-model-and-question.md) and [physical interpretation](science/05-noise-laws-and-architecture.md) explain these boundaries.

## What if the Cantor digits are biased?

For biased independent ternary digits, the one-use oscillator register has a Gaussian second-order cutoff law in log energy with an explicit error-dependent quantile.

[Derivation](science/biased-cantor.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_biased_cantor.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
