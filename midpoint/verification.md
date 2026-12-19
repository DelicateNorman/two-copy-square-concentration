# Independent derivations and scope

The question uses raw differences, but the matrix estimate acts on the normalized output variable. Let $R=m/\sqrt2$. Our choice $n=\lceil 2m^2\rceil+2$ gives $(n-1)^2/(4n)\ge R^2$. Using $n=\lceil m^2\rceil+O(1)$ as in the sum-port derivation would not give this inclusion. Even when $2m^2$ is an integer the $1/(4n)$ slack remains. The width of each midpoint interval in grid units is 2 and the spacing is $2n$, so no folding multiplicity is missing. The tail event can include the interval boundaries.

## Check (6) without a block inverse

Let $U$ be the entire shifted Fourier matrix and $E$ the projection onto the last $2n$ coordinates. Define a Hermitian matrix $P$ by putting $(-1)^r/2$ in the two entries connecting $2n+r$ and $2n-1-r$ (indices start at zero), $0\le r<2n$, zero elsewhere. Thus $X^* P X$ is the real part of $\sum_j(-1)^n\eta_j \langle a_j,x_{-j}\rangle$. The coefficient follows from $j=r-n+1/2$. The same formula in $Y$ gives the other half, and the two terms together are real. Moving all norms in (6) to the right and using unitarity, the difference of the two sides is the form of
$$
        M=A+U^*AU-2I,\qquad A=(B+1)E+(B-1)P,
        \qquad B=1+2\operatorname{tr}Q.
$$
The script builds this matrix directly using doubled integer indices and the trace from (4). Its Hermitian elimination requires a strictly positive real pivot interval at every step. A negative real pivot interval after strictly positive ones certifies a negative direction. An interval containing zero stops the test as inconclusive. A negative output records minus the one-based index of the first negative pivot. We checked $n=1,2,3,4,5,6,8,10,12$, including two values below the smallest $n$ used in the continuum argument. All 204 pivots are strictly positive in the nine unmodified cases. Every change to the opposite sign or unreversed partner gave a negative direction.

This checks only these sizes. Pages 3–5 prove the assertion for all $n$, and p. 17 also diagonalizes the two-by-two blocks. The independent earlier [full-spectrum high precision checks](../blocks.py) used the operator norm in place of the larger trace.

## Check (1) and (7) in both representations

The two inputs are sums of two shifted Gaussians with complex coefficients, unequal widths and nonzero frequency offsets. In the analytic calculation, the product of two packets at a fixed difference coordinate is a Gaussian in the sum coordinate. With component centers $x,y$ and widths $a,b$ in the exponent $-\pi a t^2$, its center in the sum coordinate is
$$
 \frac{a(\sqrt2 x-t)+b(\sqrt2 y+t)}{a+b}
$$
and its width parameter is $(a+b)/2$. Independent numerical integration instead evaluates the original functions on 40 equal subintervals of $[-10,10]$ with 24 Gauss nodes per interval. The analytic expression includes both normalization integrals. Tests cover the diagonal, unequal arguments and points of opposite signs. Using the sum instead of the midpoint violates the inequality in 84 cases. A first-excited pure output with a node at zero also shows why (1) is a restriction on the output state.

For the phase check use seven copies per index, with both endpoints of the position-offset range among the test offsets. Direct integration uses 40 Gauss nodes on each half of the triangular density. Dropping the fractional part of the phase changes all 360 comparisons. The two parity sums are checked with 4,001 terms in each class, to $3\times10^{-5}$. The analytic argument uses all copies; the finite tests neither discard copies in the proof nor measure a rigorous quadrature error.

## Exponent and matching pulse

The matrix comparison multiplies the **probability**, not its square root, by a factor of exponential size $\exp((8G/\pi)n+O(\log n))$. Dividing the logarithm by $m^2$ gives $16G/\pi$. Independently, the trace exponent matches the condition-number exponent $(2G/\pi)L$ at $L=4n$ with $L=8m^2+O(1)$. For the upper estimate on the tail the profile of the amplitude has paired cost $8G/\pi$ at degree $\lfloor m^2\rfloor$. The square in the density doubles this cost. Both thresholds are in the same Fourier convention. See the [earlier interval controls on the clipped product](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/checks.md). These computations are supplementary to pp. 10–15.

The theorem does not identify the exact optimizer at a fixed threshold, the optimal polynomial prefactor or an exponential rate for unrestricted Chern band matrices.
