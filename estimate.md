# 8. Multiplicity and the lower bound

For fixed distinct $t,z$ the possible integers $d$ have one sign and lie in a range $D\le |d|\le 2D$ for some $D>0$: the largest and smallest spacings have ratio below two. Consequently the sum of $1/|d|$ over these integers is bounded by an absolute constant, even when $D<1$.

Each such $d$ determines $j$ since $2j+2n$ lists the odd residues from 1 to $L-1$ once. It also determines $s-r$ and the spacing $h$. There is at most one $r$ admitting $\alpha\in[-1/2,1/2]$ in the formula for $t$ because consecutive choices change $\alpha$ by $L$. Thus summing the inverse Jacobians gives
$$
     \sum_{j\in I}\mathbb E_{\alpha,u}\sum_{r,s}\rho(t)\rho(z)
                    \le C n^2 T .
$$
We used nonnegative integrands throughout. By Cauchy–Schwarz over $j,\alpha,u$ and $h\lesssim n^{-1/2}$,
$$
          \sum_{j\in I}\mathbb E |a_j x_{-j}|\le C n\sqrt T .  \tag{8}
$$
Exactly the same estimates hold for $Y$ with $h'$ and the offsets interchanged, using $|\widehat f|^2$.

Add $\|a\|^2+\|b\|^2$ to both sides of (5) and take expectations. By (7)–(8) and the total norms,
$$
     2\le C n B\sqrt{T_+(f,m)} .
$$
This extends to all unit vectors in $L^2$ by normalized Schwartz approximation: both input densities converge in $L^1$, and so do their respective product densities. Since $n=m^2+O(1)$, p. 5 gives
$$
          T_+(f,m)\ge \exp\left(-\frac{16G}{\pi}m^2-O(\log m)\right)
$$
uniformly as $m\to\infty$. No origin or parity constraint was used.
