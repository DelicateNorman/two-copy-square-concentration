# 11. Checks and a second derivation

**Spectrum.** Write $W$ in blocks as $[Q,U;U^*,Q]$. In $WZW=-Z$, the diagonal blocks give
$$
        UU^*=U^*U=I_d+Q^2
$$
and the off-diagonal equations say that $U$ commutes with $Q$. Hence $U$ is normal and diagonalizable in each eigenspace of $Q$. For each eigenvalue $q$ of $Q$, a paired two-by-two Hermitian block gives the two eigenvalues
$$
                  q\pm\sqrt{1+q^2}
$$
of $W$. This independently checks the signs in the spectral step. Reversing the global sign of $W$ would violate the lower bound already at $n=1$.

**Order of magnitude.** From $\log(c_{1/2}^2/K)$ on p. 5, a diagonal entry gives a matching lower estimate on $\log\|Q\|$ up to $O(\log n)$. Equivalently $\|C\|=\sqrt{1+\|Q\|^2}$ by the expression for $U$ and unitarity of $J$. The large matrix norm agrees in exponential order with the condition number of a contiguous half-size Fourier block since $1/\sqrt2\le\|A\|\le1$, by a column norm and unitarity.

**Scaling.** At $n=8$ the smaller edge of the computed spectrum is about $-1+1.22\cdot10^{-7}$ while the upper edge exceeds $10^7$. Inverting an ill-conditioned matrix at ordinary precision can give an apparent violation. Our tests solve directly from the four blocks of the full transform at 91-digit precision and compare with the interpolation formula. The numerical agreement, including phase and copy controls for shifted Gaussian sums, does not establish uniform estimates; those come from pp. 3–8.
