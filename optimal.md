# 10. Matching rates and a limitation

For either quadrature density $\rho$, (9) gives
$$
 \begin{aligned}
  \iint_{|x\pm y|\ge m}\rho(x)\rho(y)\,dx\,dy
  &\le C_0^4 N^{4C_1+1} e^{-2A_0 N}
             \left(\int_{\mathbb R}\frac{dt}{(1+t^2)^2}\right)^2.
 \end{aligned}
$$
Indeed $x=as,y=at$ force $|s|+|t|\ge m/a\ge1$ on this region. This gives the upper estimates on both tail infima with $O(\log m)$ in the exponents. Since $T_+=T_-$ for even densities, the lower bound on p. 8 gives the matching estimate for $D_{\rm sym}$ as well. This proves the theorem. $\square$

The rates are $16G/\pi=4.664974\ldots$ and $2\pi=6.283185\ldots$. The question is whether the latter upper bound for the difference rate can be lowered to the former. The law of the difference is insensitive to translation and modulation. Thus symmetry about possibly different centers in the two representations gives nothing further: the centers can be removed simultaneously.

**Why reflection matters.** In (3) omission of the reversal would replace the positive secant kernel by one depending on $j-k$ (up to signs). On any two different indices its principal determinant is $1-\sec^2(\theta(j-k))<0$. The conservation identity alone does not produce (5) for same-index products.

Even for scalar probabilities, small difference tails need not imply equally small sum tails about some center. Take masses $b,1-b-b^2,b^2$ at $-0.8,0,0.8$ and threshold 1. The difference tail is $2b^3$. Sums $-1.6$ and $0.8$ each have mass at least $b^2$ for small $b>0$ and cannot both fit in any interval of length 2. This persists for narrow packets. It is not a counterexample involving both quadratures.
