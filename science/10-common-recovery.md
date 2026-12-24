# What a common recovery must lose

The [fixed-block theorem](09-fixed-blocks.md#model-and-theorem) allows a decoder to process a quantum flag jointly with the oscillators. Why should the difficulty of guessing the dephasing pattern from the flag **alone** limit such a decoder?

Two possible dephasings leave overlapping spaces of number states. Perfectly preserving a register would require the overlap maps on that register to be scalar multiples of its identity. Their rank can be much smaller than the register dimension. The argument below quantifies the resulting loss and keeps the dependence on the flag even when each flag state has high rank.

## Comparing two patterns

Fix two distinct size-$`r`$ subsets $`S,T`$. Write $`\ell=|S\cap T|`$ and

```math
\begin{aligned}
L&=N^{r-\ell}, & R&=N^{m-2r+\ell},\\
D&=LR=N^{m-r}, & R&\le D/N .
\end{aligned}
```

After fixing the common number outcomes there are $`L`$ possibilities on either differing set. Fixing outcomes on both leaves a space of dimension $`R`$.

Write the spectral decompositions of the two flag states on their positive supports as $`\rho_S=\sum_a p_a|u_a\rangle\langle u_a|`$ and $`\rho_T=\sum_b q_b|v_b\rangle\langle v_b|`$. Define

```math
\begin{aligned}
h_{ab}&=\langle u_a|v_b\rangle,\qquad
w_{ab}=\min(p_a,q_b),\\
\Omega_{ST}&=\sum_{a,b} w_{ab}|h_{ab}|^2 .
\end{aligned}
```

This quantity is the sum of pointwise minima of the two Nussbaum–Szkoła distributions. For classical flags it is the common probability mass. For pure flags it is their squared overlap. Identical states give one, orthogonal supports give zero.

**Pair bound.** Let $`F_S,F_T`$ be the two branch scores of any single encoder and recovery. Then

```math
(1-F_S)+(1-F_T)
\ \ge\
\frac{\Omega_{ST}\,(d-R)_+^2}
{d(2D+2\sqrt{Dd}+d)} .
```

Here $`x_+=\max(x,0)`$. The two-use argument [for rows and columns](08-two-oscillators.md#converse-for-arbitrary-joint-codes) resolves the sharp constant for its unflagged case. The pair bound treats general ranks and flag states. It is enough to recover the scaling uniformly.

## From two patterns to all records

For $`K=\binom mr`$ equiprobable size-$`r`$ patterns, the [Cheng–Liu discrimination bound](https://arxiv.org/abs/2606.06246) (Theorem 3.1, also Eq. (5)) gives

```math
e_r\le\frac4K\sum_{\{S,T\}}\Omega_{ST},
```

where the sum counts each unordered pair once. The factor $`1/K`$ comes from the common prior multiplying both distributions in each binary test. A [direct proof with a larger constant](#a-direct-discrimination-estimate) below suffices as well.

In the range $`2D/N\le d\le 2^mD/K`$, we have $`d-R\ge d/2`$ and $`2D+2\sqrt{Dd}+d\le C_mD`$ with $`C_m`$ depending only on $`m`$. Sum the pair bound. Each pattern occurs $`K-1`$ times. It follows that for some $`c_m\gt0`$,

```math
2^{-m}\sum_{|S|=r}(1-F_S)
\ge c_m e_r\,d/D .
```

This is the [loss estimate needed at the threshold](09-fixed-blocks.md#why-the-threshold-costs-dimension). In particular the receiver in this converse has never been required to measure the flag before decoding.

## Proof of the pair bound

Assume $`d\gt R`$. Use the Frobenius inner product $`\langle A,B\rangle=\mathrm{Tr}(A^\dagger B)`$ for matrices. Let $`V`$ be one isometry for the recovery from the oscillators and flag to the logical output and an environment $`E`$. Write $`J_z`$ for the map $`v\mapsto v\otimes z`$.

### A common encoder component

Compose each encoder Kraus operator with each number projector on $`S\cap T`$. Give a nonzero resulting matrix $`K_0`$ weight $`\|K_0\|_{\mathrm F}^2/d`$ and divide it by the square root of that weight to obtain $`W`$. The weights sum to one. In particular $`\|W\|_{\mathrm F}^2=d`$ even if $`W`$ is far from isometric. This decomposition is for the proof alone.

Let $`P_i,Q_j`$ project onto the number outcomes of $`S\setminus T`$ and $`T\setminus S`$ respectively. For one such $`W`$ put

```math
\begin{aligned}
A_{ia}&=V(P_i W\otimes u_a)=J_{\alpha_{ia}}+X_{ia},\\
B_{jb}&=V(Q_j W\otimes v_b)=J_{\beta_{jb}}+Y_{jb}.
\end{aligned}
```

The tensor products denote maps that append the indicated flag vector. Each $`J`$ term is the orthogonal projection onto the space of maps of that form. For example $`\alpha_{ia}`$ is the sum of the logical diagonal entries of $`A_{ia}`$ divided by $`d`$, with environment coordinates retained. Set

```math
\begin{aligned}
x_a^2&=\sum_i\|X_{ia}\|_{\mathrm F}^2,
& x^2&=\sum_a p_a x_a^2,\\
y_b^2&=\sum_j\|Y_{jb}\|_{\mathrm F}^2,
& y^2&=\sum_b q_b y_b^2 .
\end{aligned}
```

For each $`a`$, the total squared norm over $`i`$ is $`d`$, and $`\|J_{\alpha_{ia}}\|_{\mathrm F}^2=d\|\alpha_{ia}\|^2`$. By the [Kraus trace identity](../learning/anchor.md#what-the-fidelity-test-measures), averaging $`\sum_{i,a}p_a\|\alpha_{ia}\|^2`$ over the components gives $`F_S`$. The same argument gives $`F_T`$. Thus some common component satisfies

```math
x^2+y^2\le d[(1-F_S)+(1-F_T)].
```

Fix it. All $`A_{ia}`$ have mutually orthogonal ranges across distinct pairs $`(i,a)`$ and likewise for the $`B_{jb}`$. Across the two families the isometry instead gives

```math
\begin{aligned}
A_{ia}^\dagger B_{jb}&=h_{ab} C_{ij},\\
C_{ij}&=W^\dagger P_i Q_j W\succeq0,\\
H_j&=B_{jb}^\dagger B_{jb}=\sum_i C_{ij}.
\end{aligned}
```

The common outcomes were already fixed in $`W`$, so $`\mathrm{rank}(C_{ij})\le R`$. Write $`s_i=\|A_{ia}\|_{\mathrm F}^2/d`$ and $`t_j=\mathrm{Tr}(H_j)/d`$. These weights are independent of the flag eigenvector indices. Each list sums to one. Omit zero rows and columns.

### Clip large singular values

Replace every singular value of $`B_{jb}`$ above $`\sqrt{t_j}`$ by $`\sqrt{t_j}`$. The resulting matrix is $`B'_{jb}=B_{jb}G_j`$, where $`G_j`$ acts at eigenvalue $`\lambda\gt0`$ of $`H_j`$ by $`\min(1,\sqrt{t_j/\lambda})`$ and acts as one on the null space. In particular $`G_j`$ is independent of $`b`$.

This is the nearest matrix in the operator-norm ball for Frobenius distance. Indeed, in singular vector coordinates the diagonal entries of a competitor have modulus at most the radius, and off-diagonal entries only add squared error. Projection onto a closed convex ball is nonexpansive in the ambient Hilbert space, by the two projection variational inequalities. Since $`\|\beta_{jb}\|^2\le t_j`$, the map $`J_{\beta_{jb}}`$ is in that ball. Consequently

```math
\begin{aligned}
\|B'_{jb}-B_{jb}\|_{\mathrm F}&\le\|Y_{jb}\|_{\mathrm F},\\
\|B'_{jb}-J_{\beta_{jb}}\|_{\mathrm F}&\le\|Y_{jb}\|_{\mathrm F}.
\end{aligned}
```

Clipping keeps the column tests bounded even when one logical state puts much more weight on a column than the average does.

### A traceless test

Let $`\Pi_{ij}`$ project onto the support of $`C_{ij}`$, with rank $`k_{ij}`$. Put

```math
T_{ij}=\Pi_{ij}-(k_{ij}/d) I,\qquad
Z_{ab}=\sum_{i,j}\mathrm{Tr}(T_{ij}A_{ia}^\dagger B'_{jb}).
```

Then $`\mathrm{Tr}\,T_{ij}=0`$ and $`\|T_{ij}\|_{\mathrm F}^2=k_{ij}(1-k_{ij}/d)\le R`$. Since $`T_{ij}C_{ij}=(1-k_{ij}/d)C_{ij}`$ and each $`\mathrm{Tr}(C_{ij}G_j)`$ is nonnegative,

```math
|Z_{ab}|\ge |h_{ab}|(1-R/d)
\sum_j\mathrm{Tr}(H_jG_j).
```

For any fixed $`b`$ the sum on the right is at least $`d-\sqrt d\,y_b`$. This follows by pairing the stacked matrices $`B_{jb}`$ with their clipped versions and using the first clipping estimate. Thus

```math
|h_{ab}|(d-R)\le |Z_{ab}|+|h_{ab}|\sqrt d\,y_b .
```

Use the weighted Euclidean norm $`\|Z\|_w^2=\sum_{a,b}w_{ab}|Z_{ab}|^2`$. Since $`w_{ab}\le q_b`$ and $`\sum_a|h_{ab}|^2\le1`$, this gives

```math
(d-R)\sqrt{\Omega_{ST}}\le \|Z\|_w+\sqrt d\,y .
```

### Summing without paying for the flag dimension

Expand $`A_{ia}=J_{\alpha_{ia}}+X_{ia}`$ in the test, writing $`Z=U+Z'`$. First consider the part $`U`$ from $`X_{ia}`$. For fixed $`a`$, its entries are inner products of the stacked vector $`(X_{ia})_i`$ with

```math
\left(\sum_j B'_{jb}T_{ij}\right)_i
\quad\text{indexed by } b.
```

These test vectors are mutually orthogonal over $`b`$. By orthogonality over $`j`$ each squared norm is at most $`\sum_{i,j}t_j R\le LR=D`$. Bessel’s inequality gives $`\sum_b|U_{ab}|^2\le D x_a^2`$. Using $`w_{ab}\le p_a`$ yields $`\|U\|_w\le\sqrt D\,x`$.

For $`Z'`$, tracelessness lets us subtract $`J_{\beta_{jb}}`$ from each $`B'_{jb}`$ because $`J_{\alpha}^\dagger J_{\beta}`$ is scalar. For fixed $`b`$ we now pair the stacked residual, with squared norm at most $`y_b^2`$, against the vectors

```math
W_a=\left(\sum_i J_{\alpha_{ia}}T_{ij}\right)_j .
```

To control their sum, first observe that the matrix with columns $`\alpha_{ia}/\sqrt{s_i}`$ is a contraction over the **joint** index $`(i,a)`$. Indeed let $`P_{ia}'`$ project onto the range of $`A_{ia}`$. For each environment vector $`z`$,

```math
\begin{aligned}
d^2|\langle z,\alpha_{ia}\rangle|^2
&=|\mathrm{Tr}(J_z^\dagger P_{ia}' A_{ia})|^2\\
&\le d s_i\|P_{ia}' J_z\|_{\mathrm F}^2 .
\end{aligned}
```

Divide by $`d^2 s_i`$ and sum using orthogonal ranges and $`\|J_z\|_{\mathrm F}^2=d\|z\|^2`$. Apply the resulting contraction entrywise to the logical matrices in a linear combination. For arbitrary complex coefficients $`c_a`$,

```math
\begin{aligned}
\left\|\sum_a c_a W_a\right\|_{\mathrm F}^2
&\le \sum_{i,j,a}|c_a|^2s_i\|T_{ij}\|_{\mathrm F}^2\\
&\le D\sum_a|c_a|^2 .
\end{aligned}
```

The adjoint has the same norm, so $`\sum_a|Z'_{ab}|^2\le D y_b^2`$. Using $`w_{ab}\le q_b`$ gives $`\|Z'\|_w\le\sqrt D\,y`$. Combining,

```math
\begin{aligned}
(d-R)\sqrt{\Omega_{ST}}
&\le\sqrt D\, x+(\sqrt D+\sqrt d)y\\
&\le\sqrt{(2D+2\sqrt{Dd}+d)(x^2+y^2)} .
\end{aligned}
```

The choice of encoder component proves the pair bound. Summing a scalar estimate for each pair of flag eigenvectors without the two orthogonality arguments would introduce uncontrolled multiplicities.

## A direct discrimination estimate

For completeness we give a finite-dimensional check that $`e_r\le(8/K)\sum_{\{S,T\}}\Omega_{ST}`$. This weaker version of [Cheng–Liu](https://arxiv.org/abs/2606.06246) suffices for the scaling.

Refine each flag into its eigenvectors. Form the matrix $`U`$ whose columns are these unit vectors multiplied by the square roots of their prior-weighted eigenvalues $`\lambda_i\gt0`$. Thus $`G=U^\dagger U`$ has diagonal $`P=\mathrm{diag}(\lambda_i)`$, of trace one. The columns of $`(UU^\dagger)^{-1/2}U`$, using the inverse on the support, define a square-root measurement by their outer products. Extend arbitrarily on the orthogonal complement. The matrix of weighted amplitudes is $`\sqrt G`$ by singular value decomposition. Guessing the column and then its subset has error at most the sum of squared off-diagonal entries of $`\sqrt G`$, hence at most $`\|\sqrt G-\sqrt P\|_{\mathrm F}^2`$.

Let $`E_0=G-P`$ and $`X_t=P+tE_0`$. For $`0\le t\lt1`$ this matrix is positive definite. Differentiating the square of its positive root, in an eigenbasis of $`X_t`$ with eigenvalues $`\mu_i`$, gives

```math
\left\|\frac{d}{dt}\sqrt{X_t}\right\|_{\mathrm F}^2
=\sum_{i,j}\frac{|(E_0)_{ij}|^2}
{(\sqrt{\mu_i}+\sqrt{\mu_j})^2}.
```

Replacing the denominator by $`\mu_i+\mu_j`$ bounds this above by the quadratic form of the inverse of the map $`Y\mapsto X_tY+YX_t`$ on matrix space. Since $`X_t\succeq(1-t)P`$, inversion reverses the order. In the original coordinates this gives the upper bound

```math
\frac{1}{1-t}\sum_{i,j}
\frac{|(G-P)_{ij}|^2}{\lambda_i+\lambda_j}.
```

Take square roots and integrate to one, using continuity at the endpoint. The integral of $`(1-t)^{-1/2}`$ is two. Squaring gives at most four times the sum. Within a flag the off-diagonal overlaps vanish. Between flags use $`\lambda_i\lambda_j/(\lambda_i+\lambda_j)\le\min(\lambda_i,\lambda_j)`$ and count both orders. The common prior $`1/K`$ then gives the asserted factor $`8/K`$.

[Fixed-block theorem and code](09-fixed-blocks.md) · [Finite checks](../verification/README.md#fixed-blocks-and-records) · [Science map](README.md)
