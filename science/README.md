# Scientific account

The story begins with a resource question: whether the infinite number of levels in one oscillator can make an arbitrary logical register arbitrarily resistant to an unobserved phase rotation. For an even unimodal density the answer is an exact phase-cell probability. A singular law admits arbitrarily accurate storage at every fixed register dimension. Its derivation connects a universal entanglement constraint to the modular phase measured by an established number-phase code. A finite mean photon budget limits how quickly any code’s fidelity response can change at the edge of the phase cell. This gives a sharp resource law for approaching the unlimited-energy benchmark.

| Page | Scientific role |
|---|---|
| [1. Model and question](01-model-and-question.md) | Defines the memory interval, allowed operations, references, photon resources, and the two operational metrics. |
| [2. Exact benchmark](02-exact-benchmark.md) | Proves the universal converse, states the equality theorem, and identifies when the optimum is unattained. |
| [3. Constructive achievability](03-constructive-achievability.md) | Gives the finite-support encoder and gauge measurement, derives exact finite-code formulas, and proves convergence of the logical channel. |
| [4. Finite resources](04-finite-resources.md) | Proves the sharp mean-energy law, gives a worked qubit example, and derives photon-loss robustness bounds. |
| [5. Noise laws and architecture](05-noise-laws-and-architecture.md) | Evaluates Gaussian and Cauchy laws, explains register-size and time consequences, and compares equal Ramsey coherence. |
| [6. Prior work](06-prior-work.md) | Attributes the code, statistical framework, and existing phase-tail formulas; compares the operational statement with nearby results. |
| [7. Singular phases](07-singular-phases.md) | Separates arbitrary phase laws into two components and gives the dimension law under a hard cutoff. |
| [8. Two independent oscillators](08-two-oscillators.md) | Gives the sharp dimension law, its arbitrary-code converse and balanced partitions for two unflagged uses. |
| [9. Fixed blocks and records](09-fixed-blocks.md) | Classifies fixed fidelity targets, constructs syndrome codes and gives a finite three-oscillator example. |
| [10. Common recovery](10-common-recovery.md) | Bounds the loss for any joint decoder, including one with noncommuting quantum flags. |

## Proof dependencies

The exact optimum uses the upper bound in page 2 and the matching sequence in page 3. Page 2 requires only the operational model, the entanglement-breaking property of uniform phase averaging, the maximally entangled overlap bound for separable states, and a scalar concentration inequality. Page 3 supplies an explicit decoder and a finite-dimensional channel limit; it does not assume that an ideal infinite-energy code is a physical state.

Page 4 adds a mean-energy continuity bound to the page 2 response budget. With fixed register dimension and nonzero density slope at the phase-cell boundary, the transition region forces an inverse-square gap for every code. The cyclically twirled sine construction matches it while meeting the mean budget on every logical input. The chapter separately gives achievable joint-noise guarantees and a universal phase-only ceiling that also holds under loss.

Page 5 substitutes verified phase densities into the proved benchmark. The Gaussian weak-wrapping formula and limiting scalings are distinguished from exact wrapped probabilities. The comparison at equal Ramsey coherence keeps fixed dimension and fixed target error separate.

Page 8 uses the separable overlap bound from page 2 on the doubly dephased branch. A common recovery couples the two single-error branches through rank-one intersections. The exact cyclic formula in [Bosonic Phase-Noise Capacity](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity/blob/70793515f76fb7083f12ca0579505409fa6d8415/science/02-phase-quantization.md) supplies the long-block comparison.

Page 9 uses the Kraus rank of each dephasing branch and the pair bound on page 10. It also gives a direct counting argument for three unflagged uses. Page 10 extends the row and column method to higher-rank intersections. A flag discrimination estimate converts pairwise losses to a bound uniform in the record dimension.

The [reproduction guide](../verification/README.md) identifies the finite identities and numerical comparisons that are checked computationally. Those checks support the derivations at their tested parameters; the written arguments establish the general claims.

[Return to the repository](../README.md).

## [A finite approximation for arbitrary phase densities](extension.md)

A translated sine instrument and finite convex reduction bound the one-use entanglement-fidelity gain above N levels by order N⁻² for every fixed register and periodic phase density with integrable second derivative.

## [What if the Cantor digits are biased?](biased-cantor.md)

For biased independent ternary digits, the one-use oscillator register has a Gaussian second-order cutoff law in log energy with an explicit error-dependent quantile.
