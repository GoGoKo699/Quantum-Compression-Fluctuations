# A bound for every encoder

[Results](README.md) · [Model](model.md) · [Matching code](packet.md)

The key simplification is that the same rate split works for every positive tilt. We prove the moment bound before taking any limit. Logs in the proof are natural. Set $`m=d-1`$ and $`L=R\ln 2`$. Write $`h`$ for binary entropy in nats and put

```math
U(r)=h(r)+r\ln m,\qquad 0\le r\le m/d.
```

This is the entropy of a distribution with mass $`1-r`$ on zero and equal remaining masses. It increases from zero to $`\ln d`$.

## 1. Retaining the full quantum space

For $`s>0`$, let $`T_s=I+(e^s-1)P`$ act on matrices, where $`P(X)=\mathrm{Tr}(X)I/d`$. Under [vectorization](model.md), this is the one-site exponential of the score. For a normalized coefficient matrix $`X`$ of rank at most $`K`$, the moment is

```math
\mathbb E e^{sN}=\|T_{s/2}^{\otimes n}X\|_2^2.
```

Use unnormalized Schatten norms. For $`0\le t\le1`$ set $`p=2/(1+t)`$. Hölder on the singular values gives $`\|X\|_p^2\le K^t`$. The map $`e^{-s/2}T_{s/2}`$ is depolarization with replacement probability $`1-e^{-s/2}`$. Thus [Fang, Proposition B.1, Eqs. (58)–(59)](https://arxiv.org/pdf/2610.00187v2#page=16) gives both tensorization and a one-site norm optimizer with diagonal entries proportional to $`(1,x,\ldots,x)`$, $`0\le x\le1`$. These are imported results.

Let $`J_s(t)`$ be twice the natural logarithm of the induced norm of $`T_{s/2}`$ from Schatten $`p`$ to Schatten $`2`$. Since $`\ln K\le nL`$, every code satisfies

```math
\frac1n\ln\mathbb E e^{sN}\le tL+J_s(t).
```

We did not diagonalize a general code. Only the one-site norm calculation has been reduced to scalars. In particular, all $`d^2-1`$ failure directions are included.

## 2. The scalar optimization

On diagonal matrices use the basis of the zero symbol and the normalized sum of the other symbols. In that basis the restriction of $`T_s`$ is

```math
M_s=\begin{pmatrix}A&B\\B&C\end{pmatrix}
=I+\frac{e^s-1}{d}
\begin{pmatrix}1&\sqrt m\\\sqrt m&m\end{pmatrix}.
```

Let $`Q(z)=A+2Bz+Cz^2`$. Setting $`z=\sqrt m\,x`$ gives

```math
J_s(t)=\max_{0\le z\le\sqrt m}
\left[\ln Q(z)-(1+t)\ln(1+m^{t/(1+t)}z^p)\right].
```

Define the function attained in the limit by a single weight shell,

```math
g_s(r)=\inf_{z>0}\{\ln Q(z)-2r\ln z\}-h(r).
```

Use endpoint limits whenever a minimizer escapes. In the interior the unique minimizer solves

```math
r=\frac{Bz+Cz^2}{Q(z)}.
```

Indeed the log polynomial is strictly convex in log radius, with second derivative the variance of its exponent under the normalized three weights. At $`z=\sqrt m`$ the fraction is $`m/d`$. Consequently, throughout the norm optimization,

```math
\ln Q(z)=\max_{0\le r\le m/d}
\{g_s(r)+h(r)+2r\ln z\}.
```

Insert this expression and interchange two suprema. For fixed $`r`$, the maximum of $`2r\ln z-(1+t)\ln(1+m^{t/(1+t)}z^p)`$ is $`-(1+t)h(r)-tr\ln m`$. It occurs when $`m^{t/(1+t)}z^p=r/(1-r)`$, which lies in the allowed radius range. Hence

```math
J_s(t)=\max_{0\le r\le m/d}\{g_s(r)-tU(r)\}.
```

## 3. Why the point of contact never moves

We now determine the smallest concave majorant in the rate coordinate. Put

```math
a=\tfrac12\ln m,\quad y=\tfrac12\ln\frac{1-r}{r},
\quad \beta=\frac{B}{\sqrt{AC}}.
```

Let $`k(y)=\mathrm{arsinh}(\beta\sinh y)`$. The determinant $`AC-B^2=e^s`$ gives $`0\lt\beta\lt1`$. The stationary quadratic has the positive solution $`z=\sqrt{A/C}\,\exp[-y-k(y)]`$. Also $`k(a)=\tfrac12\ln(C/A)`$, since $`C-A=B(m-1)/\sqrt m`$. Differentiating at the minimizing radius removes its derivative and gives

```math
\frac{d g_s}{dU}=\frac{k(a)+k(y)}{a+y}.
```

The odd function $`k`$ has derivative $`\beta\cosh y/\sqrt{1+\beta^2\sinh^2y}`$, strictly between zero and one. This derivative increases for positive arguments. The displayed slope is the average derivative on the interval from $`-a`$ to $`y`$. For $`y\ge a`$ its right endpoint has the largest derivative. Thus the slope increases with $`y`$ and decreases with $`r`$. This proves concavity through $`r_c=1/d`$. For qubits that covers the entire interval.

For $`d>2`$ the tangent at $`r_c`$ has slope $`t_c=k(a)/a`$. On the rest of the interval the derivative in $`r`$ of $`g_s-t_c U`$ equals $`2[k(y)-t_c y]`$. It is negative for $`0\lt y\lt a`$ and positive for $`-a\lt y\lt0`$. Its integral is zero by the substitution $`r\mapsto1-r`$. The tangent therefore joins the two endpoints and lies above the intervening curve. Concavity to the left makes it a global supporting line. At the uniform endpoint $`g_s(m/d)=s`$ by direct substitution.

## 4. The common envelope

For interior rates choose $`r,\lambda`$ as follows. If $`L\le U(r_c)`$, take $`U(r)=L`$ on the increasing branch and $`\lambda=1`$. Otherwise take $`r=r_c`$ and

```math
\lambda=\frac{\ln d-L}{\ln d-U(r_c)}.
```

The second case occurs only for $`d>2`$. Every supporting slope just used lies in the available interval $`[0,1]`$. Substituting that slope in the norm bound proves

```math
\mathbb E e^{sN}\le \exp[nG(s)],
\qquad G(s)=\lambda g_s(r)+(1-\lambda)s.
```

The split depends on dimension and rate alone. It costs nothing in the upper bound to round down the number of transmitted qubits. The [packet construction](packet.md) handles the direction in which rounding can cost resources.
