# 6. Average with triangular offsets

Set $R=m/\sqrt2$, $n=\lceil2m^2\rceil+2$, $L=4n$, $h=L^{-1/2}$. Then
$$
                      (n-1)h\ge R
$$
since $(n-1)^2/n=n-2+1/n$. Use independent offsets $\alpha,\beta$ with density $w(s)=(1-|s|)_+$ on $[-1,1]$. Its integer translates sum to one. Its Fourier transform is $\operatorname{sinc}^2(t)$ with $\operatorname{sinc}(t)=\sin(\pi t)/(\pi t)$, value one at zero.

For $j\in I\cup(I+2n)$ define the vector
$$
 X_j=\sqrt h\sum_{r\in\mathbb Z}(-1)^r
 F(h(j+\alpha+Lr))e^{-2\pi i\beta(j+\alpha+Lr)/L}.
$$
The Fourier matrix in (2) gives
$$
 Y_k=\sqrt h\,e^{2\pi i k\alpha/L}
   \sum_{r\in\mathbb Z}(-1)^r e^{2\pi i r\alpha}
                    \widehat F(h(k+\beta+Lr)).
$$
Indeed $e^{-2\pi i kr}=(-1)^r$ unfolds the sum to $\mathbb Z+1/2+\alpha$. In grid units use Poisson summation with modulation $(k+\beta)/L$ and grid shift $1/2+\alpha$. Its copy $r$ gets phase $(-1)^r e^{2\pi i r\alpha}$ and frequency $((k+\beta)/L+r)/h$ in physical units. One may pair with any fixed vector of $\mathcal H$ first. All series here converge absolutely and uniformly in the offsets by Schwartz decay in Hilbert norm.

Identify $X=(x,a)$ and $Y=(y,b)$. In the squared norm of $X_j$, averaging in $\beta$ kills unequal copies since $\widehat w$ vanishes at nonzero integers. Summing over $j$ and integrating in $\alpha$ gives $\mathbb E\|X\|^2=1$ by the partition of unity. For $Y$ simply exchange the offsets; its common phase at each index has modulus one.
