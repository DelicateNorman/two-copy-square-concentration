# 2. Two square concentration problems

Let $g$ be another unit vector and write
$$
 B_{f,g}(p,q)=\int f(x-q/2)\overline{g(x+q/2)}
                 e^{-2\pi ipx}\,dx .
$$
By Plancherel,
$$
 \int |B_{f,g}(p,q)|^2\,dp=\int |f(t)|^2|g(t+q)|^2\,dt .
$$
The other marginal is the analogous frequency difference density up to reflection: split the modulation equally between the factors and use Plancherel before integrating in $q$. These formulas hold almost everywhere for $L^2$ inputs, since the product inside the transform is square integrable in $(x,q)$ with norm one by a linear substitution.

Use $g=f$ for the difference port, and $g(x)=f(-x)$ for the sum port. Write $L_\pm$ for the integral of $|B_{f,g}|^2$ outside the square $[-m,m]^2$. Counting the overlap of the two tails gives
$$
                        L_\pm\le T_\pm\le 2L_\pm .
$$
Thus the rates are unchanged. In the minus case this is ordinary ambiguity energy. In the plus case $B_{f,g}(p,q)=W_f(-q/2,p/2)/2$, using $W_f(t,\xi)=\int f(t+u/2)\overline{f(t-u/2)}e^{-2\pi i\xi u}du$. It is **squared** Wigner concentration.

The [centered ball theorem](https://arxiv.org/abs/2611.31326v2), Theorem 1.1, bounds the minus energy inside the circumscribed disk by that of the normalized Gaussian. The complement has Gaussian mass
$$
      \int_{p^2+q^2>2m^2} e^{-\pi(p^2+q^2)}\,dp\,dq
             = e^{-2\pi m^2}.
$$
This proves the $2\pi$ bound. The Gaussian itself has rate only $\pi$ for the square, by its one-dimensional tails.
