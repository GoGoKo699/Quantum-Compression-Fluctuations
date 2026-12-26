# One encoder for every threshold

[Results](README.md) · [Moment bound](envelope.md) · [Tail laws](tails.md)

The moment bound has two possible sources of slack. Rank constrains how many strings fit, and a single shell can lose a power of the block length. That loss is too expensive if the desired negative log probability grows more slowly than the logarithm of the block length. We retain coherence across nearby weights.

## The register fits

Use $`b=\lceil\lambda n\rceil`$ active symbols with the parameters in the [envelope](envelope.md). Send the other symbols perfectly. On the active symbols let $`|j\rangle`$ denote the equal positive superposition of matched strings $`|y,y\rangle`$ of Hamming weight $`j`$. There are $`\binom bj m^j`$ of them. For all sufficiently large $`b`$, set $`j_0=\lfloor br\rfloor`$, $`W=\lfloor b^{1/3}\rfloor`$ and take

```math
|\psi_b\rangle=\sum_{i=1}^{W}u_i|j_0+1-i\rangle,
\quad
u_i=\sqrt{\frac{2}{W+1}}\sin\frac{\pi i}{W+1}.
```

Implement these amplitudes with the [shift encoder](model.md). For a string of weight at most $`br`$, its probability under the product law with masses $`1-r,r/m,\ldots,r/m`$ is at least $`e^{-bU(r)}`$. Summing gives a support bound $`e^{bU(r)}`$. With perfect symbols included the log size is at most $`bU(r)+(n-b)\ln d\le nL`$.

For the actual budget $`\lfloor nR\rfloor\ln 2`$ one needs a little more slack. The ratio of successive shell sizes going down from the top is bounded above by a constant strictly below one, because $`r\lt m/d`$. Stirling's bounds on the top shell therefore improve the support bound to $`O(e^{bU(r)}/\sqrt b)`$. This absorbs the lost fraction of a qubit. Pack the two registers jointly before transmission. Finitely many small blocks may use any feasible code.

## The positive moment estimate

Write $`Z_b(s)`$ for the active packet's moment. We show that for every finite $`s_0>0`$, uniformly for $`0\lt s\le s_0`$ and $`bs^3\ge1`$, there are positive constants depending only on the fixed parameters such that

```math
Z_b(s)\ge c\,e^{bg_s(r)-C_0 sW}(bs^3)^{-1/6}.
```

Here and below constants in estimates are independent of the block length. Work on the diagonal subspace. Grouping all nonzero letters into their normalized sum identifies the shell vectors with binary symmetric vectors. The factor on the uniform nonzero letter is already in $`M_s`$.

Take the minimizing radius $`z`$ from the [stationarity equation](envelope.md). Introduce an auxiliary probability law on two bits, in the order zero, one on each axis,

```math
\pi=\frac1{Q(z)}
\begin{pmatrix} A&Bz\\Bz&Cz^2\end{pmatrix}.
```

Both marginals have mean $`r`$. Let $`J,H`$ be the two counts from $`b`$ independent draws of this joint law. Expanding the product entry by entry gives the exact identity

```math
\langle j|M_s^{\otimes b}|k\rangle
=\frac{Q(z)^b z^{-j-k}\Pr(J=j,H=k)}
{\sqrt{\binom bj\binom bk}}.
```

The auxiliary counts do not represent the physical Bell outcomes. They allow us to bound a sum with no cancellations. Uniform Stirling estimates on the packet support give the logarithm of the prefactor multiplying the probability as

```math
bg_s(r)+\tfrac12\ln b
+\tfrac12 g'_s(r)(j+k-2br)+O(1+W^2/b).
```

The prime here denotes differentiation in $`r`$. Its magnitude is $`O(s)`$ by the slope formula, since $`\beta=O(s)`$. Keep only the middle third of both packet indices. Each amplitude is at least $`c/\sqrt W`$. It remains to lower-bound the probability that both counts belong to this middle interval.

## Why the two counts concentrate together

Let $`D`$ count mismatches. It is binomial with parameter $`\eta=2Bz/Q(z)`$, comparable to $`s`$ on the stated bounded interval. Conditional on $`D`$, let $`Y`$ count mismatches of the first orientation and $`X`$ count double ones. They are independent with laws

```math
Y\sim\mathrm{Bin}(D,1/2),\qquad
X\sim\mathrm{Bin}(b-D,q),\qquad q=\frac{Cz^2}{A+Cz^2}.
```

Then $`J=X+Y`$ and $`H=X+D-Y`$. With probability bounded below, $`|D-b\eta|\le 2\sqrt{b\eta}`$ by Chebyshev. On this event $`D`$ is comparable to $`bs`$, and $`b-D`$ is comparable to $`b`$. Indeed $`bs\ge b^{2/3}`$, the diagonal mass stays positive and $`q`$ stays away from zero and one.

Choose $`Y`$ within $`W/40`$ of $`D/2`$ and $`X`$ within $`W/40`$ of the middle shell minus $`D/2`$. These intervals put both counts in the retained region for large blocks. The center for $`X`$ is within $`O(\sqrt b)`$ of its conditional mean since $`(1-\eta)q+\eta/2=r`$. The other interval has width $`O(\sqrt D)`$. Stirling's two-sided bounds give probability at least a constant times the inverse standard deviation at every integer in each interval. There are order $`W`$ integers in each. Thus the joint probability is at least

```math
c\,\frac{W}{\sqrt b}\frac{W}{\sqrt{bs}}.
```

Multiplication by the prefactor and the two amplitudes gives the claimed estimate, since $`W/\sqrt{bs}`$ is comparable to $`(bs^3)^{-1/6}`$. Only the positivity of the tilted matrix allowed us to discard the other terms.

## Moments and the mean for the complete code

Let $`Z_n^{\rm code}`$ denote the complete moment. Include the perfect symbols and absorb the bounded rounding cost. With $`B_n=ns^3`$ sufficiently large and $`s\le s_0`$,

```math
0\le nG(s)-\ln Z_n^{\rm code}(s)
\le C_1(1+B_n^{1/3}+\ln B_n).
```

In particular the loss is negligible relative to $`B_n`$ even when that speed diverges arbitrarily slowly.

For the mean, the score on the active symmetric space has diagonal entries $`[b+(m-1)j]/d`$ and off-diagonal entries between $`j`$ and $`j+1`$ equal to $`\sqrt{m(j+1)(b-j)}/d`$. This follows by counting single-letter changes in the two normalized shells. Replacing $`j`$ by $`br`$ costs $`O(W+1)`$ in the expectation. The sum of neighboring amplitude products is $`\cos(\pi/(W+1))`$ by the sine addition formula. The loss relative to perfect neighbor overlap is $`O(b/W^2)`$. Together the estimates give

```math
\mathbb E_{\rm code}N=n f-O(n^{1/3}),
\qquad
f=1-\lambda+\lambda\,\frac{(\sqrt{1-r}+\sqrt{mr})^2}{d}.
```

A mixture that measures the shell index loses the off-diagonal terms. In the qubit case each isolated shell has mean exactly half the active block length. Coherence is what turns those neighboring amplitudes into a higher mean while keeping the rank fixed.
