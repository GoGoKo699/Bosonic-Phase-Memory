# From Wilde’s channel fidelity to bosonic phase memory

[Learning routes](README.md) · [Thirty milestones](milestones.md) · [Science map](../science/README.md)

Imagine storing a qubit in the lowest two energy levels of an oscillator. A random phase rotation leaves each of those levels intact. A test that simply writes and reads ordinary bits would report perfect performance. To see what the memory has lost, store half of an entangled pair and check whether the pair survives.

That test also works for two oscillators. Suppose each independently loses all coherence between its number states with probability one half. Neither failure is announced. For eight levels per oscillator, the best one-use dimension at fidelity $`3/4`$ is two. A joint code on the two oscillators reaches dimension four. The challenge is to recover the superposition whichever oscillator dephased.

## Selected source

**Mark M. Wilde, [_Quantum Information Theory_](https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438), second edition, Cambridge University Press, 2017.** [DOI](https://doi.org/10.1017/9781316809976) · [Publisher’s contents](https://assets.cambridge.org/97811071/76164/frontmatter/9781107176164_frontmatter.pdf) · [Author’s reading draft](https://www.markwilde.com/qit-notes.pdf)

Pages below indicate where the selected sections begin in the published edition. Use section numbers in the draft, which has different pagination. Start with **§9.5, Fidelity of a Quantum Channel** (p. 260) if the language of states, channels and purification is familiar. The overlap with an untouched reference is the common thread through the single-oscillator and fixed-block proofs. Chapters 13 and 24 explain why a capacity calculation has a different operational meaning.

| Sections of Wilde | What to take from them | Next step here |
|---|---|---|
| §§3.3–3.8 (pp. 60–98) | Relative phase, measurement, tensor factors, entanglement and qudits | [M01–M04](milestones.md#m01) connect number states to an entangled logical register. |
| §§4.1–4.4 (pp. 102–129) and §4.7 (p. 154) | Mixed states, partial trace, channel action and examples of noise | [M03–M06](milestones.md#m03) distinguish averaging over an unknown phase from observing it. |
| §§5.1–5.4 (pp. 165–180) | Purification, isometric extensions and measurement records | [M06](milestones.md#m06) and [M18](milestones.md#m18) explain which information recovery may extract. |
| §§9.1–9.5 (pp. 230–260) | Trace distance, fidelity, gentle measurement and channel tests | [M07](milestones.md#m07), [M13–M16](milestones.md#m13) and [M28](milestones.md#m28) use the reference test, distance bounds and finite truncation. |
| §§5.2, 9.5 and 9.6 (pp. 168, 260 and 265) | A recovery as one isometry, the Kraus trace formula and the Hilbert–Schmidt inner product | [M29](milestones.md#m29) explains the constraint on a common recovery. |
| §§11.5, 13.5, 24.1 and 24.3–24.5 (pp. 313, 393, 643 and 646–654) | Coherent information and communication at vanishing block error | [M30](milestones.md#m30) compares the memory threshold with a coding rate. |

For specialist oscillator background, Steven M. Girvin’s _Introduction to Quantum Error Correction and Fault Tolerance_ (2023), §§6.1–6.4 and 7.2, discusses number states, damping and bosonic codes. Its record is `Girvin2023` in the [bibliography](../references/references.bib). The [prior-work chapter](../science/06-prior-work.md) traces the number-phase code, sine envelope and other research ingredients. Wilde supplies the common foundation for this project and [Bosonic Phase-Noise Capacity](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity).

## What the fidelity test measures

Let $`A`$ be the register of dimension $`d`$, and $`R`$ a reference the decoder cannot touch. A purification of $`I_A/d`$ is

```math
|\Phi_d\rangle=\frac1{\sqrt d}\sum_{j=0}^{d-1}|j\rangle_R|j\rangle_A.
```

Apply the complete logical channel $`\Lambda`$ to $`A`$ and test for the original pair. Specializing Wilde §9.5 to this input gives

```math
\begin{aligned}
F_e(\Lambda)
&=\langle\Phi_d|(\mathrm{id}_R\otimes\Lambda)
(|\Phi_d\rangle\langle\Phi_d|)|\Phi_d\rangle\\
&=\frac{1}{d^2}\sum_s|\mathrm{Tr}\,K_s|^2 .
\end{aligned}
```

Here $`K_s`$ are Kraus operators of the **entire** logical channel. The second line follows because $`\langle\Phi_d|(I\otimes K_s)|\Phi_d\rangle=\mathrm{Tr}(K_s)/d`$. This convention gives a probability. It makes the score linear in a mixture of channels with fixed encoding and recovery.

The [model](../science/01-model-and-question.md#error-measures) also uses the minimum fidelity over reference-assisted inputs, $`F_{\mathrm{ref}}`$, and half the diamond distance from the identity, $`\varepsilon_\diamond`$. Testing this particular pair gives $`F_{\mathrm{ref}}\le F_e`$ and $`\varepsilon_\diamond\ge1-F_e`$. For the latter, a test for the original pair succeeds with probability one on an ideal memory and $`F_e`$ on the actual memory. The fixed-block thresholds use $`F_e`$ alone.

### A qubit that passes every number test

Write the two logical states directly into $`|0\rangle`$ and $`|1\rangle`$. An even phase law with adjacent-level coherence $`r=\mathbb E[\cos\theta]`$ multiplies off-diagonal matrix entries by $`r`$. This is equivalent to applying the phase flip $`Z=\mathrm{diag}(1,-1)`$ with probability $`q=(1-r)/2`$. On the entangled pair the phase flip gives a state orthogonal to the original one. Hence $`F_e=1-q`$, and convexity gives the matching upper bound $`\varepsilon_\diamond\le q`$.

For a mixture of zero phase and uniform phase with equal weights, $`r=1/2`$. The qubit therefore survives the pair test with probability $`3/4`$, even though either individual bit survives with certainty. This example will reappear in the [two-use comparison](#two-independent-uses).

## Translating the physical assumptions

| Symbol | Role in the memory problem |
|---|---|
| $`\hat n=a^\dagger a`$ | Photon number. Its eigenvalues are nonnegative integers, each with one number state. The excitation energy above vacuum is $`\hbar\omega\langle\hat n\rangle`$. |
| $`U_\theta=e^{-i\theta\hat n}`$ | Rotation by the dimensionless angle $`\theta`$. A known offset can be undone. The realized random angle stays hidden. |
| $`\mathcal E,\mathcal R`$ | Encoder and recovery. Both are completely positive and trace preserving. A recovery may use a fresh auxiliary system and a measurement. Every outcome counts. |
| $`\mathcal D_p`$ or $`\mathcal D_\mu`$ | Average of the rotation channel against a density $`p(\theta)`$ or general phase law $`\mu`$ on the circle. |
| $`d,E,N`$ | Logical dimension, a bound on mean photon number, and a hard cutoff allowing levels zero through $`N-1`$. The two-mode problem imposes the cutoff on each oscillator. |

In the [single-oscillator model](../science/01-model-and-question.md#allowed-operations-and-information), a classical encoding record may survive the interval. Only the oscillator carries quantum data through it. In the [two-oscillator model](../science/08-two-oscillators.md#model-and-theorem), a joint encoder sends its output through two independent channels and the recovery receives just those two outputs. Neither task allows a coherent bypass, preshared entanglement across the interval, an external phase observation, or correction during storage.

## One oscillator and a density

### A constraint on every code

Fix the encoder and decoder. At angle $`\theta`$, call the pair-test probability $`f(\theta)`$. The average fidelity under density $`p`$ is $`\int p(\theta)f(\theta)\,d\theta`$. A number coherence $`|n\rangle\langle m|`$ picks up the factor $`e^{-i(n-m)\theta}`$. Uniform averaging kills that factor unless $`n=m`$. Because each number has just one state, the resulting channel can be implemented by measuring number and preparing that number state.

The reference and output are then separable. Each normalized product vector has squared overlap at most $`1/d`$ with $`|\Phi_d\rangle`$ by Cauchy–Schwarz. Convexity extends the bound to separable mixtures, including a retained classical record. Thus

```math
0\le f(\theta)\le1,\qquad
\int_{-\pi}^{\pi}f(\theta)\,d\theta\le\frac{2\pi}{d}.
```

If $`p`$ is even and nonincreasing away from zero, its highest-density interval of that length is centered at zero. Moving any available weight there gives the [universal bound](../science/02-exact-benchmark.md#universal-converse)

```math
F_e\le w_d(p)=\int_{-\pi/d}^{\pi/d}p(\theta)\,d\theta .
```

### How the code finds the right cell

The [finite code](../science/03-constructive-achievability.md#quotient-and-remainder) places equal amplitudes on the numbers $`dk+j`$ for $`0\le k\lt M`$, with $`j`$ the logical label. After rotation split each number into quotient and remainder. For each basis state the result is

```math
\left(\frac1{\sqrt M}\sum_{k=0}^{M-1}
e^{-ikd\theta}|k\rangle\right)\otimes
e^{-ij\theta}|j\rangle .
```

The first factor is the same for every logical label. Measuring it estimates $`d\theta`$ modulo $`2\pi`$ without reading the data. Increasing $`M`$ sharpens the estimate, but phases separated by $`2\pi/d`$ still give the same first factor. They differ on the second factor by a logical phase operation.

In the limit those operations form a discrete phase mixture with identity weight $`w_d(p)`$. The [full channel convergence](../science/03-constructive-achievability.md#convergence-of-the-complete-logical-channel) proves the fidelity supremum and the half-diamond error infimum $`1-w_d(p)`$. When $`d\gt1`$ and the density is continuous and strictly decreasing on $`(0,\pi)`$, the discontinuous ideal response cannot come from a normal code. The [nonattainment argument](../science/02-exact-benchmark.md#continuity-and-nonattainment) explains why the distinction between a supremum and a maximum matters.

### What the photons cost

A bound $`E`$ on the encoded mean for every input allows rare high-number events. Even so, comparing two rotated purifications bounds the response change across an angle $`\delta`$ by $`\sqrt{2E|\delta|}`$. The response must round off the ideal jump over a width of order at least $`1/E`$. At fixed $`d\ge2`$ and fixed continuously differentiable even unimodal density with $`p'(\pi/d)\lt0`$, the slope at the boundary turns that width into a fidelity penalty of order $`E^{-2}`$. The sine envelope with a retained random cyclic shift [achieves the same order](../science/04-finite-resources.md#sharp-mean-energy-law).

Under pure loss, the no-loss amplitude of number state $`n`$ is $`\eta^{n/2}`$, where $`\eta`$ is transmissivity. Higher levels therefore have a second cost. In the convention $`\mathfrak D[L]\rho=L\rho L^\dagger-\{L^\dagger L,\rho\}/2`$, a loss generator $`\kappa\mathfrak D[a]`$ gives $`\eta=e^{-\kappa t}`$. Phase diffusion $`\kappa_\phi\mathfrak D[\hat n]`$ gives unwrapped variance $`\kappa_\phi t`$ and adjacent coherence $`e^{-\kappa_\phi t/2}`$. Read the [hard-cutoff loss bound](../science/04-finite-resources.md#5-pure-loss-an-exact-hard-cutoff-distance) separately from the [time dependence of phase uncertainty](../science/05-noise-laws-and-architecture.md#5-translating-phase-uncertainty-into-storage-time).

## A probe that distinguishes a half-turn

Suppose the only possible rotations are zero and a half-turn. Encode $`j=0,1`$ as $`(|j\rangle+|j+3\rangle)/\sqrt2`$. After splitting off the block index, zero phase gives the plus state on the block. A half-turn gives the minus state because the block spacing is odd. Measure that sign and undo the logical $`Z`$ in the minus case. Both branches restore the logical state, including its correlations with a reference. With spacing two the sign would always be plus and the same recovery could no longer distinguish the errors.

For a general singular law the useful angles can form a continuum of zero total length. The [separation theorem](../science/07-singular-phases.md#one-use-separation-theorem) uses irregularly spaced copies to detect and estimate such phases. On the other outcome the decoder applies the recovery for the density. For singular mass $`s`$ and normalized density component $`f`$, this gives $`F_d(\mu)=s+(1-s)F_d(f)`$ at fixed dimension and unlimited energy. The [growing-register result](../science/07-singular-phases.md#register-size-under-a-photon-cutoff) requires additional regularity and a hard cutoff.

## Two independent uses

On each oscillator the mixture from the qubit example is $`\mathcal M_N=(\mathrm{id}+\Delta)/2`$, where $`\Delta`$ completely dephases in number. On one use, direct encoding into $`d\le N`$ levels achieves the upper bound $`(1+1/d)/2`$. The identity branch preserves the pair perfectly and dephasing leaves precisely its classical label correlations.

For two independent uses, call the four scores $`F_0,F_R,F_C,F_{RC}`$ according to whether neither, the first, the second or both oscillators dephase. The row and column scores refer to the same recovery. Since $`F_0\le1`$ and $`F_{RC}\le1/d`$, their equal-weight average reaches $`3/4`$ only if

```math
(1-F_R)+(1-F_C)\le1/d.
```

If the receiver learned which oscillator dephased, a [code based on the sum of the two number labels](../science/08-two-oscillators.md#one-use-two-uses-and-capacity) could store $`d=N`$ at this threshold. A decoder with no such information must handle both possibilities at once.

### Eight levels per oscillator

Label the 64 cells by their number pair $`(i,j)`$. Assign color $`k`$ to a cell when $`i+j`$ modulo eight is $`2k`$ or $`2k+1`$. For instance, row zero has colors $`0,0,1,1,2,2,3,3`$. Every row and every column contains two cells of each color. Encode $`|k\rangle`$ as the uniform superposition over its 16 cells, with amplitude $`1/4`$ per cell.

Dephasing the first oscillator leaves a mixture of row restrictions. Dephasing the second leaves column restrictions. For one color collect the normalized restrictions into a single list with Gram matrix $`G_k`$, the matrix of their mutual inner products. Send each vector to $`|k\rangle`$ tensored with the corresponding column of $`\sqrt{G_k}`$. The columns have exactly the required inner products. Hence the assignment extends to an isometry even if the original vectors are linearly dependent. Extend it on each color space, combine the maps coherently and discard the auxiliary system.

The [eight-level calculation](../science/08-two-oscillators.md#eight-levels-per-oscillator) gives $`F_0=1`$, $`F_{RC}=1/4`$ and $`F_R=F_C=1/2+(1+\cot(\pi/16))/16`$. Their average is

```math
F_e=\frac9{16}+\frac{1+\cot(\pi/16)}{32}
=0.750854359\ldots .
```

The code clears the threshold by less than one thousandth. This certifies a feasible dimension. It leaves open the exact optimum at general finite cutoffs.

### Why the square root appears

A row and a column intersect at one cell. Pulling that intersection back through an encoder Kraus operator gives a matrix of rank at most one. Perfect recovery on both families would require these overlaps to be scalar multiples of the logical identity. The [converse](../science/08-two-oscillators.md#converse-for-arbitrary-joint-codes) quantifies the mismatch even for arbitrary mixed encoders. The [balanced construction](../science/08-two-oscillators.md#achievability-at-every-cutoff) controls how closely one recovery can align the two families.

When $`d`$ is comparable to $`\sqrt N`$, the best joint codes lose about $`d/(2N)`$ in total on the two single-error branches. Balancing this against $`1/d`$ gives the leading scale. The proof controls the remainder and establishes $`d_N=\sqrt{2N}+O(1)`$ at fidelity $`3/4`$. At $`N=2t^2`$ the leading corrections cancel for $`d=2t`$. A [finer calculation](../science/08-two-oscillators.md#the-sign-of-the-correction) shows that grouping rows in triples allows a fixed code to clear the threshold for every sufficiently large integer $`t`$.

## A missing location report

Use the channel fidelity from Wilde §9.5 again. A location report names the oscillators that dephased. It says nothing about their number outcomes. For two oscillators, start with a perfect report and erase it independently with probability $`p`$. When exactly one oscillator dephased, the best guess is wrong half the time after an erasure. Hence $`e_1=p/2`$.

At fidelity $`3/4`$, [the general threshold law](../science/09-fixed-blocks.md#reading-the-threshold) then gives dimension of order $`N/\sqrt{1+Np/2}`$. A fixed positive erasure probability still leaves square-root growth. Reducing it to $`1/N`$ restores linear growth. The comparison also works for a quantum record that a measurement cannot distinguish perfectly. The [joint recovery proof](../science/10-common-recovery.md) uses one isometry as in Wilde §5.2, now with the flag as an input. It has to preserve all the overlaps between possible input vectors, including nonorthogonal flags.

With three oscillators the same fidelity target lies strictly between $`1/2`$ and $`7/8`$, the probabilities of at most one and at most two dephasings. No record is needed for linear growth. For example take nine levels and the three Fourier words with all indices equal to zero, three or six. Uniform number dephasing acts as a uniform shift of a Fourier index. Measure which translate of these three words contains the output, without reading which word. Undo a shift affecting the fewest coordinates. The [coset count](../science/09-fixed-blocks.md#an-explicit-three-oscillator-code) gives the pair-test score $`137/162`$. A wrong shift within the code cycles the three labels and has zero trace, so it contributes zero to Wilde’s formula.

## A dimension and a rate

At the same hard cutoff, the [cyclic phase capacity formula](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity/blob/70793515f76fb7083f12ca0579505409fa6d8415/science/02-phase-quantization.md) from the companion project evaluates the many-use channel. Averaging the $`N`$ discrete phase powers realizes complete dephasing exactly. Including the identity branch gives probabilities $`q_0=(N+1)/(2N)`$ and $`q_m=1/(2N)`$ for $`1\le m\lt N`$. With Shannon entropy in bits, the capacity in qubits per use is

```math
Q_N=\log_2 N-H(q)=\frac{N+1}{2N}\log_2(N+1)-1.
```

The [capacity comparison](../science/08-two-oscillators.md#one-use-two-uses-and-capacity) takes block length to infinity at each fixed cutoff and lets error tend to zero. The [two-use theorem](../science/08-two-oscillators.md#model-and-theorem) counts a **total** logical dimension at fixed error. Its logarithmic rate is $`\tfrac12\log_2 d_N`$ per use. As $`N`$ increases, this rate divided by $`Q_N`$ tends to $`1/2`$. The comparison uses the same cutoff on both sides. A mean-energy constraint would allow different inputs.
