# 6. Varying the sampling grid

Take $m\ge1$, $n=\lceil m^2\rceil+4$, $L=4n$. Use three independent uniforms $u\in[-1/4,1/4]$, $\alpha,\beta\in[-1/2,1/2]$. Put
$$
 h=\frac{1+u/n}{2\sqrt n},\qquad h'=\frac1{Lh}.
$$
Either spacing $s=h,h'$ satisfies
$$
     (2n-1)s\ge m,\quad s\asymp n^{-1/2},\quad
     |ds/du|\asymp n^{-3/2}.                                  \tag{6}
$$
For the first inequality both left sides are at least $\sqrt n-3/(4\sqrt n)$.

First use a unit Schwartz function $f$. At $j\in I\cup(I+2n)$ set
$$
 X_j=\sqrt h\sum_{r\in\mathbb Z}(-1)^r
 f(h(j+\alpha+Lr))e^{-2\pi i\beta(j+\alpha+Lr)/L}.
$$
Its unitary Fourier transform with the indices of p. 3 is
$$
 Y_k=\sqrt{h'}\,e^{2\pi i k\alpha/L}
   \sum_{r\in\mathbb Z}(-1)^r e^{2\pi i r\alpha}
            \widehat f(h'(k+\beta+Lr)).
$$
Indeed $e^{-2\pi i kr}=(-1)^r$. Unfold to the grid $\mathbb Z+1/2+\alpha$ and use Poisson summation with modulation $(k+\beta)/L$. Identify $X=(x,a)$, $Y=(y,b)$ as in (1).

At fixed $u$, integration over $\beta$ diagonalizes the copies in $|X_j|^2$. Then integration over $\alpha$ and summation over $j$ covers the real line with measure $dt$. Likewise for $Y$ with offsets interchanged. Both expected total squared norms are one.
