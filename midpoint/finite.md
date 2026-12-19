# 3. A map between the two halves

Take $n\ge1$ integral, $L=4n$ and
$$
       I=\{-n+1/2,-n+3/2,\ldots,n-1/2\}.
$$
Use the unitary Fourier matrix $L^{-1/2}e^{-2\pi i jk/L}$ with both indices ordered as $I,I+2n$. Row orthogonality is a geometric sum. Let $J$ reverse $I$, put $D_{jj}=e^{-\pi i j}$ diagonal and write $A$ for the block on $I$. Then $D^2=-I_d$ with $I_d$ the identity, and
$$
          \binom{y}{b} =
  \begin{pmatrix}A&DA\\ AD&DAD\end{pmatrix}\binom{x}{a} .       \tag{2}
$$
The extra corner factor $e^{-2\pi i(2n)^2/L}$ is one. $A$ is invertible: a Vandermonde matrix with distinct nodes, up to column phases and normalization. Put
$$
                C=A^{-1},\qquad H=CDAD .
$$
Then
$$
             D x=-Ha+Cb,\qquad
             D y=-C^*a-H^{\mathsf T}b.                        \tag{3}
$$
The first follows from the lower row. In the second, substitution gives $DAD^{-1}C=-H^{\mathsf T}$ on $b$ by symmetry of $A,C$. For $b=0$ the adjoint of (2) gives $a=(DA)^*y$, proving the other coefficient.

Define $v=(a,b)^{\mathsf T}$ in block notation, and
$$
 Wv=(-1)^{n+1}i\binom{JDx}{JDy}.
$$
This is a linear map on the whole space since $a,b$ are arbitrary. Its off-diagonal blocks are mutually adjoint by (3), since $J$ commutes with $C$ ($A$ is unchanged by reversing both indices). The diagonal blocks are the crucial ones.
