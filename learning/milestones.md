# Thirty milestones for understanding Bosonic Phase Memory

What can an oscillator remember if a phase rotation leaves the energy levels intact but changes the interference between them? Start with a single oscillator and end by asking when a record of dephased locations changes the size of a protected register.

The **12 background milestones** connect number states, noise, recovery and reference systems. By M12 the physical resources, error criterion and information available to the decoder are specified. The **18 narrative milestones** follow the argument from a single code’s response to a bound on every code. They compare that bound with explicit recoveries, track the photon cost, and explain what changes for singular noise and for two uses. M30 connects fixed blocks and imperfect records to the many-use communication problem.

The [source bridge](anchor.md) selects passages from **Mark M. Wilde, _Quantum Information Theory_, second edition, Cambridge University Press (2017)**. The [section numbers][Wilde] below refer to the published edition. The textbook supplies the quantum-information tools. The linked science pages give the oscillator arguments and their hypotheses, and [prior work](../science/06-prior-work.md) locates the borrowed constructions and research results.

[Learning routes](README.md) · [Single-oscillator theorem](../science/02-exact-benchmark.md) · [Two-oscillator theorem](../science/08-two-oscillators.md)

## Phase I — Background and preliminaries (M01–M12)

<a name="m01"></a>

### M01 — One oscillator and its number basis

**Central question.** What does it mean for a single physical oscillator to contain a many-dimensional logical register?

**Understanding target.** Distinguish the oscillator's number states $`|n\rangle`$, its nondegenerate number operator $`\hat n`$, and a logical system of dimension $`d`$. An infinite collection of available levels establishes a state-space possibility. It does not establish accurate storage under noise. Photon number is dimensionless, while the excitation energy above vacuum is $`\hbar\omega\langle\hat n\rangle`$.

**Dependencies and story role.** No prior milestone is required. The distinction between carrier and register fixes what can be varied when choosing a code.

**Conceptual connection.** The distinction between physical levels and logical information is the basis for asking whether more oscillator energy can improve a memory without limit.

**Source pointers.** [Wilde §3.7 on qudits][Wilde] · [Physical channel and notation](../science/01-model-and-question.md#physical-channel-and-notation), and [The memory task](../science/01-model-and-question.md#the-memory-task).

<a name="m02"></a>

### M02 — Phase rotations and coherence

**Central question.** How can a phase rotation damage stored information while leaving every photon-number population unchanged?

**Understanding target.** Explain the action $`U_\theta|n\rangle=e^{-in\theta}|n\rangle`$ and distinguish a global phase from a relative phase between different number states. A coherence $`|n\rangle\langle m|`$ acquires the factor $`e^{-i(n-m)\theta}`$. The same phase uncertainty therefore affects different number separations in different ways.

**Dependencies and story role.** Depends on [M01](#m01). It turns the number basis into a concrete error mechanism and establishes why preserving basis labels alone is insufficient.

**Conceptual connection.** Phase sensitivity is controlled by differences of number eigenvalues. This connects the register's spread in number to the difficulty of preserving its superpositions, and later to the modular phase acquired by the gauge subsystem.

**Source pointers.** [Wilde §§3.2–3.3 on relative phases and unitaries][Wilde] · [Physical channel and notation](../science/01-model-and-question.md#physical-channel-and-notation).

<a name="m03"></a>

### M03 — A random phase as a quantum channel

**Central question.** How does uncertainty about a phase become a deterministic map on density operators?

**Understanding target.** Interpret $`\mathcal D_p(\rho)=\int p(\theta)U_\theta\rho U_\theta^\dagger d\theta`$ as averaging over an unobserved classical variable. Understand the circle normalization, why a known offset can be removed, and why the Fourier coefficient $`\widehat p(n-m)`$ multiplies the corresponding coherence. A wrapped Gaussian phase density is a probability law. It should not be confused with the separate phase-space definition of a bosonic Gaussian channel.

**Dependencies and story role.** Depends on [M01](#m01) and [M02](#m02). It packages the physical error into the channel that every admissible protocol must use.

**Conceptual connection.** Fourier coefficients connect a statistical phase law to measurable quantum coherences, while the density itself will determine the final fidelity optimum.

**Source pointers.** [Wilde §§4.1, 4.4 and 4.7 on mixed states and channels][Wilde] · [Physical channel and notation](../science/01-model-and-question.md#physical-channel-and-notation), and the distinction in [Capacities and one-shot communication](../science/06-prior-work.md#capacities-and-one-shot-communication).

<a name="m04"></a>

### M04 — Entanglement with an inaccessible reference

**Central question.** What must a memory preserve when the stored register is part of a larger quantum state?

**Understanding target.** Distinguish the accessible logical register from an untouched reference that may be entangled with it. Preserving the logical register means preserving those correlations as well as its local populations. Understand why the reference used to evaluate a channel is not an extra memory available to the encoder or recovery, and why a reference of dimension $`d`$ suffices for an input of dimension $`d`$.

**Dependencies and story role.** Depends on [M03](#m03). It extends the storage task beyond individually selected pure states and prepares the operational error criteria.

**Conceptual connection.** Entanglement distinguishes a quantum memory from a device that measures a classical label and prepares a replacement. That distinction becomes the central obstruction in the converse.

**Source pointers.** [Wilde §§3.5–3.8 and 5.1 on entanglement and purification][Wilde] · [Allowed operations and information](../science/01-model-and-question.md#allowed-operations-and-information), and [Statement and conventions](../science/02-exact-benchmark.md#statement-and-conventions).

<a name="m05"></a>

### M05 — Encoders, recovery, and deterministic channels

**Central question.** What class of physical procedures is included when a theorem optimizes over every encoder and recovery?

**Understanding target.** Read $`\Lambda=\mathcal R\mathcal D_p\mathcal E`$ as a composition of completely positive trace-preserving maps. Encoding and recovery may use fresh ancillas, measurements, and conditional operations. Every outcome must be included in the overall map. A normalized successful branch, considered without its probability and unsuccessful branches, is a different operational task.

**Dependencies and story role.** Depends on [M03](#m03) and [M04](#m04). It defines the mathematical competitors against which a proposed code will be compared.

**Conceptual connection.** Kraus descriptions express both noise and recovery as quantum operations. This permits a single universal bound to include procedures with very different internal implementations.

**Source pointers.** [Wilde §§4.4–4.6 and 5.2 on channels and isometries][Wilde] · [Allowed operations and information](../science/01-model-and-question.md#allowed-operations-and-information), and [Statement and conventions](../science/02-exact-benchmark.md#statement-and-conventions).

<a name="m06"></a>

### M06 — Learning an error without learning the state

**Central question.** How can a recovery measurement reveal useful error information without revealing the unknown logical amplitudes?

**Understanding target.** Distinguish an error syndrome from a measurement of the logical state. Understand the role of input-independent error information in a recoverable encoding, and the difference between learning a noise label and learning which codeword was present. The later gauge measurement works because its outcome distribution is independent of the logical input at fixed phase.

**Dependencies and story role.** Depends on [M04](#m04) and [M05](#m05). It supplies the conceptual requirement that a useful decoder must satisfy before its explicit oscillator realization is introduced.

**Conceptual connection.** In the quotient and remainder factorization, the quotient carries information about the disturbance while the logical system and reference remain unmeasured.

**Source pointers.** [Wilde §§4.2 and 5.3–5.4 on measurements and instruments][Wilde] · [Quotient and remainder](../science/03-constructive-achievability.md#quotient-and-remainder), as the later realization of this principle.

<a name="m07"></a>

### M07 — Fidelity and operational channel error

**Central question.** Which quantity answers whether the entire register has been preserved, and which answers the worst-case distinguishability question?

**Understanding target.** Distinguish maximally mixed-input entanglement fidelity $`F_e`$, worst-case reference-assisted fidelity $`F_{\mathrm{ref}}`$, and half the diamond distance $`\varepsilon_\diamond`$. The first two are squared pure-state overlaps after purification. The third optimizes operational distinguishability over reference-assisted inputs. Understand $`F_{\mathrm{ref}}\le F_e`$ and $`\varepsilon_\diamond\ge1-F_e`$, without assuming equality for every channel.

**Dependencies and story role.** Depends on [M04](#m04) and [M05](#m05). It fixes the success criteria before any optimum is stated.

**Conceptual connection.** One entangled test state can supply a universal lower bound on worst-case error, but matching that bound requires additional structure of the recovered channel.

**Source pointers.** [Wilde §§9.1–9.3 and 9.5 on distance and channel fidelity][Wilde] · [Error measures](../science/01-model-and-question.md#error-measures), and [Transfer to reference fidelity and diamond error](../science/02-exact-benchmark.md#4-transfer-to-reference-fidelity-and-diamond-error).

<a name="m08"></a>

### M08 — Photon support and mean energy

**Central question.** Which resource is being bounded when a finite oscillator encoding is called low energy?

**Understanding target.** Distinguish a hard photon cutoff, the mean photon number for the maximally mixed logical state, and the largest mean over all logical inputs. A mean bound permits small high-number tails. A hard support bound excludes them. An encoder can also average energy over a retained classical seed, in which case distinguish the all-input unconditional mean from the mean within any one seed branch.

**Dependencies and story role.** Depends on [M01](#m01), [M05](#m05), and [M07](#m07). It supplies the resource vocabulary needed to interpret the construction and its physical cost.

**Conceptual connection.** Hilbert-space dimension, photon number, and error suppression are different quantities. Comparing codes meaningfully requires identifying which of them is fixed.

**Source pointers.** [Wilde §§4.1 and 4.3 on expectations and reduced states][Wilde] · [Encoder and photon resources](../science/03-constructive-achievability.md#encoder-and-photon-resources), and [Conventions and resource ledger](../science/04-finite-resources.md#1-conventions-and-resource-ledger).

<a name="m09"></a>

### M09 — Modular error cells in bosonic codes

**Central question.** Why can a syndrome identify an error only up to a periodic ambiguity?

**Understanding target.** Understand a modular variable as a value known within a repeating cell. Different physical disturbances can produce the same measured representative while differing by a logical operation. This is the geometric idea behind the phase aliases in the number-phase code. For instance, if the measurement resolves $`2\theta`$ modulo $`2\pi`$, rotations separated by $`\pi`$ give the same result. A logical qubit can still experience a phase flip.

**Dependencies and story role.** Depends on [M02](#m02), [M06](#m06), and [M08](#m08). It introduces the ambiguity that a sharper syndrome measurement will not remove.

**Conceptual connection.** Better resolution within a cell and distinguishing different cells are separate tasks. The exact memory limit will arise from the probability of the identity cell.

**Source pointers.** [Wilde §§3.7 and 4.2 on qudit phases and measurement][Wilde] · [Construction and inherited ingredients](../science/03-constructive-achievability.md#construction-and-inherited-ingredients), and [Matching logical channel](../science/02-exact-benchmark.md#matching-logical-channel).

<a name="m10"></a>

### M10 — Phase diffusion and photon loss are different

**Central question.** Why does an encoding that handles phase uncertainty need a separate analysis when photons can be lost?

**Understanding target.** Phase rotations preserve number populations. Pure loss transfers population toward lower number states and changes amplitudes even in its no-loss Kraus branch. Interpret transmissivity $`\eta`$, the no-loss operator $`\eta^{\hat n/2}`$, and the dependence of loss on photon number. The same added photon support that improves phase resolution can increase exposure to loss.

**Dependencies and story role.** Depends on [M02](#m02), [M03](#m03), [M05](#m05), and [M08](#m08). It identifies a second physical noise mechanism without importing it into the phase-only theorem.

**Conceptual connection.** Noise-adapted coding must account for the actual channel. A small-parameter expansion or a successful phase-only construction does not determine the optimum of the combined channel.

**Source pointers.** [Wilde §§4.4 and 4.7 on Kraus representations and noise models][Wilde] · [Pure loss: an exact hard-cutoff distance](../science/04-finite-resources.md#5-pure-loss-an-exact-hard-cutoff-distance).

<a name="m11"></a>

### M11 — A storage interval versus active fault tolerance

**Central question.** Which physical task is being studied when ideal encoding and recovery surround one noisy interval?

**Understanding target.** Distinguish the channel-coding task with ideal endpoint operations from repeated correction with imperfect sensors, ancillas, controls, and gates during storage. Both memory tasks allow arbitrary deterministic endpoint channels. During the interval only the stated noise acts. It gives neither a preparation-time estimate nor a fault-tolerance threshold for a continuously operated device.

**Dependencies and story role.** Depends on [M05](#m05), [M06](#m06), and [M10](#m10). It locates the memory problem within the broader error-correction setting and identifies which hardware costs are outside its optimization.

**Conceptual connection.** A change in the timing of correction changes the admissible channel factorization. Results for one completed storage interval cannot be assigned to an entire actively corrected lifetime without a new argument.

**Source pointers.** [Wilde §§4.4–4.6 on composing operations][Wilde] · [Allowed operations and information](../science/01-model-and-question.md#allowed-operations-and-information), and [Energy, controls, and additional noise](../science/05-noise-laws-and-architecture.md#energy-controls-and-additional-noise).

<a name="m12"></a>

### M12 — The two memory problems

**Central question.** What precisely is held fixed, what is optimized, and what information can the protocol use?

**Understanding target.** For the central-cell theorem, take a fixed $`d`$, fixed known even unimodal $`L^1`$ phase density, one oscillator with nondegenerate number spectrum, arbitrary deterministic endpoint channels, and no coherent bypass or preshared entanglement across the interval. Retained classical encoding records are allowed in an explicit extension. Additional information about the realized phase is a different resource. The theorem optimizes fidelity and diamond error without a photon budget.

For the second task, each of two oscillators has $`N`$ levels. Independently on each, the channel either does nothing or removes all number coherences with equal probability. One joint encoder and one joint decoder must reach $`F_e\ge3/4`$ without knowing which dephasings occurred. The objective is the largest feasible $`d`$. In the [fixed-block version](../science/09-fixed-blocks.md#model-and-theorem), vary the target fidelity and the fixed number of oscillators. A supplied flag can report imperfect information about the dephased subset to the decoder. Distinguish it from a measurement of the actual phase.

**Dependencies and story role.** Integrates [M01–M11](#m01), particularly [M07](#m07), [M08](#m08), and [M11](#m11). It closes the background phase by identifying how the carrier, phase law, cutoff and success criterion enter each optimization.

**Conceptual connection.** The quantifiers and resource boundaries determine what an all-code converse must prove and what a matching construction must actually deliver.

**Source pointers.** [Wilde §§5.1–5.2, 9.5 and 24.1 on channel tests and task definitions][Wilde] · [Allowed operations and information](../science/01-model-and-question.md#allowed-operations-and-information), [Statement and conventions](../science/02-exact-benchmark.md#statement-and-conventions) and [two independent uses](../science/08-two-oscillators.md).

## Phase II — Narrative and innovation (M13–M30)

<a name="m13"></a>

### M13 — A code's phase-response function

**Central question.** How can the performance of an arbitrarily complicated encoding and recovery be represented by one function of phase?

**Understanding target.** Fix the protocol and define $`f(\theta)=F_e(\Lambda_\theta)`$ for a deterministic phase. Explain why $`0\le f\le1`$ and why the noisy-channel fidelity is $`\int p(\theta)f(\theta)d\theta`$. The protocol is held fixed while the phase is varied. Optimizing a separate recovery for every known phase would change the task.

**Dependencies and story role.** Depends on [M03](#m03), [M05](#m05), [M07](#m07), and [M12](#m12). It begins the narrative with the local mathematical object that makes the universal converse possible.

**Conceptual connection.** Linearity in the channel turns quantum-memory performance into a weighted response problem while retaining the restrictions that make the response physically realizable.

**Source pointers.** [Wilde §§4.4 and 9.5 on mixture channels and their fidelity][Wilde] · [The protocol's phase response](../science/02-exact-benchmark.md#1-the-protocols-phase-response).

<a name="m14"></a>

### M14 — Uniform averaging and the fidelity budget

**Central question.** What constraint must every physical phase-response function obey, regardless of the chosen code?

**Understanding target.** Follow uniform averaging from $`U_\theta`$ to complete dephasing in the nondegenerate number basis, and then to a measure-and-prepare logical channel. Its maximally entangled overlap is at most $`1/d`$, giving $`\int f(\theta)d\theta\le2\pi/d`$. Conditional recovery from a retained classical encoding record still has this property.

**Dependencies and story role.** Depends on [M02](#m02), [M04](#m04), [M05](#m05), and [M13](#m13). It supplies the code-independent restriction that the remaining converse will exploit.

**Conceptual connection.** The oscillator's nondegenerate spectrum makes complete phase uncertainty destroy entanglement. Classical information can guide preparation afterward, but cannot turn that averaged channel into an entanglement-preserving memory.

**Source pointers.** [Wilde §§4.3, 4.7 and 9.5 on separability, dephasing and fidelity][Wilde] · [Uniform phase averaging destroys the oscillator's entanglement](../science/02-exact-benchmark.md#2-uniform-phase-averaging-destroys-the-oscillators-entanglement).

<a name="m15"></a>

### M15 — Why unimodality selects one central cell

**Central question.** Where should a bounded response with a fixed integral budget be placed to collect the greatest probability mass?

**Understanding target.** Understand the threshold argument that compares $`f`$ with the indicator of $`[-\pi/d,\pi/d]`$. Evenness and monotonic decrease away from zero make this interval the highest-density set of the required angular measure. The argument establishes $`F_e\le w_d(p)`$ without assuming that the discontinuous indicator is a physical finite-code response.

**Dependencies and story role.** Depends on [M09](#m09), [M13](#m13), and [M14](#m14). It converts the uniform budget into the sharp upper bound for the stated density class.

**Conceptual connection.** A probability-mass optimization links the noise law to the geometry of a correctable phase cell. For a multimodal density the best measurable set can be disconnected, and the same converse does not automatically provide a matching code.

**Source pointers.** [Wilde §9.5 for the overlap being averaged][Wilde] · [Unimodality puts the allowed response under the central peak](../science/02-exact-benchmark.md#3-unimodality-puts-the-allowed-response-under-the-central-peak), and [Edge cases and scope](../science/02-exact-benchmark.md#edge-cases-and-scope).

<a name="m16"></a>

### M16 — From a fidelity converse to operational bounds

**Central question.** What does the fidelity ceiling imply for an arbitrary reference-assisted input or a channel-discrimination experiment?

**Understanding target.** Explain why $`F_{\mathrm{ref}}\le F_e\le w_d(p)`$ and why the maximally entangled input gives $`\varepsilon_\diamond\ge1-F_e\ge1-w_d(p)`$. These are bounds for every admissible protocol. At this stage they do not establish that any code approaches the bounds, or that fidelity and diamond error coincide for a general recovered channel.

**Dependencies and story role.** Depends on [M07](#m07) and [M15](#m15). It completes the universal converse in all three stated metrics before turning to achievability.

**Conceptual connection.** A single witness of lost entanglement can constrain the worst possible memory error. Equality requires a construction whose residual errors can be identified in the appropriate channel norm.

**Source pointers.** [Wilde §§9.1–9.3 and 9.5 on operational distance and fidelity][Wilde] · [Transfer to reference fidelity and diamond error](../science/02-exact-benchmark.md#4-transfer-to-reference-fidelity-and-diamond-error).

<a name="m17"></a>

### M17 — The finite comb and quotient–remainder split

**Central question.** How can one oscillator carry both an unknown logical state and information useful for estimating its phase error?

**Understanding target.** Interpret $`V_M|j\rangle=M^{-1/2}\sum_{k=0}^{M-1}|dk+j\rangle`$ as an isometric encoding with distinct number residues. Under $`|dk+j\rangle\mapsto|k\rangle_G|j\rangle_L`$, a phase rotation factors into a gauge state depending on $`d\theta`$ and a logical rotation depending on $`\theta`$. This factorization also holds with an inaccessible reference. The photon cutoff is $`N-1`$ with $`N=dM`$.

**Dependencies and story role.** Depends on [M06](#m06), [M08](#m08), [M09](#m09), and [M12](#m12). It introduces the explicit finite code that will meet the converse in the limit.

**Conceptual connection.** Redundancy is stored in the quotient coordinate while logical information occupies the remainder. The number-phase construction is inherited. The project compares its performance with that of every admissible code.

**Source pointers.** [Wilde §§3.5, 3.7 and 5.2 on tensor factors and isometries][Wilde] · [Encoder and photon resources](../science/03-constructive-achievability.md#encoder-and-photon-resources), [Quotient and remainder](../science/03-constructive-achievability.md#quotient-and-remainder), and [Established number-phase constructions](../science/06-prior-work.md#established-number-phase-constructions).

<a name="m18"></a>

### M18 — Gauge phase measurement and a complete recovery

**Central question.** What actual measurement and conditional operation turn the quotient coordinate into a valid decoder?

**Understanding target.** Explain the finite-support phase POVM, its principal outcome interval, and the correction $`e^{+i\phi J/d}`$. The gauge outcome estimates $`d\theta`$ modulo $`2\pi`$ without measuring the logical amplitudes. Understand why the recovery includes a complementary outcome outside the occupied gauge support. A channel must be trace preserving on its entire input space, even if the intended phase-noise input never reaches that outcome.

**Dependencies and story role.** Depends on [M05](#m05), [M06](#m06), [M09](#m09), and [M17](#m17). It makes the achievability protocol a complete physical quantum operation.

**Conceptual connection.** Conditional recovery connects syndrome information to an inverse operation, while the branch choice retains the unresolved modular ambiguity.

**Source pointers.** [Wilde §§4.2 and 5.3 on measurement and instruments][Wilde] · [Gauge phase POVM and correction](../science/03-constructive-achievability.md#gauge-phase-povm-and-correction), and [Conditional logical rotation](../science/03-constructive-achievability.md#conditional-logical-rotation).

<a name="m19"></a>

### M19 — Exact finite-code channel formulas

**Central question.** How can the complete finite $`M`$ protocol be calculated before taking an ideal limit?

**Understanding target.** Understand the Schur coefficients $`C^{(M)}_{jh}`$ as the factors multiplying logical matrix elements. Their finite sums contain the phase density's Fourier coefficients and the decoder's sinc factors. The identity $`D_M(d\delta)D_d(\delta)=D_{dM}(\delta)`$ turns entanglement fidelity into a central-window convolution with a Fejér kernel. These formulas are exact for the specified finite code. Its raw channel generally mixes continuous diagonal rotations.

**Dependencies and story role.** Depends on [M03](#m03), [M07](#m07), and [M18](#m18). It provides a finite, reproducible description that will support both convergence and resource estimates.

**Conceptual connection.** Interference among a finite set of number amplitudes controls phase resolution, linking the physical decoder to positive Fourier kernels.

**Source pointers.** [Wilde §§4.4 and 9.5 on channel action and the fidelity formula][Wilde] · [Schur multiplier](../science/03-constructive-achievability.md#schur-multiplier), and [Fejér-kernel identity](../science/03-constructive-achievability.md#fejér-kernel-identity).

<a name="m20"></a>

### M20 — Phase aliases and channel convergence

**Central question.** What remains when the gauge estimates phase with arbitrarily fine resolution inside its modular cell?

**Understanding target.** Explain the limiting residual channel $`\Lambda_\infty=\sum_r w_r\mathrm{Ad}_{Z_d^r}`$, with each $`w_r`$ equal to a phase-cell probability. Increasing $`M`$ sharpens the estimate of $`d\theta`$ modulo $`2\pi`$. It does not identify the missing alias. The distinct powers of $`Z_d`$ give orthogonal maximally entangled output states, making the identity-cell probability operationally meaningful. Understand why convergence of every Schur coefficient implies diamond-norm convergence at fixed $`d`$, and why an $`L^1`$ density makes the finitely many branch boundaries harmless.

**Dependencies and story role.** Depends on [M04](#m04), [M07](#m07), [M09](#m09), and [M19](#m19). It supplies the full-channel limit required to match the operational converse.

**Conceptual connection.** Finite phase resolution disappears in the limit, while logical ambiguity between cells persists. These are distinct contributions to memory error.

**Source pointers.** [Wilde §§3.6–3.7 and 9.1 on entangled states and distance][Wilde] · [Convergence of the complete logical channel](../science/03-constructive-achievability.md#convergence-of-the-complete-logical-channel), and [Matching logical channel](../science/02-exact-benchmark.md#matching-logical-channel).

<a name="m21"></a>

### M21 — The exact optimum and its attainment limits

**Central question.** How do a universal upper bound and a convergent physical construction establish an exact answer without an optimal finite code?

**Understanding target.** Combine the converse with the phase-alias channel to obtain $`\sup F_e=\sup F_{\mathrm{ref}}=w_d(p)`$ and $`\inf\varepsilon_\diamond=1-w_d(p)`$. Distinguish equality of these optimized values from equality for each protocol. For $`d\gt 1`$ under the strict threshold condition in the theorem, a normal protocol's continuous response cannot equal the required discontinuous indicator, so the optimum is unattained. The $`d=1`$ and uniform-density cases are attained and provide useful boundaries.

**Dependencies and story role.** Integrates [M13–M20](#m13), particularly [M16](#m16) and [M20](#m20). It completes the core theorem before introducing quantitative finite-resource refinements.

**Conceptual connection.** A supremum can be physically meaningful through a sequence of normal finite-energy states. It must not be represented by an unnormalizable ideal phase state or by an unsupported maximum claim.

**Source pointers.** [Wilde §§9.1 and 9.5 on the channel tests being optimized][Wilde] · [Theorem](../science/02-exact-benchmark.md#theorem), [Continuity and nonattainment](../science/02-exact-benchmark.md#continuity-and-nonattainment), and [Edge cases and scope](../science/02-exact-benchmark.md#edge-cases-and-scope).

<a name="m22"></a>

### M22 — A classical twirl converts finite fidelity to error

**Central question.** How can a finite implementation obtain an exact diamond-error guarantee from its computed entanglement fidelity?

**Understanding target.** Explain the independent random cyclic $`X`$ conjugation and its retained classical seed. For the phase-only Schur channel, this makes the Schur matrix circulant and the logical channel a discrete phase Pauli mixture, while preserving $`F_M`$. Its identity probability is then exactly $`F_M`$, so $`F_{\mathrm{ref}}=F_M`$ and $`\varepsilon_\diamond=1-F_M`$. These identities apply to the twirled implementation and supply the operational achievability part of the mean-energy law in [M24](#m24).

**Dependencies and story role.** Depends on [M05](#m05), [M07](#m07), [M19](#m19), and [M21](#m21). It converts the exact finite-code formula into a sharp operational guarantee.

**Conceptual connection.** Classical randomization can simplify a channel without supplying a coherent bypass. The seed also makes the unconditional mean photon number input independent. Conditional energy remains a different quantity.

**Source pointers.** [Wilde §§3.7, 4.4 and 9.5 on qudit operations and channel mixtures][Wilde] · [The optional classical twirl](../science/03-constructive-achievability.md#an-optional-classical-twirl-gives-exact-finite-m-metric-identities), and [Converting finite fidelity into diamond error](../science/04-finite-resources.md#4-converting-finite-fidelity-into-diamond-error).

<a name="m23"></a>

### M23 — What controls the flat comb's convergence rate

**Central question.** How does the regularity of the phase density determine the photon support needed to approach the ideal cell probability?

**Understanding target.** Interpret $`F_M`$ as a positive-kernel average of the translated interval mass $`H(t)`$. For a Lipschitz density, cancellation of the odd part gives an $`O(1/N)`$ upper bound on the phase gap for the flat comb. A jump at the cell boundary can instead produce a $`\log N/N`$ rate. These estimates apply to the flat envelope and its decoder. The next milestone asks what every code must pay.

**Dependencies and story role.** Depends on [M08](#m08), [M19](#m19), and [M22](#m22). It turns qualitative convergence into finite-resource estimates with explicit hypotheses.

**Conceptual connection.** The tail structure of a phase-resolution kernel interacts with local behavior of the noise law at the decision boundary. A broad error scaling cannot be assigned without checking both.

**Source pointers.** [Wilde §9.5 for the finite fidelity evaluated here][Wilde] · [A derivative bound with an explicit constant](../science/04-finite-resources.md#21-a-derivative-bound-with-an-explicit-constant), [Fourier bound and the actual leading coefficient](../science/04-finite-resources.md#22-fourier-bound-and-the-actual-leading-coefficient), and [Bounded and bounded-variation densities](../science/04-finite-resources.md#23-bounded-and-bounded-variation-densities).

<a name="m24"></a>

### M24 — The sharp mean-energy cost of phase resolution

**Central question.** How does a mean photon budget limit every code’s approach to the ideal phase-cell probability, and which finite code matches the order?

**Understanding target.** Use the mean photon bound to explain why a code’s fidelity response changes by at most $`\sqrt{2E|\delta|}`$ across an angle separation $`\delta`$. Near the cell boundary, a nonzero density slope converts the width of that transition into an unavoidable penalty of order $`E^{-2}`$. Show that the inherited sine envelope and cyclic twirl match this order for fixed $`d\ge2`$ and a fixed continuously differentiable even unimodal density with $`p'(\pi/d)\lt0`$. The code meets the unconditional mean budget for every input.

**Dependencies and story role.** Depends on [M08](#m08), [M13–M15](#m13), [M22](#m22), and [M23](#m23). It combines the response budget and a mean-energy constraint with a specified finite construction.

**Conceptual connection.** The boundary argument gives a lower bound for all encoders, even ones with very high photon-number tails. The sine-envelope kernel supplies a matching upper bound on the gap.

**Source pointers.** [Wilde §§5.1 and 9.1–9.3 on comparing purifications][Wilde] · [Sharp mean-energy law](../science/04-finite-resources.md#sharp-mean-energy-law), [worked qubit example](../science/04-finite-resources.md#a-qubit-with-cosine-phase-noise), and [number-phase construction and envelope attribution](../science/06-prior-work.md#established-number-phase-constructions).

<a name="m25"></a>

### M25 — Photon loss under a hard cutoff

**Central question.** How much can pure loss change any input that is supported below a known photon number, including one entangled with a reference?

**Understanding target.** Understand the exact restricted half-diamond distance $`1-\eta^{n_{\max}}`$ and why its restriction is a hard support cutoff. The no-loss branch and the total probability of all loss branches together control the upper bound. The highest Fock state attains it. A mean photon number alone does not supply the same cutoff statement.

**Dependencies and story role.** Depends on [M07](#m07), [M08](#m08), and [M10](#m10). It provides a channel-level continuity estimate for adding physical loss to the finite phase-memory construction.

**Conceptual connection.** A resource restriction can turn an infinite-dimensional noise comparison into a uniform operational guarantee, but only when the restriction used in the proof matches the resource actually reported.

**Source pointers.** [Wilde §§4.4, 5.2 and 9.1 on channel representations and trace distance][Wilde] · [Pure loss: an exact hard-cutoff distance](../science/04-finite-resources.md#5-pure-loss-an-exact-hard-cutoff-distance), and [Proof, including entangled inputs](../science/04-finite-resources.md#proof-including-entangled-inputs).

<a name="m26"></a>

### M26 — A controlled joint-noise implementation

**Central question.** How can photon support be chosen when better phase resolution and greater loss exposure compete?

**Understanding target.** Explain the code-specific guarantee $`F_g^{\mathrm{loss+phase}}\ge\eta^{(N-1)/2}F_g^{\mathrm{phase}}`$ and its conversion to a diamond bound by the admissible twirl. Phase covariance preserves the phase-only converse as an upper bound on joint-noise fidelity. Balancing the finite phase gap against loss gives constructive excess-error bounds of order $`s^{1/2}`$ for the flat envelope and $`s^{2/3}`$ for the sine envelope, with $`s=-\log\eta\to0`$ at fixed $`d`$ and Lipschitz density.

**Dependencies and story role.** Integrates [M10](#m10), [M22–M25](#m22), and the unrestricted benchmark in [M21](#m21). It connects the exact phase theorem to an explicit implementation under an additional noise mechanism.

**Conceptual connection.** The no-loss polynomial structure gives a stronger bound than a generic continuity estimate. Neither that bound nor its optimized scaling determines the globally best joint loss–dephasing code.

**Source pointers.** [Wilde §§4.4 and 9.5 on Kraus contributions to fidelity][Wilde] · [A stronger loss bound for both envelopes](../science/04-finite-resources.md#6-a-stronger-loss-bound-for-both-envelopes), [Explicit energy–loss tradeoffs](../science/04-finite-resources.md#7-explicit-energyloss-tradeoffs), and [A finite numerical example](../science/04-finite-resources.md#8-a-finite-numerical-example).

<a name="m27"></a>

### M27 — What a Ramsey measurement tells us about storage time

**Central question.** If two experiments give the same decay of coherence between neighboring levels, do they support the same register for the same time?

**Understanding target.** Compare wrapped Gaussian and wrapped Cauchy phases with the same $`\widehat p(1)=e^{-\chi}`$. The higher Fourier coefficients and central-cell masses differ. Gaussian noise can give the smaller error for fixed $`d`$ at weak noise, while Cauchy noise can support the larger register at fixed nonzero target error. With exponential Ramsey decay the corresponding large-register lifetimes scale as $`d^{-2}`$ and $`d^{-1}`$. Quasistatic Gaussian frequency noise gives $`d^{-1}`$ instead.

**Dependencies and story role.** [M03](#m03), [M08](#m08), [M11](#m11) and [M21](#m21) connect the observable, photon resources and optimized cell probability. A specified law of accumulation in time turns that probability into a lifetime bound.

**Conceptual connection.** The same phase law can affect a different architecture in a different way. Two oscillators subject to the same phase can store information in a fixed-total-number subspace. Independent phases generally destroy these coherences. An external phase record or continuous correction changes the available operations.

**Source pointers.** [Wilde §§3.3 and 4.4 on evolution][Wilde] · [Equal Ramsey coherence](../science/05-noise-laws-and-architecture.md#4-equal-ramsey-coherence-does-not-give-a-universal-ordering) · [Storage time](../science/05-noise-laws-and-architecture.md#5-translating-phase-uncertainty-into-storage-time) · [Several modes](../science/05-noise-laws-and-architecture.md#several-modes).

<a name="m28"></a>

### M28 — A phase law concentrated on a set of zero angular length

**Central question.** Can the receiver correct a singular component while preserving the best performance on the density, even if nobody announces which component occurred?

**Understanding target.** For $`\mu=s\nu+(1-s)f(\theta)\,d\theta`$ with singular probability law $`\nu`$, explain why the fixed-register, unlimited-energy fidelity supremum is $`F_d(\mu)=s+(1-s)F_d(f)`$. Linearity supplies the upper bound. Irregularly spaced copies of a reversible code supply a phase probe. A low-rank test can recognize nearly all of the singular component with vanishing false alarms under the density. Both outcomes return a decoded state.

**Dependencies and story role.** [M06](#m06), [M13–M15](#m13), [M17](#m17) and [M21](#m21) explain the syndrome, the response budget and the base code. The [half-turn example](anchor.md#a-probe-that-distinguishes-a-half-turn) shows how block positions carry phase information without reading the data.

**Conceptual connection.** For an Ahlfors regular law of dimension $`\alpha`$ and a hard cutoff of $`N`$ levels, the largest one-use dimension at fixed half-diamond error strictly between zero and one is $`\Theta(N^{1-\alpha})`$. Smoothing gives the upper bound. Packing and aligning purifications across disjoint number bins give the lower bound. The fixed-register result alone would give no such growth law.

**Source pointers.** [Wilde §§5.1–5.3 and 9.2–9.4 on purifications, instruments and gentle measurement][Wilde] · [Separation theorem](../science/07-singular-phases.md#one-use-separation-theorem) · [One instrument](../science/07-singular-phases.md#two-outcomes-of-a-single-instrument) · [Cutoff law](../science/07-singular-phases.md#register-size-under-a-photon-cutoff).

<a name="m29"></a>

### M29 — One recovery for two independent dephasings

**Central question.** How well can a single decoder correct either a row measurement or a column measurement on a grid of number states?

**Understanding target.** For the two-use task of [M12](#m12), average the four branch fidelities of one code. Full dephasing leaves at most $`1/d`$ overlap. To reach $`3/4`$, the two single-dephasing branches can therefore lose at most $`1/d`$ in total. Explain how balanced sets of cells encode each label and why matching the Gram matrices of their row and column restrictions defines one isometric recovery. In the other direction, a row and a column intersect at one cell, making the corresponding logical overlap rank at most one. The proof uses this constraint even for nonisometric encoders.

**Dependencies and story role.** [M05–M07](#m05), [M12](#m12), [M14](#m14) and [M28](#m28) connect common recovery, fidelity, the cost of complete dephasing and the use of disjoint supports. The [eight-level example](anchor.md#eight-levels-per-oscillator) tests these ideas at finite size.

**Conceptual connection.** For $`d`$ comparable to $`\sqrt N`$, the optimized average fidelity is $`3/4+1/(4d)-d/(8N)+O(N^{-1})`$. The positive and negative corrections balance at $`d^2=2N`$. The theorem gives $`d_N=\sqrt{2N}+O(1)`$ along the full sequence. Determining the sign exactly at the balance point requires a finer estimate.

**Source pointers.** [Wilde §§5.2, 9.5 and 9.6 on isometries, entanglement fidelity and the Hilbert–Schmidt norm][Wilde] · [Common recovery](../science/08-two-oscillators.md#one-recovery-for-rows-and-columns) · [Converse](../science/08-two-oscillators.md#converse-for-arbitrary-joint-codes) · [Finite checks](../verification/README.md).

<a name="m30"></a>

### M30 — Which memory question does a dimension or a rate answer?

**Central question.** Why does adding a third oscillator restore linear growth at fidelity $`3/4`$, and how does that compare with a rate over long blocks?

**Understanding target.** Take the same half-identity, half-dephasing channel with $`N\ge2`$ levels per oscillator. At fidelity $`3/4`$ the one-use optimum dimension is two. For two independent uses the rate in logical qubits per use is $`\tfrac12\log_2 d_N`$. Compare it with the many-use, vanishing-error capacity $`Q_N=\frac{N+1}{2N}\log_2(N+1)-1`$. Their ratio tends to $`1/2`$. Identify where each calculation uses fixed error, a hard cutoff or a growing block length.

At a fixed number of uses, compare the target with the probability of at most $`r`$ dephasings. Explain why an exact match at an interior threshold costs half a power of $`N`$ without location information. Trace how the common recovery bounds losses and how a syndrome code gains fidelity on the next layer. Use [a missing location report](anchor.md#a-missing-location-report) to explain the change when the best error in guessing a size-$`r`$ pattern from its flag falls to order $`1/N`$.

**Dependencies and story role.** [M21](#m21), [M24](#m24), [M26–M29](#m26) connect the single-interval converse, matching codes, physical resources and two-use theorem. Explain why the central-cell formula needs a symmetric unimodal density, where singular mass enters, and when the finite loss guarantees apply.

**Conceptual connection.** In one mode, uniform averaging bounds the overlap with the reference. In two uses, the common recovery also constrains how closely the two single-error branches can preserve that reference. The capacity comparison instead optimizes reliable transmission through long blocks. The resource and error conventions determine which of these statements applies.

**Source pointers.** [Wilde §§13.5, 24.1 and 24.3–24.5 on coherent information and quantum capacity][Wilde] · [Single-mode theorem](../science/02-exact-benchmark.md#theorem) · [Finite resources](../science/04-finite-resources.md) · [One, two and many uses](../science/08-two-oscillators.md#one-use-two-uses-and-capacity) · [Fixed blocks](../science/09-fixed-blocks.md) · [Quantum records](../science/10-common-recovery.md) · [Prior work](../science/06-prior-work.md).

[Wilde]: https://assets.cambridge.org/97811071/76164/frontmatter/9781107176164_frontmatter.pdf

## Apply the final milestone

Explain why vacuum requires negative window starts. Next count the real coordinates of a trace-one Hermitian effect plus one score and determine what would change if a second independent score had to survive the compression.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)
