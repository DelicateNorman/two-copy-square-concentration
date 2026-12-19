# 4. Positivity by interpolation

Set $\theta=\pi/L$, $\eta_j=(-1)^{j-1/2}$ and
$$
     c_j=\prod_{\ell\in I}\cos\theta(j-\ell),\qquad
     d_j=\prod_{\ell\in I,\ell\ne j}|\sin\theta(j-\ell)|.
$$
Use $\cos\theta t$ here for $\cos(\theta t)$ and likewise for sine. The numbers are positive and even in $j$. Also
$c_j d_j=L/2^{L-1}=K$ by taking all other nodes on the circle (differentiate $z^L-1$ at 1).

Each column of $DA$ is the column formula of $A$ evaluated at $k+2n$ instead of $k$. Interpolate in that argument at the $2n$ points in $I$. The cardinal functions are products of $2n-1$ sines divided by their values at the chosen node: their exponentials have exactly the allowed half-integral indices. Thus
$$
 (CDA)_{jk}
  =\prod_{\ell\ne j}\frac{\sin\theta(k+2n-\ell)}{\sin\theta(j-\ell)}
  =(-1)^{n-1}\eta_j\,\frac{c_k}{d_j\cos\theta(k-j)} .
$$
Multiplying by $D_{kk}=-i\eta_k$ gives
$$
 H_{jk}=(-1)^n i\,\frac{\eta_j c_j\eta_k c_k}{K\cos\theta(k-j)} .
$$
This matrix is symmetric. Since $\eta_{-j}=-\eta_j$, both diagonal blocks of $W$ equal
$$
        Q_{jk}=\frac{\eta_j c_j\eta_k c_k}{K\cos\theta(k+j)} .   \tag{3}
$$
The secant matrix is positive definite. After positive diagonal scaling it is $1/(1-u_j u_k)$ with $u_j=\tan(\theta j)\in(-1,1)$. Expand as a geometric series of positive rank-one matrices; the first $2n$ vectors span by Vandermonde. Congruence gives $Q>0$. Hence $W$ is Hermitian.
