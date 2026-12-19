# 9. A sharp family

For clarity we specify exactly the earlier estimate used for the reverse inequality. Take $N=\lfloor m^2\rfloor\ge1$, $a=\sqrt N$, $C(t)=\cos(\pi t/2)$ and $t_j=(j+1/2)/(2N)$. Set
$$
 P_N(x)=\prod_{j=-N}^{N-1}\frac{C(x+t_j)}{C(t_j)},\qquad
 f(x)=\frac{g(x/a)}{\sqrt a\,\|g\|_2},
$$
where
$$
 g(x)=(P_N(x)-P_N(1))\,{\bf1}_{[-1,1]}(x).
$$
Thus $f$ is a real even unit vector. Let $A_0=8G/\pi$ and
$$
 V(x)=\int_0^{\min(|x|,1)}2\operatorname{atanh}(\sin\pi t)\,dt .
$$
The singularity at $1/2$ is integrable. The integrand is nonnegative and symmetric about $1/2$, and $V(1)=A_0$ by the cotangent integral. Therefore $V(s)+V(t)\ge A_0$ whenever $|s|+|t|\ge1$.

By [our cosine-product estimate](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf), pp. 2–6, Eq. (5), for absolute constants $C_0,C_1$ we have
$$
     |f(at)|+|\widehat f(at)|
           \le C_0 N^{C_1}\frac{e^{-NV(t)}}{1+t^2}.           \tag{9}
$$
In that notation $\widehat f(at)=\sqrt a F(t)/\|g\|_2$, since $a^2=N$, and the inverse norm costs only a polynomial by p. 4 there. This estimate precedes cell folding and holds for every integer $N$, not only perfect squares. The integrality of $a$ is not required. The endpoint subtraction and the estimates between Fourier grid points matter for (9).
