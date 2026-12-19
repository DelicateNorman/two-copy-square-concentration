# 17. Independent checks

**Signs.** Write $W$ in blocks $[Q,U;U^*,Q]$. From $WZW=-Z$ we get $UU^*=U^*U=I_d+Q^2$ and $UQ=QU$. On each eigenspace of $Q$ we may diagonalize $U$. The resulting two-by-two blocks give both eigenvalues $q\pm\sqrt{1+q^2}$ for each eigenvalue $q$ of $Q$. This checks the lower spectral edge without taking a determinant of the large matrix.

We also checked (6) directly in the original Fourier coordinates for nine sizes by 256-bit ball arithmetic. Reversing its sign on the reflected term, or dropping the reflection but leaving its multipliers in place, gives a strictly negative pivot in the corresponding test at every one of those sizes.

**Two alias classes.** The total weight at fixed $\ell=r+s$ on p. 7 is exactly $\cos^2(\pi\delta/2)$ for even $\ell$ and $\sin^2(\pi\delta/2)$ for odd $\ell$. Indeed, restrict the Fourier series Parseval argument to the projections onto the two eigenspaces of translation by half a period. On the first half interval the function and its translate differ by the factor $e^{\pi i\delta}$, on the second by its inverse. Either class is bounded by one even if $\delta$ approaches an endpoint.

**Scope of (1).** The midpoint estimate fails for general single-mode outputs: an odd wavefunction can vanish at zero and have nonzero values at an opposite pair. The output hypotheses therefore matter. We do not treat general entangled inputs.

**Sharpness on p. 9.** For Schwartz product inputs the output Wigner function is $2|\mathcal A_{f,g}(\sqrt2 p,-\sqrt2 x)|^2$: substitute $(u\pm t/2)/\sqrt2$ for the two integration coordinates in the formula on p. 9. This extends by $L^2$ approximation (the ambiguity functions converge in $L^2$ and uniformly). Thus our matching outputs are Wigner positive.
