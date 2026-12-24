# Two oscillators under independent number dephasing

One oscillator can preserve a qubit at entanglement fidelity $`3/4`$ when a fair coin decides whether to erase every number coherence. More levels cannot improve that dimension. With two independent coins and a joint code, the largest register at the same fidelity grows as $`\sqrt{2N}`$ for $`N`$ levels per oscillator.

The distinction comes from the two events in which exactly one oscillator dephases. A decoder told which oscillator dephased could correct either event perfectly for a register of dimension $`N`$. Without that information the decoder has to preserve the data carried by both rows and columns of the number grid. A row and a column meet in a single cell. This puts a quantitative limit on how well one recovery can handle both families.

## Model and theorem

In the [general phase model](07-singular-phases.md), put half the probability mass at zero and spread the other half uniformly around the circle. Restrict each oscillator to number levels $`0,\ldots,N-1`$. Uniform phase averaging is complete dephasing $`\Delta`$ in this basis. On one oscillator the channel is

```math
\mathcal M_N=\tfrac12(\mathrm{id}+\Delta).
```

Use $`\mathcal M_N^{\otimes 2}`$ once. A deterministic joint encoder maps $`\mathbb C^d`$ to the two oscillators. A deterministic joint recovery maps them back to $`\mathbb C^d`$. Both are arbitrary completely positive trace-preserving maps. The receiver gets no noise flag or side channel. There is no intermediate control, preshared entanglement, quantum bypass or postselection.

Use the [entanglement fidelity](01-model-and-question.md#error-measures) $`F_e`$ on the maximally mixed logical input. It is the overlap with the original normalized maximally entangled state, with its reference untouched. Write $`F^\star_{N,d}`$ for the maximum over the two maps. The maximum exists by finite-dimensional compactness. Let $`d_N`$ be the largest $`d`$ with $`F^\star_{N,d}\ge 3/4`$.

**Theorem.** Along the full sequence of integer cutoffs,

```math
\boxed{d_N=\sqrt{2N}+O(1).}
```

In particular $`d_N/\sqrt N\to\sqrt2`$. For every fixed $`0\lt a\le b\lt\infty`$, uniformly when $`a\le d/\sqrt N\le b`$,

```math
\begin{aligned}
F^\star_{N,d}
&=\frac34+\frac1{4d}-\frac{d}{8N}\\
&\quad+O_{a,b}(N^{-1}).
\end{aligned}
```

The sign of the correction at $`d^2=2N`$ needs a separate argument. For every sufficiently large integer $`t`$ a code with $`N=2t^2`$ and $`d=2t`$ has fidelity strictly above $`3/4`$.

### What fixes the leading constant?

Write $`F_0,F_R,F_C,F_{RC}`$ for the same code evaluated with neither oscillator dephased, only the first, only the second, or both. Here the first number index specifies a row and the second a column. Put

```math
\delta=(1-F_R)+(1-F_C).
```

The fidelity is the mean of the four scores. Dephasing both oscillators breaks entanglement with the reference. Every product state has overlap at most $`1/d`$ with the maximally entangled target by Cauchy–Schwarz, and convexity gives the same bound for separable states. Thus $`F_{RC}\le1/d`$ and $`F_0\le1`$ give

```math
4F_e\le3+1/d-\delta.
```

Our codes attain both endpoint bounds. Near $`d\asymp\sqrt N`$ the best joint codes lose $`d/(2N)`$ to leading order across the two single-dephasing events. Equating this loss to $`1/d`$ explains the threshold.

## One recovery for rows and columns

First let $`N=dt`$. Partition the $`N\times N`$ number grid into $`d`$ colors. Require exactly $`t`$ cells of every color in every row and every column. Encode label $`k`$ as

```math
|\psi_k\rangle
=\frac1{\sqrt{Nt}}
\sum_{(i,j)\text{ of color }k}|i,j\rangle.
```

Disjoint supports make this an isometry. Let $`r_{ki}`$ and $`c_{kj}`$ be the normalized restrictions of $`\psi_k`$ to row $`i`$ and column $`j`$. Projecting onto a row or column gives its vector divided by $`\sqrt N`$. If $`A_k`$ is the zero-one incidence matrix of color $`k`$, put $`C_k=A_k/t`$. The Gram matrix of the rows followed by the columns is

```math
G_k=\begin{pmatrix}
I & C_k\\
C_k^\dagger & I
\end{pmatrix}.
```

Send each listed vector to $`|k\rangle`$ tensored with the corresponding column of the positive square root $`\sqrt{G_k}`$. The two lists have identical Gram matrices. This preserves all inner products and linear relations, even when $`G_k`$ is singular. Extend the map isometrically to the whole color subspace with the same logical factor $`|k\rangle`$, enlarging the common syndrome space as necessary. Take the orthogonal direct sum over colors and discard the syndrome. The map keeps superpositions of labels coherent until the syndrome is discarded.

For the unit all-ones vector $`u`$, both $`C_ku`$ and $`C_k^\dagger u`$ equal $`u`$. Thus the image of the encoded vector has syndrome

```math
\sqrt{G_k}\binom{u}{0}
=\frac1{\sqrt2}\binom{u}{u}.
```

This is independent of $`k`$, so $`F_0=1`$. Every individual cell returns its label exactly. Complete dephasing removes all cross-label coherence and gives $`F_{RC}=1/d`$.

For a logical channel with Kraus operators $`K_s`$,

```math
F_e=d^{-2}\sum_s|\mathrm{Tr}\,K_s|^2.
```

For a fixed row the vector of Kraus traces over syndrome coordinates is the sum of the corresponding root columns over colors divided by $`\sqrt N`$. The column case uses the second half of the root. In Frobenius norm this gives

```math
F_R+F_C
=\frac1N\left\|\frac1d\sum_k\sqrt{G_k}
\right\|_{\mathrm F}^2.
```

## A finite score from a table of shifts

Write $`i=tx+h`$ and $`j=ty+\ell`$, with $`x,y\in\mathbb Z_d`$ and $`0\le h,\ell\lt t`$. Take any table of shifts $`f(h,\ell)\in\mathbb Z_d`$ and assign the color

```math
k=x+y+f(h,\ell)\pmod d.
```

In a fixed row, each column slot $`\ell`$ gives exactly one $`y`$ for a specified color. The same counting works in a fixed column. For $`1\le p\lt d`$ let

```math
H_p(h,\ell)=\frac1t e^{2\pi i p f(h,\ell)/d}.
```

Write $`\lambda_{pa}`$ for the eigenvalues of $`H_pH_p^\dagger`$. They are nonnegative and sum to one for each $`p`$. Define

```math
L=\sum_{p=1}^{d-1}\sum_{a=1}^t
(1-\sqrt{1-\lambda_{pa}}).
```

**Exact score for this code and recovery.**

```math
\begin{aligned}
F_R=F_C&=1-\frac{L}{2N},\\
F_e&=\frac34+\frac{t-L}{4N}.
\end{aligned}
```

Thus $`L\le t`$ is necessary and sufficient for this construction to reach the target.

To prove the score, apply the Fourier character of frequency $`p`$ to the column label $`y`$. In row $`(x,h)`$ the allowed value is $`y=k-x-f(h,\ell)`$. The block of $`C_k`$ therefore sends frequency $`p`$ to $`-p`$ by $`\overline H_p`$ times $`e^{2\pi i pk/d}`$. The constant block is independent of $`k`$ and loses no norm on averaging.

For each other block choose singular vector bases independent of $`k`$. At a singular value $`s=\sqrt{\lambda_{pa}}`$ the resulting two-dimensional Gram block has eigenvalues $`1\pm s`$. Both diagonal entries of its positive root equal

```math
\frac{\sqrt{1+s}+\sqrt{1-s}}2.
```

The off-diagonal entries have opposite phases and average to zero over $`k`$. Each surviving diagonal square falls short of one by $`(1-\sqrt{1-s^2})/2`$. Summing the deficits on the two sides gives the claimed branch scores.

## Eight levels per oscillator

Take $`N=8,d=4,t=2`$. The carry $`\lfloor(h+\ell)/2\rfloor`$ equals $`h\ell`$ for binary slots. Color $`k`$ consists of the cells whose sum $`i+j`$ is $`2k`$ or $`2k+1`$ modulo eight.

Here the Fourier basis on all eight levels gives a closed form. In row $`i`$ of $`C_k`$ the two contributing columns are $`2k-i`$ and $`2k+1-i`$ modulo eight. A character of frequency $`m`$ is reflected to $`-m`$ and multiplied by

```math
e^{2\pi i(2k)m/8}\frac{1+e^{2\pi i m/8}}2.
```

The singular magnitude is $`|\cos(\pi m/8)|`$. The translation phase averages to zero except at $`m=0,4`$. At $`m=4`$ the magnitude vanishes. At $`m=0`$ the entire root block survives. The same diagonal-square calculation now gives

```math
\begin{aligned}
F_R=F_C
&=\frac12+\frac{1+\sum_{m=0}^7\sin(\pi m/8)}{16}\\
&=\frac12+\frac{1+\cot(\pi/16)}{16}.
\end{aligned}
```

The last sum follows from the finite geometric series. Averaging the four branches yields

```math
\begin{aligned}
F_e&=\frac9{16}+\frac{1+\cot(\pi/16)}{32}\\
&=0.750854359129\ldots
\end{aligned}
```

The margin is strict since $`\cot(\pi/16)=1+\sqrt2+\sqrt{4+2\sqrt2}\gt5`$.

A recovery that prioritizes rows illustrates how much the choice of isometry matters. Send the row and column lists to the respective block columns of

```math
\begin{pmatrix}
I&C_k\\
0&\sqrt{I-C_k^\dagger C_k}
\end{pmatrix}
```

with logical factor $`|k\rangle`$. This has the same Gram matrix. The column lower block is independent of $`k`$ since the incidence matrices differ by row translations. Its squared Frobenius norm is $`8-8/2=4`$. The mean upper column block has all entries $`1/8`$ and squared norm one. The scores in order are $`(1,1,5/8,1/4)`$, giving only $`23/32`$ overall.

### Comparing two fixed choices

For $`d=2t`$ and $`N=2t^2`$ compare the carry table $`\lfloor(h+\ell)/t\rfloor`$ with the product table $`h\ell\bmod d`$. Both use the positive-root recovery.

| $`N`$ | $`d`$ | Carry | Product |
|---:|---:|---:|---:|
| 8 | 4 | 0.750854359 | 0.750854359 |
| 18 | 6 | 0.745652905 | 0.751033979 |
| 32 | 8 | 0.744661548 | 0.750780955 |
| 72 | 12 | 0.744954582 | 0.750094192 |
| 288 | 24 | 0.746684003 | 0.749942556 |

Each entry is an achieved fidelity. A value below $`3/4`$ rules out that specific choice of table and decoder at that size. At $`N=288`$, grouping the shifts as described below gives a [stored table](../verification/two_uses/shifts-288.txt) with fidelity 0.750010373955. The [finite checks](../verification/README.md#two-independent-oscillators) compare all 24 Gram roots with the character formula.

## Achievability at every cutoff

Choose the $`t^2`$ shifts independently and uniformly in $`\mathbb Z_d`$. For each nonconstant character the entry phases have zero mean, including for composite $`d`$. In the expansion of $`\mathrm{Tr}[(H_pH_p^\dagger)^2]`$, a term with distinct rows and distinct columns averages to zero. The other $`2t^3-t^2`$ terms each contribute $`t^{-4}`$. Therefore

```math
\mathbb E\sum_a\lambda_{pa}^2
=\frac{2t-1}{t^2}.
```

For $`0\le u\le1`$ we have

```math
1-\sqrt{1-u}
=\frac u2+\frac{u^2}{2(1+\sqrt{1-u})^2}.
```

Consequently

```math
0\le\mathbb E L-\frac{d-1}2
\le\frac{(d-1)(2t-1)}{2t^2}.
```

Fix a table at or below the mean. There is no randomness shared between encoder and receiver in operation.

For any cutoff with $`d\le N`$, use $`t=\lfloor N/d\rfloor`$ and occupy only $`n=dt`$ levels per oscillator. Extend the decoder arbitrarily on unused levels. In the exact score replace $`N`$ by $`n`$. For $`d\asymp\sqrt N`$ we have $`n=N-O(\sqrt N)`$ and $`L\le d/2+O(1)`$. Thus

```math
\begin{aligned}
F^\star_{N,d}
&\ge\frac34+\frac1{4d}-\frac d{8N}\\
&\quad-O(N^{-1}).
\end{aligned}
```

The constants are uniform when $`d/\sqrt N`$ stays in the stated compact interval. For a direct dimension bound take $`d=2t-3`$ and $`N=t(2t-3)`$ with $`t\ge2`$. The mean bound gives $`\mathbb E L\le t`$. Padding between consecutive such cutoffs yields $`d_N\ge\sqrt{2N}-O(1)`$.

## Converse for arbitrary joint codes

The converse uses no color structure. Its central estimate is the following. For a code with single-dephasing loss $`\delta`$, some $`0\le e\le d\delta`$ satisfies

```math
d\le1+e+\sqrt{e(2N+c_e^2)},
```

where $`c_e=\sqrt d+1+\sqrt{Ne/d}`$. The coefficient $`2N`$ comes from the two families of orthogonal ranges. We need to control highly nonuniform row and column weights to keep the remaining term small.

### A mixed encoder and a single recovery

Let $`P_i=|i\rangle\langle i|\otimes I_N`$ and $`Q_j=I_N\otimes|j\rangle\langle j|`$. Choose a common recovery isometry $`V`$ into $`\mathbb C^d\otimes E`$, then trace out $`E`$. Write $`J_u v=v\otimes u`$. For a map $`T`$ from the logical space into this output, the Frobenius orthogonal projection onto the maps $`J_u`$ is $`J_{a(T)}`$, where

```math
a(T)=\frac1d\sum_{m=0}^{d-1}
(\langle m|\otimes I_E)T|m\rangle.
```

By the Kraus trace identity the contribution of $`T`$ to entanglement fidelity is $`\|a(T)\|^2`$.

For each nonzero Kraus operator $`K`$ of the encoder, set $`w=\|K\|_{\mathrm F}^2/d`$ and $`W=K/\sqrt w`$. The weights sum to one. For this $`W`$ decompose

```math
\begin{aligned}
A_i=VP_iW&=J_{a_i}+X_i,\\
B_j=VQ_jW&=J_{b_j}+Y_j
\end{aligned}
```

by the projection just defined. Put

```math
\begin{aligned}
x^2&=\sum_i\|X_i\|_{\mathrm F}^2,\\
y^2&=\sum_j\|Y_j\|_{\mathrm F}^2.
\end{aligned}
```

Each original family has total squared norm $`d`$. Orthogonality gives $`x^2=d(1-\sum_i\|a_i\|^2)`$ and the analogous equation for $`y`$. The weighted mean of $`e=x^2+y^2`$ is therefore $`d\delta`$. Fix a term at or below that mean. This averaging step only selects a matrix for the proof. The protocol never conditions on a Kraus outcome, and $`W`$ need not be isometric.

### The intersection and two orthogonality bounds

Let $`p_i=\|A_i\|_{\mathrm F}^2/d`$ and $`q_j=\|B_j\|_{\mathrm F}^2/d`$. Each list sums to one. Omit zero weights. The same $`V`$ occurs in both families, so

```math
\begin{aligned}
C_{ij}&=A_i^\dagger B_j\\
&=W^\dagger|ij\rangle\langle ij|W.
\end{aligned}
```

This is positive with rank at most one, even for a mixed encoder. Write $`t_{ij}=\mathrm{Tr}\,C_{ij}`$. Then

```math
H_j=B_j^\dagger B_j=\sum_i C_{ij},
\qquad \sum_{ij}t_{ij}=d.
```

Within each family the ranges are pairwise orthogonal. Let $`R_i`$ project onto the range of $`A_i`$. Cauchy–Schwarz gives

```math
\begin{aligned}
d^2|\langle u,a_i\rangle|^2
&=|\mathrm{Tr}(J_u^\dagger R_i A_i)|^2\\
&\le d p_i\|R_iJ_u\|_{\mathrm F}^2.
\end{aligned}
```

Divide by $`d^2p_i`$ and sum over $`i`$. The first bound is

```math
\sum_i a_i a_i^\dagger/p_i\preceq I_E.
```

For the second bound put $`\beta_j=b_j/\sqrt{q_j}`$, so $`\|\beta_j\|\le1`$. Orthogonality of $`Y_j`$ to the maps $`J_u`$ implies

```math
d\langle a_i,b_j\rangle
=t_{ij}-\mathrm{Tr}(X_i^\dagger B_j).
```

Divide by $`d\sqrt{q_j}`$ and sum absolute values over $`i`$. Write $`s_j=\sum_i|\langle a_i,\beta_j\rangle|`$. The first term in the bound on $`s_j`$ gives $`\sqrt{q_j}`$. Take the Euclidean norm over $`j`$. For the remaining term apply Cauchy–Schwarz over $`i`$ and Bessel's inequality for the Frobenius-orthonormal matrices $`B_j/\sqrt{dq_j}`$. This gives

```math
\left(\sum_j s_j^2\right)^{1/2}
\le1+\sqrt{N/d}\,x.
```

### Controlling nonuniform columns

Separate the part of $`Y_j`$ along $`\beta_j`$ by defining

```math
\begin{aligned}
Z_j&=J_{\beta_j}^\dagger Y_j,\\
L_j&=Y_j-J_{\beta_j} Z_j,\\
z^2&=\sum_j\|Z_j\|_{\mathrm F}^2.
\end{aligned}
```

Each $`Z_j`$ is traceless by the defining projection. Expanding the square gives

```math
\begin{aligned}
\|L_j\|_{\mathrm F}^2
&=\|Y_j\|_{\mathrm F}^2\\
&\quad-(2-\|\beta_j\|^2)\|Z_j\|_{\mathrm F}^2.
\end{aligned}
```

In particular $`\sum_j\|L_j\|_{\mathrm F}^2\le y^2-z^2`$. Expanding $`H_j`$ and using $`\|b_j\|^2\le q_j`$ gives

```math
\begin{aligned}
H_j-q_j I
&\preceq\sqrt{q_j}(Z_j+Z_j^\dagger)\\
&\quad+Y_j^\dagger Y_j.
\end{aligned}
```

For Hermitian $`M`$, the trace of its positive part is $`\mathrm{Tr}(M_+)=\max_{0\preceq D\preceq I}\mathrm{Tr}(DM)`$. For a traceless Hermitian matrix this is half its trace norm. The first summand on the right therefore contributes at most $`\sqrt{dq_j}\|Z_j\|_{\mathrm F}`$. Summing and applying Cauchy–Schwarz yields

```math
\sum_j\mathrm{Tr}[(H_j-q_jI)_+]
\le\sqrt d\,z+y^2.
```

### A traceless test for each cell

Define $`G_j=g_j(H_j)`$ by spectral calculus with

```math
g_j(\lambda)=\min(1,\sqrt{q_j/\lambda}),
\quad g_j(0)=1.
```

Then $`0\preceq G_j\preceq I`$ and $`\|B_jG_j\|_{\rm op}\le\sqrt{q_j}`$. Since $`g_j(\lambda)\ge(1+\lambda/q_j)^{-1}`$ and the mean eigenvalue of $`H_j`$ is $`q_j`$, Jensen's inequality gives $`\mathrm{Tr}\,G_j\ge d/2`$.

When $`t_{ij}\gt0`$ define

```math
\begin{aligned}
D_{ij}&=C_{ij}/t_{ij},\\
\alpha_{ij}
&=\frac{\mathrm{Tr}(D_{ij}G_j)}{\mathrm{Tr}\,G_j},\\
U_{ij}&=(D_{ij}-\alpha_{ij}I)G_j.
\end{aligned}
```

Use $`U_{ij}=0`$ on empty cells. Each nonempty $`D_{ij}`$ is a rank-one projector and $`0\le\alpha_{ij}\le2/d`$. Thus

```math
\begin{aligned}
&\|D_{ij}-\alpha_{ij}I\|_{\mathrm F}^2\\
&\quad=1-2\alpha_{ij}+d\alpha_{ij}^2\le1.
\end{aligned}
```

The tests are traceless. Their order of multiplication ensures both estimates

```math
\begin{aligned}
\|U_{ij}\|_{\mathrm F}&\le1,\\
\|B_j U_{ij}^\dagger\|_{\mathrm F}&\le\sqrt{q_j}.
\end{aligned}
```

The spectral factor matters. For example take $`d=N\ge3`$ and $`Wv=N^{-1/2}\sum_i|i\rangle\otimes v`$. Then $`H_j=|j\rangle\langle j|`$ and $`C_{ij}=H_j/N`$. With the unfiltered choice $`U_{ij}=H_j-I/d`$ one gets

```math
\sum_{ij}\|B_jU_{ij}^\dagger\|_{\mathrm F}^2
=Nd(1-1/d)^2\gt N.
```

Thus orthogonality alone would not give the needed sum bound.

### Pairing the tests with the intersections

Consider

```math
S=\sum_{ij}\mathrm{Tr}(U_{ij}^\dagger C_{ij}).
```

Each nonempty summand equals $`t_{ij}(1-\alpha_{ij})\mathrm{Tr}(D_{ij}G_j)`$. Since $`0\le\mathrm{Tr}(D_{ij}G_j)\le1`$,

```math
\begin{aligned}
d-S
&\le\sum_j\mathrm{Tr}[H_j(I-G_j)]\\
&\quad+\sum_j\frac{\mathrm{Tr}(H_jG_j)}
{\mathrm{Tr}\,G_j}\\
&\le\sqrt d\,z+y^2+1.
\end{aligned}
```

The first sum uses $`\lambda(1-g_j(\lambda))\le(\lambda-q_j)_+`$ and the positive-part bound. The second uses the fact that weighting eigenvalues by a decreasing function cannot raise their mean. Indeed $`(\lambda-\mu)(g_j(\lambda)-g_j(\mu))\le0`$ for every pair. Summing over pairs gives a weighted mean at most $`q_j`$.

Now expand the same intersections in the two errors,

```math
\begin{aligned}
C_{ij}&=X_i^\dagger B_j+\langle a_i,b_j\rangle I\\
&\quad+J_{a_i}^\dagger L_j\\
&\quad+\langle a_i,\beta_j\rangle Z_j.
\end{aligned}
```

The scalar term drops out. Orthogonal column ranges give

```math
\begin{aligned}
&\sum_i\left\|\sum_j B_jU_{ij}^\dagger\right\|_{\mathrm F}^2\\
&\quad=\sum_{ij}\|B_jU_{ij}^\dagger\|_{\mathrm F}^2\le N.
\end{aligned}
```

The first orthogonality bound implies that the matrix with columns $`a_i/\sqrt{p_i}`$ is a contraction. Applying it to the entries of the matrices $`\sqrt{p_i}U_{ij}`$ gives, for every $`j`$,

```math
\begin{aligned}
\left\|\sum_i J_{a_i}U_{ij}\right\|_{\mathrm F}^2
&\le\sum_i p_i\|U_{ij}\|_{\mathrm F}^2\\
&\le1.
\end{aligned}
```

For the last term, the sum over rows is bounded in absolute value by $`s_j\|Z_j\|_{\mathrm F}`$. The second orthogonality bound controls the Euclidean norm of the $`s_j`$. Cauchy–Schwarz on each of the three terms gives

```math
\begin{aligned}
S&\le\sqrt N\,x+\sqrt N\sqrt{y^2-z^2}\\
&\quad+(1+\sqrt{N/d}\,x)z.
\end{aligned}
```

Combine this with the bound on $`d-S`$. Use $`x^2+y^2=e`$ and $`x\le\sqrt e`$ to get

```math
\begin{aligned}
d&\le1+e+\sqrt{2N}\sqrt{e-z^2}+c_e z\\
&\le1+e+\sqrt{e(2N+c_e^2)}.
\end{aligned}
```

The last step is Cauchy–Schwarz on $`(\sqrt{e-z^2},z)`$. This proves the central estimate.

### Dimension and fidelity consequences

At the target fidelity $`e\le d\delta\le1`$. If $`d\ge\max(12,\sqrt{2N})`$, then

```math
c_e\le\sqrt d+1+\sqrt{N/d}\le2\sqrt d.
```

Hence $`(d-2)^2\le2N+4d`$. Including the case $`d\le\sqrt{2N}`$, we have for all feasible $`d\ge12`$

```math
d\le4+\sqrt{2N+12}.
```

Together with the constructions this proves the dimension law.

For the uniform expansion take an optimal code with $`a\le d/\sqrt N\le b`$. The achievable score and the four-branch bound imply $`\delta=O(N^{-1/2})`$, hence $`e=O(1)`$ and $`c_e^2=O(\sqrt N)`$. For large $`N`$ we may square the central estimate after subtracting $`1+e`$. It gives

```math
\begin{aligned}
d\delta\ge e
&\ge\frac{(d-1-e)^2}{2N+c_e^2}\\
&\ge\frac{d^2}{2N}-O(N^{-1/2}).
\end{aligned}
```

Dividing by $`d`$ and using $`4F_e\le3+1/d-\delta`$ proves the matching upper bound, uniformly in the stated interval.

## Reaching the threshold at N = 2t²

Set $`d=2t`$ and $`N=2t^2`$. The two explicit corrections in the fidelity expansion cancel. To decide which side of $`3/4`$ a code can reach, we reduce the fourth moment of the shift matrices by correlating nearby rows.

Partition the $`t`$ row slots into triples and at most one shorter final group. Write $`h=3b+a`$ with $`a\in\{0,1,2\}`$. Choose independent uniform $`g_{b\ell}\in\mathbb Z_{2t}`$ and set

```math
f(h,\ell)=g_{b\ell}+a\ell\pmod{2t}.
```

Rows in a group share a random shift at each column. Their slope differences ensure that the pairwise phase differences run through distinct residues as the column varies.

Write $`S_m=\sum_{p\ne0,r}\lambda_{pr}^m`$, with $`r`$ indexing eigenvalues. We will show

```math
\begin{aligned}
S_1&=2t-1,\\
\mathbb E S_2&=4-6/t+O(t^{-2}),\\
\mathbb E S_3&=10/t+O(t^{-2}),\\
\mathbb E S_4&=O(t^{-2}).
\end{aligned}
```

The first identity is the unit trace of each $`H_pH_p^\dagger`$. For the others put $`K^{(p)}=tH_pH_p^\dagger`$ and omit the superscript when the character is fixed. This matrix has unit diagonal and all entries have magnitude at most one.

**Pairs.** For distinct rows $`u,v`$ in the same group, $`K_{uv}^{(p)}`$ is the average over the $`t`$ columns of the character with slope difference $`\pm1`$ or $`\pm2`$. Even for difference two the $`t`$ residues are distinct modulo $`2t`$. Character orthogonality, subtracting the trivial character, gives

```math
\sum_{p\ne0}|K_{uv}^{(p)}|^2
=\frac{2t}{t}-1=1.
```

For distinct groups the expected sum is $`(2t-1)/t`$ by independence. There are $`b_0=2t+O(1)`$ ordered pairs of distinct rows in one group. Correcting the independent-shift calculation for these pairs gives

```math
\mathbb E S_2
=\frac{(2t-1)^2}{t^2}
-\frac{b_0(t-1)}{t^3}.
```

**Triples.** Sum $`K_{uv}K_{vw}K_{wu}`$ over ordered triples and nonconstant characters, then divide by $`t^3`$. Three classes account for the leading terms.

- Triples with all three rows equal contribute $`(2t-1)/t^2`$, with leading term $`2/t`$.
- Triples with exactly two equal rows and the third in another group contribute $`3(2t-1)[t(t-1)-b_0]/t^4`$, with leading term $`6/t`$.
- With three distinct groups, all three column indices must agree for the expectation to survive. This gives $`1/t^2`$ per triple and character. There are $`t^3+O(t^2)`$ such triples, giving another $`2/t`$ to leading order.

Among the remaining triples, $`O(t)`$ lie within one group. Each product has at least two off-diagonal factors. Cauchy–Schwarz and the pair sum above bound the sum of absolute values over characters by one. For two distinct rows $`u,v`$ in one group and a third outside, averaging over the outside group forces the two incident column indices to coincide. The product averages to $`|K_{uv}|^2/t`$. There are $`O(t^2)`$ such triples. After normalization the two remaining classes together give $`O(t^{-2})`$.

**Quadruples.** In the expansion of $`\mathrm{Tr}[(H_pH_p^\dagger)^4]`$ each term is a closed walk of eight steps, alternating row groups and columns. A group-column edge used just once makes the expectation zero because its shift is independent and the character is nonconstant. Any surviving walk therefore has at most four distinct edges and, by connectedness, at most five vertices. There are finitely many patterns of identifications and $`O(t^5)`$ vertex assignments with at most $`3^4`$ choices of slots within groups. Each term has magnitude $`t^{-8}`$. Summing over $`2t-1`$ characters gives $`\mathbb E S_4=O(t^{-2})`$.

### The sign of the correction

The Taylor coefficients of $`1-\sqrt{1-u}`$ are positive from degree one onward and sum to one by monotone convergence at $`u=1`$. Thus on $`[0,1]`$ the tail beyond degree three is bounded by $`u^4`$. Substitution gives

```math
\begin{aligned}
\mathbb E L
&=\tfrac12 S_1+\tfrac18\mathbb E S_2\\
&\quad+\tfrac1{16}\mathbb E S_3+O(\mathbb E S_4)\\
&=t-\frac1{8t}+O(t^{-2}).
\end{aligned}
```

For every sufficiently large $`t`$ the mean is strictly below $`t`$. A fixed table at or below the mean therefore gives $`F_e\gt3/4`$ for $`d=2t`$. Padding from $`t=\lfloor\sqrt{N/2}\rfloor`$ gives, for all sufficiently large $`N`$,

```math
d_N\ge2\lfloor\sqrt{N/2}\rfloor.
```

## One use, two uses and capacity

**One use.** The identity branch has fidelity at most one and the completely dephasing branch at most $`1/d`$. Encoding into $`d\le N`$ number levels attains both bounds, giving $`(1+1/d)/2`$. For every $`N\ge2`$ the largest dimension at fidelity $`3/4`$ is two. This is the finite-level instance of [one-use separation](07-singular-phases.md#one-use-separation-theorem).

**Two uses with flags.** If the receiver knew which coordinates dephased, one could take $`d=N`$ and encode $`k`$ uniformly on $`i+j=k\bmod N`$. With one dephasing, map a cell to its sum and the announced dephased coordinate. The latter is a syndrome independent of the label. With no dephasing the same map yields a uniform syndrome and perfect recovery. With both dephasings the sum still returns the classical label. The average is $`(3+1/N)/4`$. The common recovery requirement in the unflagged model is what forces the intersection bound.

**Many uses.** Keep the same hard cutoff and let $`Q_N`$ denote unassisted quantum capacity in qubits per use at vanishing block error. On these levels, averaging uniformly over the $`N`$ cyclic number phases implements $`\Delta`$ exactly. The phase probabilities of $`\mathcal M_N`$ are

```math
q_0=\frac{N+1}{2N},\qquad
q_m=\frac1{2N}\quad(1\le m\lt N).
```

The complementary state can be prepared by measuring number on the output, so the channel is degradable. Concavity of coherent information and Weyl covariance make the uniform input optimal. The phase-shifted maximally entangled states are orthogonal, so the [cyclic capacity formula, (P18)–(P19)](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity/blob/70793515f76fb7083f12ca0579505409fa6d8415/science/02-phase-quantization.md) gives

```math
\begin{aligned}
Q_N&=\log_2 N-H(q)\\
&=\frac{N+1}{2N}\log_2(N+1)-1.
\end{aligned}
```

Here $`H`$ is Shannon entropy in bits. Consequently

```math
\log_2 d_N=Q_N+\tfrac32+O(N^{-1/2}).
```

The left side counts the total register over two uses at fixed fidelity. Its rate per use is $`\tfrac12\log_2 d_N`$, whose ratio to $`Q_N`$ tends to $`1/2`$. The [companion capacity discussion](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity) treats the comparison from the coding-rate perspective.

### Scope and related work

The preceding [singular-phase construction](07-singular-phases.md) motivates encoding into disjoint bins. Here both marginal partitions of the number grid must work with the same recovery. For the relation between Gram square roots and recovery fidelity for fixed codes, see [Zheng, He, Lee and Jiang, Eq. (4)](https://arxiv.org/abs/2401.02022). For finite-resource qubit dephasing see [Tomamichel, Berta and Renes, Sec. V.B](https://arxiv.org/abs/1504.04617).

The estimates here concern two independent uses with a growing number of levels per use. They leave the exact integer optimum for general finite $`N`$ open. The existence arguments select deterministic tables but give no efficient synthesis guarantee. The score formula evaluates the specified recovery without assuming its optimality for a fixed table.

The [fixed-block theorem](09-fixed-blocks.md) explains the different scaling with three oscillators and quantifies the effect of an imperfect location record. The [common recovery argument](10-common-recovery.md) treats higher-rank intersections.

[Scientific map](README.md) · [Singular phases](07-singular-phases.md) · [Checks](../verification/README.md)
