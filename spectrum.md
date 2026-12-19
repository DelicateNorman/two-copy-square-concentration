# 5. The reflected pair estimate

Write $Z=\operatorname{diag}(I_d,-I_d)$. Conservation of norm in (1) gives $\|x\|^2-\|y\|^2=\|b\|^2-\|a\|^2$. Thus $WZW=-Z$. Since $W+ZWZ=2\operatorname{diag}(Q,Q)$,
$$
           W^2=I_d+2\operatorname{diag}(Q,Q) W                 \tag{4}
$$
with the identity of the appropriate size. Every eigenvalue satisfies $\lambda^2=1+2q\lambda$ with $0<q\le\|Q\|$, by taking the inner product on a unit eigenvector. Hence
$$
          -1<\lambda\le B:=1+2\|Q\|.
$$
For $-1\le\lambda\le B$, $\lambda^2\le B+(B-1)\lambda$. Consequently
$$
 \|x\|^2+\|y\|^2\le B\left(\|a\|^2+\|b\|^2+
       \sum_{j\in I}(|a_j x_{-j}|+|b_j y_{-j}|)\right).       \tag{5}
$$
The point is that $B$, rather than $B^2$, suffices if we keep the indicated products.

**Rate of $B$.** We have $c_j\le c_{1/2}$: moving one step right from $j\ge1/2$ replaces the cosine at distance $|j-n+1/2|$ by the one at $j+n+1/2$. Also $\sec(2\theta j)\le L$ on $I$. Thus $\|Q\|\le\operatorname{tr}Q\le2n L c_{1/2}^2/K$. A Riemann sum of a smooth function gives
$$
 \log(c_{1/2}^2/K)
  =\frac{16n}{\pi}\int_0^{\pi/4}\log(2\cos t)\,dt+O(\log n)
  =\frac{8G}{\pi}n+O(\log n).
$$
Indeed $\int_0^{\pi/4}\log\cot t\,dt=G$ by $u=\tan t$ and geometric expansion, and the sum of the log sine and cosine integrals is $-(\pi/2)\log2$ by doubling.
