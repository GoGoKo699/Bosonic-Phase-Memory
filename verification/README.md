# Reproducing the finite calculations

The general arguments are in the [exact benchmark](../science/02-exact-benchmark.md), [constructive achievability](../science/03-constructive-achievability.md), and [finite-resource proofs](../science/04-finite-resources.md). The scripts here check finite formulas and generate a theorem-derived comparison figure. They do not replace those proofs or optimize over all encoders numerically.

## Numerical checks

From the repository root, use Python 3.10 or later:

```sh
python3 verification/check_finite_resources.py
```

This script uses only the Python standard library. Its deterministic output is recorded in [check_finite_resources.expected.txt](check_finite_resources.expected.txt); the complete output was reproduced during preparation of this account.

| Check | What it tests |
|---|---|
| Resource moments and envelope normalization | The flat and sine constructions have the stated cutoff and photon-number moments. |
| Phase fidelity formulas | The finite Fourier expression agrees with the amplitude-polynomial autocorrelation formula. |
| Approximation estimates | Representative finite cases obey the stated flat and sine envelope bounds, including the sine circular moment. |
| Sharp mean-energy law | The cosine-density qubit case checks the finite sine-code gap and energy budget against the analytic formulas. |
| Radial polynomial inequality | Finite points obey the inequality used to control the no-loss Kraus contribution. |
| Joint loss and dephasing | The autocorrelation formula agrees with an independent double sum of the original logical Kraus traces. |
| Converse and small-loss coefficient | Computed finite fidelities obey the phase-only ceiling and approach the derived first-order loss slope. |
| Cutoff diamond-distance inequality | A deterministic grid checks the scalar inequality used in the reference-assisted hard-cutoff proof. |

The joint-noise table reports exact finite-protocol formulas evaluated in floating point for a four-dimensional register, wrapped-Gaussian phase variance $`0.16`$, and $`-\log\eta=10^{-4}`$. Its errors are half-diamond errors of the classically twirled protocols. The last column is a proved upper bound for those explicit codes. Increasing photon support eventually increases the joint error in these examples, illustrating the competition between phase resolution and photon loss.

The [cosine-density qubit example](../science/04-finite-resources.md#a-qubit-with-cosine-phase-noise) gives a finite formula for the sine code. The [mean-energy theorem](../science/04-finite-resources.md#sharp-mean-energy-law) establishes the scaling for arbitrary codes by proof.

## Rebuilding the noise-law figure

Install the plotting dependency, then run the generator from the repository root:

```sh
python3 -m pip install -r verification/plot_requirements.txt
python3 verification/plot_noise_comparison.py
```

The plotting environment uses Matplotlib 3.10.8. The generator writes [equal_ramsey_error.svg](../figures/equal_ramsey_error.svg) and its numerical data, [equal_ramsey_error.csv](../figures/equal_ramsey_error.csv). It fixes the SVG hash seed and omits timestamp metadata so the output is reproducible in the stated environment.

The figure compares the exact wrapped-Gaussian and wrapped-Cauchy benchmarks at the same adjacent-level Ramsey coherence, $`e^{-\chi}`$ with $`\chi=0.01`$, for logical dimensions $`2`$ through $`256`$. The values come from the formulas in [noise laws and architecture](../science/05-noise-laws-and-architecture.md); they are not measured data. The Gaussian calculation uses a convergent image sum, which avoids cancellation in very small tail probabilities.

The generated figure was visually inspected for legibility and clipping. The CSV records the full numerical values used in the plot.

## Singular phase checks

Run `python3 verification/check_singular_phases.py` from the repository root with the standard library. It compares physical rotations and the probe decision on two atoms, integrates the uniform component by exact Fourier quadrature, enumerates 512 input masks including the predecessor bit, and checks the bin decoder on four discrete phase laws. Finite complex sums use absolute tolerance $`2\times10^{-12}`$. The two-atom and uniform mixture has fidelity $`3/4`$. The tests exercise small finite instances of the [proof](../science/07-singular-phases.md). The limiting result uses compact approximation and covariance estimates.


## Two independent oscillators

The [two-use proof](../science/08-two-oscillators.md) treats independent, equally likely identity and complete number dephasing. From the repository root, with Python 3.10 or later and NumPy (tested with 2.3.5), run

```sh
cd verification/two_uses
OPENBLAS_NUM_THREADS=1 python3 verify.py
OPENBLAS_NUM_THREADS=1 python3 check_table.py
```

[The main check](two_uses/verify.py) uses [direct channel operations](two_uses/direct.py) and a separate [character calculation](two_uses/shifts.py). At 8, 18 and 32 levels it checks the encoder and the full recovery isometries, trace preservation and each branch score. For the eight-level example the balanced score is 0.750854359129. Prioritizing the rows gives 0.71875.

It also checks the inequalities for 120 normalized Kraus operators from 40 complex encoders, detects the failure of the unfiltered estimate and averages moments over small shift tables. The absolute tolerance is 1e-9. Run with Python assertions enabled.

[The second check](two_uses/check_table.py) compares 24 real Gram square roots of order 576 with the character calculation for the [stored shift table](two_uses/shifts-288.txt). At 288 levels and logical dimension 24, both give 0.750010373955 within 1e-10. The [recorded results](two_uses/verification.txt) cover the first command. The asymptotic claims rely on the proofs.

## Fixed blocks and records

Run `python3 verification/check_fixed_blocks.py` from the repository root with Python 3.10 or later, NumPy and assertions enabled. The [script](check_fixed_blocks.py) checks the [fixed-block code](../science/09-fixed-blocks.md) and the [pair bound](../science/10-common-recovery.md#comparing-two-patterns) on finite instances.

- Direct coset enumeration for 3, 6, 9, 12 and 24 levels reproduces the cyclic code counts and exact rational fidelities. At 24 levels the score is $`407/512`$ for dimension eight.
- A separate three-oscillator check uses four levels and the 16 Walsh words whose three indices sum to zero under bitwise XOR. Correct the XOR syndrome on the first reported affected oscillator, defaulting to the first oscillator. A translation is corrected if all other components vanish. Direct number-projector Kraus traces give exactly $`25/64`$ without a record, $`77/128`$ with a perfect one and $`17/32`$ with a record erased one third of the time.
- Two four-level oscillators encode four equal-index Walsh words. A joint recovery uses the syndrome to choose the flag measurement. For mixed flags with Bloch vectors of length 0.6 on the X and Y axes, the three nonzero syndromes use the normalized X minus Y direction, X and minus Y respectively. Each single-dephasing branch scores 0.753033008589. The spectral overlap is 0.7 and is unchanged by appending a maximally mixed register. For pure flags of absolute overlap $`c`$ the test uses the optimal binary measurement. Each branch loses $`3(1-\sqrt{1-c^2})/8`$ because only a nonzero translation needs correct location information. The floating-point checks use absolute tolerance $`2\times10^{-11}`$ including trace preservation.

These cases check particular encoders and recoveries. The scaling and optimization over arbitrary channels follow from the proofs.

## [A finite approximation for arbitrary phase densities](../science/extension.md)

Run `python3 verification/check_extension.py` from the repository root with Python 3.11 and numpy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## What if the Cantor digits are biased?

From the project root run `python3 verification/check_biased_cantor.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/biased-cantor.md) explains the finite example and its limits.
