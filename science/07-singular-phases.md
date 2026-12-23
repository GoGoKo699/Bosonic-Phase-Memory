# Phase errors concentrated on sets of zero length

Choose infinitely many independent fair digits, each 0 or 2, in a ternary expansion and multiply the resulting number by a full turn. No individual angle has positive probability. Yet the possible phases form a Cantor set of zero angular length. Every fixed register fits in one oscillator with arbitrarily small error under this noise.

The memory can even handle such noise while keeping its best performance on a density mixed into the same law. The receiver gets no flag identifying which part occurred.

## One-use separation theorem

Keep the [one-oscillator task](01-model-and-question.md) and allow any known Borel phase law. Write its Lebesgue decomposition as

```math
\mu=s\nu+(1-s)f(\theta)\,d\theta .
```

Here $`\nu`$ is a probability measure carried by a set of zero angular length and $`f`$ is a probability density. Omit any term of zero weight. Singularity allows atoms, continuous singular measures, or both. Even the topological support can be the whole circle.

Write $`F_d(\mu)`$ for the entanglement fidelity supremum at fixed dimension $`d`$, with no photon cap. Then

```math
\boxed{F_d(\mu)=s+(1-s)F_d(f).}
```

Classical encoding records leave the supremum unchanged. The optimum worst-case reference fidelity equals this value and the infimum half-diamond error is its complement. Finite-support isometries approach all three optima. No simultaneous loss is included.

For an even unimodal density, substitute the [central-cell mass](02-exact-benchmark.md). A qubit exposed half the time to Cantor noise and half the time to uniform noise has optimal fidelity $`3/4`$. A general multimodal density still leaves a separate optimization for $`F_d(f)`$.

Linearity gives the upper bound immediately since fidelity on the singular component is at most one. For the reverse inequality we need one encoder for both parts. We store a phase probe in the positions of disjoint copies of a smaller code. Their internal coordinates retain the data.

## A reversible code in a finite interval

Start within an arbitrary tolerance of the density optimum. We can assume an isometry $`V`$ into levels $`0,\ldots,m-1`$ and a recovery $`\mathcal R`$. To see this even with a continuous classical record, proceed as follows.

1. Project the encoded state onto finitely many levels, replacing overflow by vacuum. On the maximally entangled test input the discarded probability tends to zero by normality. For discarded probability $`q`$ the trace-norm change is at most $`2\sqrt q+q`$ by gentle projection and replacement. The bound survives averaging branches by concavity. Rotation preserves the cutoff and processing contracts trace distance.
2. Recovery channels on this finite space form a compact set. Approximate them by a finite diamond-norm net, assigning each record measurably to a nearest member. Combine encoding operations with the same assigned recovery. This costs at most the mesh size in diamond norm.
3. Index the Kraus operators of the resulting instrument by $`r`$, with each index specifying its recovery. For a common output width $`b`$, use the isometry

```math
V|\psi\rangle=\sum_r |r\rangle K_r|\psi\rangle ,
\quad |r,j\rangle\mapsto |rb+j\rangle .
```

The oscillator itself stores the labels. Reading the block after rotation recovers the original instrument because the offset phase is common within each block. Alternatively, if the receiver undoes the rotation coherently, it can invert $`V`$ before reading any label. Correcting an angle alone cannot restore information an irreversible encoder has discarded.

## An irregular phase probe

Choose nonempty $`A\subseteq\{0,\ldots,N-1\}`$ with distinct starts separated by at least $`m`$. After $`V`$, encode

```math
|j\rangle\longmapsto
|A|^{-1/2}\sum_{k\in A}|k+j\rangle
\quad (0\le j\lt m).
```

The highest occupied level is at most $`N+m-2`$. After the interval split the disjoint blocks into start and internal coordinates. At each angle the start register is in the state

```math
y_\theta=|A|^{-1/2}\sum_{k\in A}e^{-ik\theta}|k\rangle .
```

The internal register contains exactly the rotated base code, including its correlations with a reference. The split uses fresh recovery workspace. Even starts alone would make the probes at zero and a half-turn identical. We use randomness to prove that a suitable deterministic set of starts exists.

### The phase subspace

Fix $`\epsilon\gt0`$ and by regularity take a compact null set $`K`$ with $`\nu(K)\ge1-\epsilon`$. Define

```math
x_\theta=N^{-1/2}\sum_{k=0}^{N-1}e^{-ik\theta}|k\rangle .
```

At the $`N`$ equally spaced grid angles these vectors form a Fourier basis. Project with $`P`$ onto grid vectors within $`R`$ grid spacings of $`K`$ in circular distance, for integer $`R\ge2`$. Its rank $`r`$ satisfies $`r/N\to0`$ at fixed $`K,R`$ because the grid cells lie in a shrinking neighborhood of a compact null set. Every number-basis diagonal entry of $`P`$ equals $`r/N`$.

Measuring $`x_\theta`$ on the grid gives probability at most $`1/(4u^2)`$ at distance $`u\gt0`$ spacings. Sum the geometric series and use $`\sin(\pi u/N)\ge 2u/N`$ for $`u\le N/2`$. Each unit distance band contains at most four points. The probability beyond $`R`$ spacings is at most $`1/(R-1)`$. For $`\theta\in K`$ this bounds $`\|(I-P)x_\theta\|^2`$.

### Recovering the probe

Take independent Bernoulli variables of parameter $`1/m`$, including the preceding $`m-1`$ positions to avoid an edge effect. Keep position $`k`$ if selected and none of its preceding $`m-1`$ positions is selected. The common inclusion probability $`a`$ is positive. Positions at distance at least $`m`$ are independent. For $`m=1`$ keep all positions. Define diagonal operators

```math
D_{kk}=\mathbf 1_{\{k\in A\}}/\sqrt a ,
\qquad Z=D^2-I .
```

The diagonal entries of $`Z`$ are centered with variance at most $`1/a`$. For every fixed vector $`v`$,

```math
\mathbb E\|PZv\|^2
\le \frac{(2m-1)r}{aN}\|v\|^2 .
```

Expand $`v^\dagger ZPZv`$. Only pairs at distance less than $`m`$ contribute. Each covariance is bounded by $`1/a`$, each projector entry by $`r/N`$, and the sum of $`|v_i v_j|`$ on each diagonal by $`\|v\|^2`$. The same covariance count gives variance at most $`(2m-1)/(aN)`$ for $`|A|/(aN)`$.

Write $`DP=W\sqrt{PD^2P}`$ using the partial polar factor zero on the kernel. Use $`W^\dagger`$ as a success Kraus operator on the probe and the complementary projection $`I-WW^\dagger`$ for fallback. Since $`|\sqrt t-1|\le|t-1|`$ for $`t\ge0`$, including the kernel,

```math
\|W^\dagger DPx_\theta-Px_\theta\|
\le\|PZPx_\theta\| .
```

The other two errors in comparing $`W^\dagger Dx_\theta`$ with $`x_\theta`$ are bounded by $`\|D(I-P)x_\theta\|`$ and $`\|(I-P)x_\theta\|`$. The expected square of the former equals the square of the latter. The expected squared error integrated over $`K`$ against $`\nu`$ is therefore at most

```math
\frac{3(2m-1)r}{aN}+\frac{6}{R-1}.
```

Choose a realization for which the sum of this integral and the squared relative size error is at most its expectation. Taking $`R`$ large and then $`N`$ sufficiently large ensures $`|A|\ge aN/2`$. Replacing $`Dx_\theta`$ by its normalized version $`y_\theta`$ adds at most the absolute relative size error in norm, uniformly in angle. The integrated norm error can thus be made arbitrarily small by Cauchy–Schwarz.

### Two outcomes of a single instrument

**Success.** Measure the resulting probe in the full Fourier grid, undo the estimated rotation on the internal register, then invert $`V`$, replacing any component outside its image by a fixed state. For vectors of norm at most one, the trace norm between their outer products is at most twice their vector distance. Thus replacing the subnormalized probe by $`x_\theta`$ incurs vanishing integrated error, including the probability of fallback on $`K`$. For the ideal probe the angle error is at most $`2\pi R/N`$ except with probability at most $`1/(R-1)`$. A residual rotation by $`\delta`$ differs from identity on the code interval by at most $`(m-1)|\delta|`$ in operator norm. This controls arbitrary references. The singular component outside $`K`$ costs at most $`\epsilon`$ in half-diamond distance.

**Fallback.** Apply $`\mathcal R`$ directly to the internal register. Under uniform angle the mean success probability is at most $`r/|A|`$ because the probe averages to the normalized projection on $`A`$ and $`WW^\dagger`$ has rank at most $`r`$. Under any density $`f`$, the probability is at most

```math
2\pi B\,r/|A|+\int_{f\gt B}f(\theta)\,d\theta .
```

Choose $`B`$ large and then $`N`$ sufficiently large. Hence the density component sees the original decoder except with arbitrarily small probability. Both outcomes deliver a state. Every trial counts.

First fix the base approximation and its finite width. Choose the compact set, the density truncation and the grid tolerance, then increase $`N`$. Sending all tolerances to zero proves the lower bound. This limiting argument gives no common photon budget for all singular laws.

Finally a uniformly random logical Weyl before encoding and its inverse after decoding twirl any logical channel to a Weyl mixture with identity weight equal to its entanglement fidelity. Orthogonality of the maximally entangled outputs and convexity give half-diamond error equal to the remaining weight. The identity contribution alone guarantees the claimed reference fidelity. The maximally entangled input supplies both converse bounds. The twirl label can itself be stored in an extra finite block index by the same isometric construction above, reading the index before the corresponding recovery. Thus the metric statements need no external record.

## Register size under a photon cutoff

What happens when the register grows? Suppose a phase law is Ahlfors regular of dimension $`0\le\alpha\le1`$. At every point of its support and every sufficiently small angular radius $`u`$ assume

```math
c u^\alpha\le\mu(B(\theta,u))\le C u^\alpha
```

for fixed positive constants. With allowed levels $`0,\ldots,N-1`$, let $`d_N`$ be the largest dimension at fixed half-diamond error at most $`0\lt\eta\lt1`$. Then

```math
d_N=\Theta_{\mu,\eta}(N^{1-\alpha}).
```

**Upper bound.** Add a uniform angular perturbation on $`[-\delta/N,\delta/N]`$ for $`0\lt\delta\lt1-\eta`$. The change in half-diamond distance is at most $`\delta`$ by the cutoff. The new density is bounded by a constant times $`N^{1-\alpha}`$: any intersecting interval lies in a ball of twice its radius centered on the support. The [uniform response bound](02-exact-benchmark.md) now gives

```math
1-\eta-\delta\le F_e^{\rm perturbed}
\le C_\delta N^{1-\alpha}/d_N .
```

**Lower bound.** Take $`\delta=\eta/2`$. A maximal $`\delta/N`$-separated subset of the support covers it and has size $`M=O_{\mu,\eta}(N^\alpha)`$, by packing disjoint half-radius balls. Move each phase to a nearest center, at cost at most $`\delta`$. For weights $`p_a`$ and centers $`\theta_a`$ the discrete channel has dilation

```math
|k\rangle\mapsto |k\rangle|e_k\rangle ,
\quad
|e_k\rangle=\sum_a\sqrt{p_a}e^{-ik\theta_a}|a\rangle .
```

Partition the number levels by a random permutation into full bins of size $`b`$ and a discarded remainder. Let $`\sigma_j`$ be the average of $`|e_k\rangle\langle e_k|`$ over bin $`j`$, and $`\sigma`$ the population average. Centering the projectors makes the expected inner product of two distinct samples equal to minus the population mean squared Hilbert–Schmidt norm of the centered samples divided by $`N-1`$. That mean is at most one. Thus

```math
\mathbb E\|\sigma_j-\sigma\|_1
\le\sqrt{M\,\mathbb E\|\sigma_j-\sigma\|_2^2}
\le\sqrt{M/b}.
```

Take $`b=\lceil64 M/\eta^4\rceil`$. By Markov's inequality some partition has at least half its full bins within trace norm $`\eta^2/4`$ of $`\sigma`$. For $`\alpha\lt1`$ this supplies order $`N^{1-\alpha}`$ good bins for large $`N`$. At $`\alpha=1`$ dimension one suffices for the lower bound.

Encode logical label $`j`$ into the uniform superposition on its good bin. After noise split off the disjoint bin label coherently. The remaining index and environment purify $`\sigma_j`$. By Uhlmann's theorem and the fidelity–trace distance inequality a unitary on the index, controlled by the label, aligns each purification within vector norm $`\eta/2`$ of the same purification of $`\sigma`$. Indeed the squared distance of optimally aligned purifications is at most the trace norm of the marginal difference. The index has dimension at least $`M`$. The label remains orthogonal across bins, so the largest vector error bounds the whole isometry error, even with a reference. Discard the index. Including the angular rounding costs at most $`\eta`$ in half-diamond distance.

For the fair ternary example the mass $`2^{-l}`$ of a level-$`l`$ interval of relative length $`3^{-l}`$ gives $`\alpha=\log 2/\log 3`$. A ball at that scale contains a finer interval and meets only a bounded number of intervals at the same level. The dimension law concerns one use with a hard cutoff. It gives neither a hardware-efficient encoder nor a uniform assertion about irregular measures or simultaneous loss.

[Scientific map](README.md) · [Checks](../verification/README.md) · [Prior work](06-prior-work.md)
