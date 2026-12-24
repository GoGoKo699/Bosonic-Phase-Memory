# Memory at a fixed number of uses

Suppose each oscillator independently loses its number coherences with probability one half. How many logical states fit if the receiver must preserve entanglement with fidelity at least $`3/4`$? With $`N`$ levels per oscillator and no indication of the failures, the answer changes sharply over the first three uses.

| Oscillators | Largest logical dimension as the cutoff grows |
|---|---|
| One | $`2`$ for $`N\ge 2`$ |
| Two | $`\sqrt{2N}+O(1)`$ |
| Three | $`\Theta(N)`$ |

The [one- and two-use results](08-two-oscillators.md) give the first two rows, including the leading constant for two uses. Here we prove the third and a general rule. The distinction is whether the target fidelity **exactly equals** the probability of having at most a certain number of failures. At that boundary, even an imperfect record of the failed locations can change the power of $`N`$.

## Model and theorem

Use a fixed positive number $`m`$ of oscillators with levels $`0,\ldots,N-1`$ each. Draw a uniformly random subset $`S`$ of their indices. Apply complete number dephasing on $`S`$ and identity elsewhere, denoting this branch by $`\Delta_S`$. Without records this is the channel $`[(\mathrm{id}+\Delta)/2]^{\otimes m}`$.

Optionally, supply the decoder with a **flag** in a known state $`\rho_S`$. The branch then sends $`X`$ to $`\Delta_S(X)\otimes\rho_S`$. Conditional on the subset, the flag is independent of the input, all number outcomes and the phases. Identical flags give no record. Commuting flags describe a noisy classical report. The finite flag dimension and states may depend on $`N`$.

One deterministic joint encoder maps a $`d`$-dimensional register into the oscillators. One joint recovery acts on the outputs and any flag. Both maps are arbitrary quantum channels. The encoder receives no information about the draw. There is no intermediate operation, preshared entanglement, data bypass or postselection. The score is [entanglement fidelity](01-model-and-question.md#error-measures) on the maximally mixed register. Let $`d_*(\tau)`$ be the largest dimension with score at least $`\tau`$. All statements below take $`N`$ to infinity at fixed $`m`$.

Write $`B_{-1}=0`$ and

```math
B_r=\Pr(|S|\le r)=2^{-m}\sum_{j=0}^r\binom mj .
```

**Between consecutive thresholds**, for fixed $`B_{r-1}\lt\tau\lt B_r`$,

```math
d_*(\tau)=\Theta_{m,\tau}(N^{m-r}).
```

**At an interior threshold**, $`1\le r\lt m`$, set $`K=\binom mr`$. Let $`e_r`$ be the smallest probability of guessing the wrong subset from the flag alone in a test of the $`K`$ equally likely size-$`r`$ possibilities. Equivalently, over measurements with outcomes indexed by those subsets,

```math
e_r=1-\frac{1}{K}\max_{\{M_S\}}
\sum_{|S|=r}\mathrm{Tr}(M_S\rho_S).
```

The test defines a property of the records. The actual receiver does not learn the number of dephasings. Even allowing joint quantum processing of the flag and all oscillators,

```math
\boxed{\displaystyle
d_*(B_r)=\Theta_m\!\left(
\frac{N^{m-r}}{\sqrt{1+N e_r}}\right).}
```

The constants are uniform over flag ensembles. At $`B_0`$ direct storage in the full space guarantees the identity branch, giving order $`N^m`$. At $`B_m=1`$ only $`d=1`$ is feasible because complete dephasing of every oscillator breaks entanglement.

### Reading the threshold

With no record, $`e_r=1-1/K`$. Relative to any fixed target strictly between $`B_{r-1}`$ and $`B_r`$, reaching $`B_r`$ costs half a power of the cutoff. In three uses $`B_1=1/2`$ and $`B_2=7/8`$, so $`3/4`$ falls strictly between thresholds. In two uses it lands exactly at $`B_1`$.

Full order $`N^{m-r}`$ at the boundary requires and suffices that $`e_r=O(1/N)`$. If a perfect record is erased with probability $`p`$ independently of the subset, $`e_r=p(1-1/K)`$. For a deterministic classical report, even one collision between size-$`r`$ patterns gives $`e_r\ge1/K`$. The decoder needs distinct reports on that layer to keep the full order. Reports on other layers may reuse the same symbols.

For two pure flags for the single-dephasing branches of two oscillators, let $`c`$ be their absolute inner product. Diagonalizing the difference of their projectors gives $`e_1=(1-\sqrt{1-c^2})/2`$. Thus the full linear order survives up to overlap $`O(N^{-1/2})`$. This concerns a record of the dephased subset only. A record of the applied phase could allow its complete reversal.

## Why the threshold costs dimension

Write $`F_S`$ for the branch fidelity of one fixed code. The dephasing projectors for $`j=|S|`$ have rank $`N^{m-j}`$. Composing with encoding, flag preparation and decoding gives a Kraus list in which no matrix has larger rank. Apply $`|\mathrm{Tr}\,A|^2\le\mathrm{rank}(A)\|A\|_{\mathrm F}^2`$, which follows from Cauchy–Schwarz on the nonzero singular values, to that list and use trace preservation. This gives

```math
F_S\le\min(1,N^{m-j}/d).
```

With $`D=N^{m-r}`$, any score $`\tau\gt B_{r-1}`$ requires $`d\le D/(\tau-B_{r-1})`$. At $`\tau=B_r`$, the average loss on the first layers has to be paid for by the remaining ones. In particular

```math
\begin{aligned}
2^{-m}\sum_{|S|\le r}(1-F_S)
&\le 2^{-m}\sum_{|S|\gt r} F_S\\
&\le \frac{D}{Nd}.
\end{aligned}
```

The [common recovery bound](10-common-recovery.md) shows that for $`2D/N\le d\le 2^mD/K`$, the left side is at least $`c_m e_r d/D`$ for a positive constant depending only on $`m`$. It uses intersections of the projectors for two distinct size-$`r`$ patterns and allows the decoder to process their quantum flags coherently.

Combining the bounds gives $`Ne_r d^2=O_m(D^2)`$. Together with $`d=O_m(D)`$ this proves the claimed upper bound. Smaller dimensions $`d\lt2D/N`$ satisfy it directly.

## A code that spends the available fidelity

### Number dephasing as a random translation

Take $`q=2^b`$ with $`q\le N\lt2q`$, occupying only the first $`q`$ levels of each oscillator. In this subspace use Walsh states indexed by binary words,

```math
|\widehat x\rangle=q^{-1/2}
\sum_{z\in\{0,1\}^b}(-1)^{x\cdot z}|z\rangle .
```

Here $`z`$ is the binary expansion of a number label. A uniform binary phase mask $`(-1)^{u\cdot z}`$ destroys precisely the off-diagonal entries on averaging, by character orthogonality. It translates $`x`$ by $`u`$ under bitwise addition modulo two. Thus conditional on $`S`$ the translation is uniform on the subspace of words supported on $`S`$, **including zero**. The decoder sees no extra record of this translation.

Choose a power of two $`A`$ and use $`M=Aq^r\le q^m`$ possible syndromes. Let $`H`$ be a binary matrix of $`\log_2 M`$ rows and $`mb`$ columns. Encode a logical basis into distinct Walsh words in its kernel, extending linearly to superpositions. The kernel has at least $`d=q^m/M`$ words. A translation $`u`$ places every encoded word in the same syndrome sector $`Hu`$. Measure only that syndrome, undo one chosen translation in it and invert the encoding on its range. A complementary outcome can prepare a fixed state, completing a trace-preserving decoder also on unused levels.

Each correctly chosen translation restores the entire register. Other outcomes contribute nonnegative fidelity. The following random choice of $`H`$ proves the existence of one fixed code. Neither party uses shared randomness in operation.

### Targets between thresholds

Let the entries of $`H`$ be independent fair bits. Two different translations collide with probability $`1/M`$. There are at most $`C q^r`$ translations supported on at most $`r`$ blocks, with $`C=2^m`$. Give these translations priority for the syndrome representatives, breaking ties in a fixed order. For each such translation the expected failure probability is at most $`C/A`$ by a union bound. The expected score is at least $`B_r(1-C/A)`$. When $`r\lt m`$, a sufficiently large constant $`A`$ reaches any fixed target below $`B_r`$ for all sufficiently large cutoffs. When $`r=m`$, dimension one already gives the required order.

### Targets exactly at a threshold

Here the code must earn some fidelity on patterns of size $`r+1`$. Measure the flag with a measurement attaining the definition of $`e_r`$ and use its guess for every received block. The measurement outcome distribution depends only on $`S`$. Choose $`A`$ as the least power of two at least $`C_0\sqrt{1+qe_r}`$, with $`C_0`$ a large constant depending only on $`m`$.

Condition the choice of matrix on both of the following events.

1. $`H`$ is injective on each of the $`K`$ coordinate subspaces of $`r`$ blocks.
2. $`H`$ is surjective onto the syndrome space on one fixed subspace of $`r+1`$ blocks.

Failure of the first condition has probability at most $`K/A`$ by testing nonzero kernel vectors. For the second, each nonzero linear combination of rows vanishes on those blocks with probability $`q^{-(r+1)}`$. The union bound gives at most $`A/q`$. For large enough $`C_0`$ and then large enough $`q`$ the two conditions hold together with probability at least one half, uniformly in the flags. Any individual collision bound therefore increases by at most a factor of two after conditioning.

For each flag guess, fill the syndrome table in this order. Keep the first representative assigned to each syndrome.

1. Translations on at most $`r-1`$ blocks.
2. Translations supported on the guessed size-$`r`$ subset.
3. All remaining translations supported on at most $`r`$ blocks.
4. For each vacant syndrome, one preimage from the fixed $`(r+1)`$-block subspace.

For a smaller pattern, only collisions within the first group matter. For a correctly guessed size-$`r`$ pattern, injectivity rules out collisions within the guessed subspace. A failure can still be caused by a different first-group translation. Thus in both cases the expected failure probability is at most $`2C/(qA)`$. For a wrongly guessed size-$`r`$ pattern it is at most $`2C/A`$. The total expected loss from all patterns of size at most $`r`$, including their prior probabilities, is bounded above by

```math
\frac{2C(1+qe_r)}{qA}.
```

At least $`M-Cq^r`$ syndromes remain at step 4. On the fixed size-$`r+1`$ pattern, all $`q^{r+1}`$ translations are equally likely, independently of the guess. Including the probability of that pattern, the gain is at least

```math
2^{-m}\frac{A-C}{q}.
```

Take $`C_0\ge4C`$. Then $`A-C\ge A/2`$ and $`A^2\ge 4C^2(1+qe_r)`$, so the gain covers the loss. Some fixed matrix reaches the threshold. Its logical dimension $`q^{m-r}/A`$ has the required order, since $`q\gt N/2`$.

## An explicit three-oscillator code

At fidelity $`3/4`$ the unflagged three-use problem admits the finite bounds, for $`N\ge 3`$,

```math
\left\lfloor\frac N3\right\rfloor
\le d_*(3/4)\le
\frac{N+1}{2-3/N+1/N^2}.
```

For the lower bound take $`d=\lfloor N/3\rfloor`$ and $`q=3d`$. Here use the cyclic Fourier basis on $`q`$ levels. Independent dephasings are again uniform translations in the affected coordinates, now modulo $`q`$. Encode in the span of words $`(a,a,a)`$ with $`a`$ a multiple of three. Measure the coset of this subgroup and undo a translation in the coset with the fewest nonzero coordinates. A wrong choice leaves a nonzero translation of the logical labels with trace zero.

An individual translation with $`w`$ nonzero coordinates has probability $`(q+1)^{3-w}/(2q)^3`$. The numbers of cosets with minimum weight zero, one, two and three are respectively

```math
1,\quad 3(q-1),\quad
\frac{19q^2}{9}-3q+2,\quad
\frac{8q^2}{9}.
```

Indeed, two distinct translations of weight at most one cannot differ by a nonzero codeword. A coset has minimum weight three precisely when all entries have nonzero residue modulo three. There are $`(2d)^3/d`$ such cosets. Subtracting from the total of $`q^3/d=3q^2`$ gives the remaining count. Multiplying each count by the probability of its chosen translation gives

```math
F_e=\frac{55}{72}+\frac{3}{4q}-\frac{1}{8q^2}
\gt\frac34 .
```

For the upper bound use the cyclic Fourier basis on all $`N`$ levels. Let $`f(u)`$ be the entanglement fidelity of any fixed encoder and decoder when the error is translation $`u`$. Averaging uniformly over all $`N^3`$ translations completely dephases all three oscillators, so $`\sum_u f(u)\le N^3/d`$. Write $`w(u)`$ for the number of nonzero coordinates. Then

```math
8F_e=N^{-3}\sum_u(N+1)^{3-w(u)}f(u).
```

Allocate weight $`N+1`$ to every translation using the uniform bound. Only translations with $`w(u)`$ equal to zero or one can have excess coefficients. Bound each of their fidelities by one. This gives

```math
\begin{aligned}
8F_e
&\le \frac{N+1}{d}
+\frac{(N+1)^3-(N+1)}{N^3}\\
&\quad +\frac{3(N-1)((N+1)^2-(N+1))}{N^3}\\
&=\frac{N+1}{d}+4+\frac3N-\frac1{N^2}.
\end{aligned}
```

Requiring $`8F_e\ge6`$ proves the upper bound. This last argument specifically needs a decoder without a record of the dephasing pattern.

## What the code uses

The code uses the given oscillators, a measurement on the supplied flag if present, a binary syndrome measurement and classical tables of representatives. The extra factor $`A`$ in the syndrome count directly reduces the dimension stored. The proof gives no efficient table search, compilation bound, exact leading coefficient for three or more uses, or uniform estimate as the number of oscillators grows. It isolates a regime distinct from [capacity at fixed cutoff](08-two-oscillators.md#one-use-two-uses-and-capacity).

[Common recovery proof](10-common-recovery.md) · [Prior work](06-prior-work.md#fixed-blocks-and-records) · [Finite checks](../verification/README.md#fixed-blocks-and-records) · [Science map](README.md)
