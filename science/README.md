# The pass-count law

[Overview](../README.md) · [Model and encoder](model.md) · [Prior work](../references/RELATED_WORK.md)

Suppose the source and reconstruction are evaluated as a block. An average distortion guarantee does not say how often a block meets its target. Here the sender can decide how to correlate the errors, but every branch of the code must fit through the same quantum register.

## Theorem

Fix an integer $`d\ge2`$ and $`0\lt R\lt\log_2 d`$. Compress $`n`$ independent maximally mixed symbols of dimension $`d`$ to $`\lfloor nR\rfloor`$ qubits with free forward classical communication and no prior entanglement. Use the [Bell count](model.md) $`N`$ and let $`P_n(F)`$ be the largest probability of $`N\ge\lceil nF\rceil`$ over all such codes. The threshold is a pass fraction. All log probabilities below use natural logs.

Let $`m=d-1`$, $`L=R\ln 2`$ and $`U(r)=h(r)+r\ln m`$ with binary entropy in nats. The parameters below are fixed independently of the requested threshold.

- For $`L\le U(1/d)`$, use the unique $`r\in(0,1/d]`$ solving $`U(r)=L`$ and set $`\lambda=1`$.
- Otherwise set $`r=1/d`$ and $`\lambda=(\ln d-L)/(\ln d-U(1/d))`$. This case requires $`d>2`$.

The optimal asymptotic mean pass fraction is the known rate–distortion benchmark

```math
f=1-\lambda+\lambda\,\frac{(\sqrt{1-r}+\sqrt{mr})^2}{d}.
```

For $`s\ge0`$, put $`Q_s(z)=1+z^2+(e^s-1)(1+\sqrt m\,z)^2/d`$. The moment function and its initial cubic coefficient are

```math
G(s)=(1-\lambda)s+\lambda\left(
\inf_{z>0}[\ln Q_s(z)-2r\ln z]-h(r)\right),
```

```math
\kappa=\lim_{s\downarrow0}\frac{G(s)-fs}{s^3}>0.
```

The [explicit coefficient](tails.md) has no remaining optimization. The following laws hold for every fixed interior rate, including the join when it lies in the interior.

**Fixed excess.** For $`f\lt F\le1`$ the optimal exponent is

```math
\lim_{n\to\infty}\frac{-\ln P_n(F)}n
=\sup_{s\ge0}\{sF-G(s)\}.
```

**Moving excess.** For every positive $`\delta_n\to0`$ with $`n^{2/3}\delta_n\to\infty`$,

```math
-\ln P_n(f+\delta_n)\sim
\frac{2}{3\sqrt{3\kappa}}\,n\delta_n^{3/2}.
```

**Critical scale.** At $`F=f+c n^{-2/3}`$ with fixed $`c>0`$, the liminf is positive and the limsup is at most $`\exp[-2c^{3/2}/(3\sqrt{3\kappa})]\lt1`$. For a threshold below or above $`nf`$ by a diverging multiple of $`n^{1/3}`$ passes, success tends respectively to one or zero.

One sequence of [coherent shift encoders](packet.md) achieves the two exponents, the positive lower bound and the low-side guarantee. No efficiency or exact limiting critical-window profile is implicit. The upper bound holds even for codes whose operations couple all symbols.

## How the proof works

| Question | Argument |
| --- | --- |
| Why does message length constrain the score? | [The model](model.md) converts each branch to a matrix of bounded rank. Conjugate twirling repairs the input marginal. |
| How can one bound every quantum code? | [The envelope](envelope.md) imports a depolarizing norm theorem and optimizes its rank penalty. A common tangent fixes the allocation for every tilt. |
| Can a physical encoder achieve this? | [The packet](packet.md) uses a sine profile across nearby weights. A positive joint-count representation controls the loss as the tilt vanishes. |
| Why a cube root? | [The tail proof](tails.md) shows that the quadratic term cancels. The cubic term competes with the excess count. |

## A numerical reading

For qubits at $`R=1/2`$, the small solution of $`h(r)=(\ln 2)/2`$ is about 0.1100278644. Thus $`f=0.8129244853`$. At 90% required passes, the exponent divided by $`\ln 2`$ is about **0.1145045184 bits per symbol**. This gives the leading logarithmic rate, not an exact probability for a short block. The [finite checks](../verification/README.md) compare the variational formula with a different binary saddle formula and with integer shell calculations.

For four-level symbols the join occurs at $`R=h(1/4)/\ln 2+(\log_2 3)/4`$. A rate halfway between that join and two qubits allows half the symbols to travel perfectly. The active half contributes a mean of three passes per four symbols, giving **seven passes per eight symbols** overall. Its cubic coefficient is half the active value, namely $`1/128`$. Rounding this split changes log moments by a bounded amount.

## What changes physically

A mean bound alone would allow the decoder to make exceptionally good blocks relatively often and compensate with bad ones. The moment inequality limits that possibility even with global quantum processing. Conversely, preserving coherence between weights gives a much narrower transition than independent noisy trials would suggest. This comparison concerns an optimized count threshold. It places no independence requirement on the output, and it does not price the fidelity of preparing a prescribed mixed tensor power.
