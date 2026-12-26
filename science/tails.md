# From moments to pass probabilities

[Results](README.md) · [Envelope](envelope.md) · [Construction](packet.md)

Throughout this page the dimension and the interior rate are fixed. The [moment envelope](envelope.md) gives an upper bound for every code. The [packet estimate](packet.md) gives a lower bound on the same moment for one code, simultaneously at all positive tilts. We need both facts because the tilt moves with the requested score.

## The missing quadratic term

Use the active shell parameter $`r`$. Define

```math
u=\frac{2\sqrt{d-1}}d,\quad v=\frac2d-1,
\qquad l=1-2r,\quad w=2\sqrt{r(1-r)}.
```

Here $`l`$ is a scalar, distinct from the log rate $`L`$. With $`x=s/2`$, put

```math
b=\mathrm{artanh}(v\tanh x),
\qquad \theta=\mathrm{arsinh}(u\sinh x).
```

The entries of the tilted matrix have the form $`A=e^{x+b}\cosh\theta`$, $`C=e^{x-b}\cosh\theta`$, $`B=e^x\sinh\theta`$. Substitute $`z=e^b y`$ in the minimizing polynomial. This yields

```math
g_s(r)=x+l b+\int_0^\theta
\sqrt{1-l^2/\cosh^2 t}\,dt.
```

To verify the integral, the remaining polynomial at parameter $`t`$ is $`Q_t=(1+y^2)\cosh t+2y\sinh t`$. At its stationary point after the log-radius penalty, $`l=(1-y^2)\cosh t/Q_t`$. The derivative of the optimized log value is $`(\partial_t Q_t)/Q_t`$. Squaring and using $`Q_t^2-(\partial_t Q_t)^2=(1-y^2)^2`$ gives the stated integrand with the positive sign. At zero the optimized value after subtracting $`h(r)`$ is zero.

Expansion at zero gives $`b=vx-vu^2x^3/3+O(x^5)`$, $`\theta=ux+uv^2x^3/6+O(x^5)`$, and integrand $`w+l^2t^2/(2w)+O(t^4)`$. With the perfect fraction included,

```math
G(s)=fs+\kappa s^3+O(s^5),
\qquad
\kappa=\lambda\,\frac{u(vw-ul)^2}{48w}.
```

The coefficient is strictly positive. Equality would require $`l=v`$, hence the uniform endpoint. The linear term has active slope $`(1+vl+uw)/2`$, which agrees with the packet mean per active symbol. The one-sided moment bound implies $`\mathbb E N\le nf`$ for every code by differentiation at zero.

This expansion is for the limiting envelope. Differentiating it twice does **not** compute the variance of a particular finite code. It is the uniform control of the moment loss that lets us use this cubic term for a moving threshold.

## Fixed excess

For $`f\lt F\lt 1`$ define

```math
I(F)=\sup_{s\ge0}\{sF-G(s)\}.
```

Markov's inequality gives $`P_n(F)\le e^{-n I(F)}`$. For each fixed positive tilt the normalized packet log moment converges to $`G`$, so $`G`$ is convex. Its explicit formula is real analytic for positive arguments. Its derivative starts at $`f`$ and tends to one. For the latter, divide the matrix by $`e^s`$ and use the stationary equation. The radius tends to $`r/[(1-r)\sqrt m]`$, giving $`G(s)=s+L-\ln d+o(1)`$. An affine interval would force affinity everywhere by analyticity, contradicting the cubic term. Thus every interior slope between the endpoints is attained uniquely.

Choose $`F'`$ strictly between $`F`$ and one and a tilt satisfying $`G'(s)=F'`$. Multiply the code law by $`e^{sN}/Z_n^{\rm code}(s)`$. Under this new law the score fraction converges in probability to $`F'`$. Indeed the log moment at $`s+t`$ minus its value at $`s`$, divided by $`n`$, tends to $`G(s+t)-G(s)`$. Markov's inequality at small fixed positive and negative $`t`$ makes both tails outside any neighborhood exponentially small. In a neighborhood of radius $`\epsilon\lt F'-F`$ undo the tilt at cost at most $`e^{ns(F'+\epsilon)}`$ before restoring the moment. Letting the radius shrink and then $`F'`$ decrease to $`F`$ proves the matching exponent.

At $`F=1`$ the success projector is a single maximally entangled vector in dimension $`d^n`$. The optimum is exactly $`K/d^n`$ by Cauchy–Schwarz on the singular values and a uniform diagonal vector of support $`K`$. This agrees with the limiting rate function. The packet has the same exponent there since even its top shell has log size $`bU(r)+O(\ln b)`$ and its amplitude is only polynomially small.

## Every moderate sequence

Let $`\delta=\delta_n\to0`$ with $`a_n=n\delta^{3/2}\to\infty`$, and put $`Y_n=(N-nf)/(n\delta)`$. For fixed $`t>0`$, the tilt on the original count is $`s=t\sqrt\delta`$. The [packet bound](packet.md) costs $`O(1+a_n^{1/3}+\ln a_n)`$ in log moment. Dividing by $`a_n`$ gives

```math
\lim_{n\to\infty}
\frac{\ln\mathbb E_{\rm code} e^{a_n tY_n}}{a_n}
=\kappa t^3.
```

The same expression bounds the limsup for any sequence of codes. Optimizing $`t-\kappa t^3`$ at $`t=1/\sqrt{3\kappa}`$ bounds success from above. For the reverse bound repeat the preceding tilt argument with speed $`a_n`$ and derivative $`3\kappa t^2=1+\epsilon`$. Test a neighborhood of radius $`\epsilon/2`$, using tilts on both sides of $`t`$ that remain positive. Undo the tilt and let $`\epsilon`$ decrease to zero. This proves

```math
-\ln P_n(f+\delta)\sim
\frac{2n\delta^{3/2}}{3\sqrt{3\kappa}}.
```

No step requires the speed to exceed $`\ln n`$. For example, the result applies when $`a_n=\ln\ln n`$. A single-shell argument with a polynomial loss in $`n`$ would leave this case unresolved.

## Resolving the scale without assuming a limiting curve

Write $`X_n=(N-nf)/n^{1/3}`$. For each fixed $`t>0`$ the arbitrary-code upper bound is $`\mathbb E e^{tX_n}\le e^{\kappa t^3+o(1)}`$. For the packet and sufficiently large fixed $`t`$ the lower bound on this moment is

```math
\exp\{\kappa t^3-C_2(1+t+\ln t)+o(1)\}.
```

For fixed $`c>0`$, optimizing the upper bound shows that the limiting upper success probability at $`X_n\ge c`$ is at most $`\exp[-2c^{3/2}/(3\sqrt{3\kappa})]`$, strictly below one. Choose a fixed tilt large enough that the lower bound eventually exceeds $`2e^{tc}`$. Cauchy–Schwarz gives

```math
\Pr_{\rm code}(X_n\ge c)\ge
\frac{(\mathbb E_{\rm code}e^{tX_n}-e^{tc})^2}
{\mathbb E_{\rm code} e^{2tX_n}}.
```

The right side stays positive in the limit inferior. This lower argument also works at zero. On the low side, the first moment of the positive part is bounded by the exponential moment at one. The packet mean estimate then bounds the first moment of the negative part. Hence success tends to one for a threshold below $`nf`$ by any diverging multiple of $`n^{1/3}`$. On the high side any diverging multiple gives vanishing success by Markov's inequality at a fixed positive scaled tilt.

These statements concern the optimal probability across codes. They imply a width bound for any fixed success target strictly between zero and one. They do not identify the exact optimum inside the window or assert that every fixed quantile has a nonzero cube-root correction.

## Endpoints of the communication budget

At zero rate take $`t=1`$ in the Schatten bound. On the nonnegative diagonal sector with unit trace the largest squared output norm is $`1+(e^s-1)/d`$, attained at a vertex. A product computational-basis vector realizes the corresponding binomial law, giving its ordinary binary relative-entropy upper-tail **exponent** by Stirling and Chernoff. This moment argument does not assert exact optimality of every finite binomial tail. The quadratic term is now present. Whenever the budget accommodates the full source, transmitting it gives all passes. At the nominal rate $`\log_2 d`$ a floor on qubits can still remove a factor below two in dimension. The all-pass formula then uses $`\min\{K/d^n,1\}`$.
