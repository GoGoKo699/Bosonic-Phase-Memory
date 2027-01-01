# What if the Cantor digits are biased?

**For biased independent ternary digits, the one-use oscillator register has a Gaussian second-order cutoff law in log energy with an explicit error-dependent quantile.**

Use one oscillator with N = 3^m number levels and a single random phase rotation. In units of one turn the phase has independent ternary digits taking values zero and two with probabilities 1−p and p. Fix 0 < p < 1 with p ≠ 1/2. There is no indication of the chosen phase. Write dₘ for the largest logical dimension with half-diamond error at most η, for fixed 0 < η < 1, using deterministic encoding and recovery. Use natural logarithms and let Φ be the standard normal distribution function. Define

> H = −p ln p − (1−p) ln(1−p),  
> V = p(1−p) [ln((1−p)/p)]², z = Φ⁻¹(1−η).

Then

> ln dₘ = m(ln 3 − H) − √(mV) z + O(log m).

The same expansion holds at entanglement fidelity at least 1−η. Counting the support alone would give ln 2 in place of H and miss both the rate change and the correction. The [regular-support theorem](07-singular-phases.md) covers fair digits. For biased digits, equal-length cylinder intervals can have exponentially different probabilities.

## The amount of phase space to protect

Let I be minus the log probability of the observed length-m prefix. This is a sum of m independent bounded information variables, each of mean H and variance V. For

> L± = mH + √(mV) z ± ln m,

the probability of I ≤ L₊ exceeds 1−η by at least c ln(m)/√m for all sufficiently large m. The probability of I ≤ L₋ falls short by the same order. This follows by the classical Berry–Esseen bound of order m^(−1/2) and the positive normal density at z. The slack accommodates the lattice of possible information values. Constants here may depend on p and η.

## Upper bound by spreading the rare prefixes

A code meeting either guarantee has entanglement fidelity at least 1−η. Charge the full mass of prefixes with I ≤ L₋ as successful. For the remaining subprobability distribution add a uniformly random perturbation on [−1/(mN),1/(mN)] in radians. The rotation changes by at most 1/m in operator norm on the cutoff space, so the fidelity changes by at most 1/m. Every interval of this width meets at most a constant number of level-m cylinders, including across the circle boundary. Each retained cylinder has mass below exp(−L₋). Thus the smoothed subprobability density is at most C mN exp(−L₋) relative to uniform measure.

A uniform phase completely dephases the oscillator, hence the decoded channel is entanglement breaking and has fidelity at most 1/d for dimension d. The same bound allows a retained classical label. By linearity and nonnegativity,

> 1−η ≤ Pr(I ≤ L₋) + 1/m + C mN exp(−L₋)/d.

Rearrangement gives the claimed upper expansion.

## Construct a code for the frequent prefixes

Keep the prefixes with I ≤ L₊. There are at most exp(L₊) of them. Condition the law on those prefixes for the design, dividing each interval of angular width 2π/N into at most C m pieces. Round each piece to one angle, with half-diamond cost at most 1/m. The discrete law has at most M = C m exp(L₊) atoms.

Apply the [random bin construction](07-singular-phases.md#register-size-under-a-photon-cutoff) to this finite distribution with bin size ⌈64M m⁴⌉. The complement states averaged within bins have expected trace distance in trace norm at most √(M/bin size) from their common mean. Some partition therefore keeps at least half the full bins within 1/(4m²) in trace norm. Uniform number superpositions on the good bins and controlled purification alignment give half-diamond error at most 1/m on the discrete law. The log of the retained dimension is at least ln N − L₊ − O(log m), since H < ln 3.

Use that fixed code for every phase without observing the prefix. The discarded probability costs at most its mass in half-diamond error. The 2/m construction and rounding cost fits inside the probability slack. This proves the lower expansion for both metrics. There is no assumption that the recovered label or the phase itself is measured.

## A reproducible check

Enumerate all eight-digit prefixes with probability one quarter for a two. Compute their weighted information variance and how many most likely prefixes cover 90% of the mass. Run `python3 verification/check_biased_cantor.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_biased_cantor.py)
