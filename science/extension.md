# A finite approximation for arbitrary phase densities

A direct photon cutoff can discard the whole code if its occupied levels are high enough. Here we first divide **every** code into short, overlapping intervals. The price is a slight smoothing of the phase density. We then show why only finitely many of the resulting intervals need to be kept, regardless of where the code started.

## The cutoff theorem

Use the [one-oscillator model](01-model-and-question.md) with logical dimension $`d`$ and random rotation $`e^{-i\theta\hat n}`$ of density $`p`$ relative to ordinary angle measure on the circle. Write $`F_d(p)`$ for the unrestricted supremum of entanglement fidelity on half a maximally entangled state. Classical encoding records may be allowed in this supremum. Let $`F_{d,N}(p)`$ be the maximum with levels $`0,\ldots,N-1`$, a deterministic encoding channel and a deterministic recovery, with no record bypassing the noise. The maximum exists by compactness of finite-dimensional channel Choi matrices.

For $`N\ge d^2+1`$, put $`L=\lfloor N/(d^2+1)\rfloor`$. Define

```math
w_j=\sqrt{\frac{2}{L+1}}\sin\frac{\pi(j+1)}{L+1}
\quad(0\le j\lt L),\qquad
K_L(t)=\frac1{2\pi}\left|\sum_{j=0}^{L-1}w_j e^{ijt}\right|^2,
```

setting $`w_j=0`$ elsewhere. With convolution against ordinary angle measure,

```math
\boxed{0\le F_d(p)-F_{d,N}(p)\le
\frac12\|p-p*K_L\|_1.}
```

The right side tends to zero for every integrable density. If the periodic second weak derivative is integrable, a simpler upper bound is

```math
\frac{\pi^2}{8}\|p''\|_1
\left(1-\cos\frac{\pi}{L+1}\right)
\ \le\ \frac{\pi^4\|p''\|_1}{16(L+1)^2}.
```

There is no symmetry or peak-count assumption. The inverse-square order cannot be improved for all smooth densities at fixed $`d\ge2`$. Indeed the [mean-energy converse](04-finite-resources.md#sharp-mean-energy-law) applies to smooth unimodal examples with nonzero cell-edge slope, and a cutoff bounds the mean by $`N-1`$.

## Step 1. Localize without losing the lower boundary

Take a near-optimal isometry $`V`$ into finitely many levels with recovery $`\mathcal R`$. Such codes suffice even for the unrestricted supremum by [the finite-interval reduction](07-singular-phases.md#a-reversible-code-in-a-finite-interval). That reduction first replaces the vanishing tail of a particular code, then approximates its conditional recoveries by a finite net and stores the Kraus index coherently. The provisional interval may be arbitrarily large.

Use diagonal operators $`A_s|n\rangle=w_{n-s}|n\rangle`$ for **all integers** $`s`$. They obey $`\sum_s A_s^\dagger A_s=I`$ since for each fixed number the full squared envelope sums to one. Negative starts are essential. With nonnegative starts alone, vacuum survives with probability only $`w_0^2`$.

Ignoring the window index multiplies matrix element $`(n,m)`$ by

```math
\sum_s w_{n-s}w_{m-s}
=\int_{-\pi}^{\pi}e^{-i(n-m)t}K_L(t)\,dt .
```

This is independent of absolute level, including at vacuum. Thus inserting the instrument after encoding and forgetting its result replaces $`p`$ by $`p*K_L`$. The fidelity response of a fixed code at each angle lies in $`[0,1]`$. Integrating it against the two densities costs at most half their $`L^1`$ distance.

Now keep the index temporarily. On branch $`s`$, translate each surviving number $`n`$ to $`j=n-s`$ in a common $`L`$-level space. Write $`B_s`$ for the translated $`A_sV`$. The difference in rotation is a scalar phase, which disappears in the branch density matrix. The recovery $`\mathcal R_s`$ first translates back and then applies $`\mathcal R`$. For negative starts, positions with $`s+j\lt0`$ are unused. Project onto the valid subspace and send any invalid input to a fixed state to obtain a trace-preserving extension. The effects sum to $`\sum_s B_s^\dagger B_s=I_d`$.

## Step 2. Keep only the effect and the score

For a nonzero branch set $`t_s=\mathrm{Tr}(B_s^\dagger B_s)`$ and $`C_s=B_s/\sqrt{t_s}`$. Let $`g(C,\mathcal D)`$ be the overlap with the normalized maximally entangled test vector after applying $`C`$ to one half, rotating according to $`p`$ and decoding by $`\mathcal D`$. Use the subnormalized output directly. In particular $`g(B_s,\mathcal R_s)=t_s g(C_s,\mathcal R_s)`$.

Consider the compact set of pairs

```math
(C^\dagger C,\ g(C,\mathcal D)),\qquad
C:\mathbb C^d\to\mathbb C^L,\quad
\mathrm{Tr}(C^\dagger C)=1,
```

with $`\mathcal D`$ any channel back to the register. Compactness follows from the unit sphere of matrices, compact recovery channels and continuity. Trace-one Hermitian effects have real affine dimension $`d^2-1`$, so including the scalar score costs at most $`d^2`$ dimensions. The convex average with weights $`t_s/d`$ is $`(I_d/d,F_{\rm smooth}/d)`$, where $`F_{\rm smooth}`$ is the score after inserting the windows.

Carathéodory's theorem gives the same pair with at most $`d^2+1`$ terms. Explicitly, when there are more, an affine dependence permits sliding weights while preserving the average until one weight vanishes. Iterate. For the resulting weights $`a_i`$ and matrices $`C_i`$, set $`D_i=\sqrt{d a_i}\,C_i`$. The first coordinate gives $`\sum_i D_i^\dagger D_i=I_d`$, the second preserves the entire score.

Use the isometry $`|\psi\rangle\mapsto\sum_i |i\rangle D_i|\psi\rangle`$, identifying $`|i,j\rangle`$ with number $`iL+j`$ starting at $`i=0`$. The receiver measures the interval and applies that recovery. Rotations preserve the intervals, and their common phases cancel separately. All information travels through the oscillator in at most $`(d^2+1)L`$ levels. Letting the original optimization tolerance tend to zero proves the first bound.

## Step 3. Control smoothing

The even probability kernel has first cosine moment $`\sum_j w_jw_{j+1}=\cos(\pi/(L+1))`$ by the sine recurrence with zero boundary values. Its mass outside every fixed neighborhood of zero tends to zero by integrating $`1-\cos t`$. Continuity of translations in $`L^1`$ now gives convergence for all densities.

For the smoother class, integrating the second derivative twice gives

```math
\|p(\cdot+t)+p(\cdot-t)-2p\|_1\le t^2\|p''\|_1 .
```

Average this second difference against the even kernel. The factor one half from symmetrizing and one half from total variation give $`\|p''\|_1\int t^2K_L(t)\,dt/4`$. On the principal circle $`t^2\le(\pi^2/2)(1-\cos t)`$, proving the formula.

## What can be certified?

The finite channel needs only the Fourier coefficients through order $`N-1`$. Given certified approximations to these and a bound on $`\|p''\|_1`$, one can enclose the unrestricted value to any prescribed tolerance. Choose the cutoff from the theorem, then optimize the finite bilinear Choi objective globally. For example, express the positivity and partial-trace constraints as real polynomial conditions and use real quantifier elimination with rational coefficient intervals, refining the Fourier intervals as needed. Uniform continuity on the compact domain makes the added uncertainty vanish. This is a computability statement. Alternating encoder and decoder optimizations alone give no global upper certificate.

The [Berry–Wiseman sine envelope](https://arxiv.org/abs/quant-ph/0009117) enters here as a translated instrument on arbitrary codes. [Lami and Wilde](https://arxiv.org/abs/2205.05736) study asymptotic communication rates. The present approximation concerns one exposure and only entanglement fidelity. Preserving one score in Step 2 need not preserve the logical channel. Loss, a reference-fidelity guarantee for the compressed code, and a universal rate for singular laws are outside the theorem.

Run `python3 verification/check_extension.py` with NumPy. It compares the window sum against a Fourier calculation, drops negative offsets as a failure test, and reduces a random instrument while checking its complete effect and its score.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check_extension.py)
