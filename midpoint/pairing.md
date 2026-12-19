# 7. Midpoints of all copies

Write $\tau_E=\int_{|t|\ge R}\rho_E(t)\,dt$. The outer entries of $X$ sample only $|t|\ge(n-1/2)h\ge R$. The squared norm argument with only those indices retained gives
$$
                  \mathbb E\|a\|^2\le\tau_F,\qquad
                  \mathbb E\|b\|^2\le\tau_{\widehat F}.
$$
We claim, for **each** $j\in I$,
$$
 |\mathbb E\langle a_j,x_{-j}\rangle|\le\tau_F,\qquad
 |\mathbb E\langle b_j,y_{-j}\rangle|\le\tau_{\widehat F}.      \tag{7}
$$
For the first let $\delta=(2j+2n)/L$. The outer and inner points are
$$
 z=h(j+2n+\alpha+Ls),\quad t=h(-j+\alpha+Lr)
                    \qquad(s,r\in\mathbb Z).
$$
Averaging in $\beta$ before taking absolute values gives
$$
 \mathbb E_\beta\langle a_j,x_{-j}\rangle
    = h\sum_{r,s}(-1)^{r+s}\operatorname{sinc}^2(\delta+s-r)
                                    K_F(t,z).
$$
For fixed $\ell=r+s$, all midpoints coincide at $h(n+\alpha+2n\ell)$. The sum of the weights without signs at that $\ell$ is at most one: $s-r$ runs once through one parity class, and
$$
         \sum_{d\in\mathbb Z}\operatorname{sinc}^2(\delta+d)=1
$$
by Fourier series Parseval for $e^{2\pi i\delta t}$ on a unit interval. By (1), the absolute value is bounded by
$$
        h\sum_{\ell\in\mathbb Z}\rho_F(h(n+\alpha+2n\ell)).
$$
Integration in $\alpha$ gives at most $\tau_F$ because the intervals are disjoint, lie in $|t|\ge R$, and $w\le1$. For $Y$ the phase has the opposite sign and $\widehat w$ is even. This proves (7).
