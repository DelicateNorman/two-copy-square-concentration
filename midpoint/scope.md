# 16. Further sharp consequences

**Cross-ambiguity energy.** For independent unit inputs let
$$
 \mathcal A_{f,g}(p,q)=\int f(x-q/2)\overline{g(x+q/2)}
                  e^{-2\pi i p x}\,dx .
$$
Integrating its squared modulus over $p$ gives $\int |f(t)|^2|g(t+q)|^2dt$ by Plancherel. Splitting the modulation equally and using Plancherel on the factors gives the frequency difference marginal up to reflection. Thus for its energy $L_{f,g}$ outside $[-m,m]^2$ we have
$$
                  L_{f,g}\le T(f,g;m)\le 2L_{f,g}.
$$
The marginals hold almost everywhere by the isometry of the coordinate substitution and partial Fourier transform in $L^2$. The sharp exponent $16G/\pi$ holds for the least leakage whether or not the two windows are required to coincide.

**Earlier scalar method.** For positive integer $m$, let $E_m(f)$ be the supremum over translates of $\mathbb Z^2$ of the sum of $|\mathcal A_{f,f}|$ at translated points with $\max(|p|,|q|)\ge m$. Then $L_{f,f}\le E_m(f)^2$ by averaging the sum of squares over a unit cell. By the theorem and [our earlier estimate](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf), p. 7, for the pulse on p. 15,
$$
            -\log\inf_{\|f\|_2=1} E_m(f)
                       =(8G/\pi)m^2+O(\log m).
$$
There is now no symmetry restriction here either. This does not determine the best rate for arbitrary bands in [PC-90317](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935).

For rectangular thresholds $a,b>0$ in $T$ or $L$, use the common dilation $x\mapsto\sqrt{b/a}\,x$ of position and its reciprocal in momentum. The negative log of either infimum is $(16G/\pi)ab+O(\log(ab))$ as $ab\to\infty$.
