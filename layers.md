# 7. Estimating the products

Treat $X$ first. Write $\rho=|f|^2$ and
$$
      T=\iint_{|t+z|\ge m}\rho(t)\rho(z)\,dt\,dz .
$$
The outer entries use only points of modulus at least $nh\ge m/2$. The sum of the squares of the two one-sided tail probabilities beyond $\pm m/2$ is at most $T$. Hence by p. 6
$$
                   \mathbb E\|a\|^2\le\sqrt{2T}.               \tag{7}
$$
Now fix $j\in I$ and put
$$
 t=h(-j+\alpha+Lr),\qquad z=h(j+2n+\alpha+Ls)
                   \quad (r,s\in\mathbb Z).
$$
Averaging over $\beta$ and using Cauchy–Schwarz gives
$$
 \mathbb E_\beta|a_j x_{-j}|
            \le h\left(\sum_{r,s}\rho(t)\rho(z)\right)^{1/2}.
$$
All displayed pairs satisfy $|t+z|\ge(2n-1)h\ge m$, because $2n+L(r+s)$ is an odd multiple of $2n$. This uses **reflection** of the inner index; the difference need not be large.

To average over the two remaining parameters, let $d=2j+2n+L(s-r)$, so $z-t=hd$. It is a nonzero odd integer in grid units. For each $(j,r,s)$ the absolute Jacobian of $(\alpha,u)\mapsto(t,z)$ is
$$
             h|dh/du|\,|d|\asymp n^{-2}|d|.
$$
The map is one-to-one since $d$ fixes the rule for recovering $h$ from $z-t$, after which $u$ and $\alpha$ are fixed. Varying $u$ is essential to this argument; an estimate on a two-dimensional probability does not by itself control its restriction to one line.
