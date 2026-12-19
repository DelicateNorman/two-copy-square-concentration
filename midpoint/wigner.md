# 9. A more general output bound

In fact (8) bounds the sum of tails at $R=m/\sqrt2$ for **any** one-mode density operator with nonnegative Wigner function. First take a state with a purification $F$ Schwartz in the measured coordinate with values in a Hilbert space. Write its Wigner function as
$$
 \mathcal W(x,p)=\int K_F(x+t/2,x-t/2)e^{-2\pi i pt}\,dt .
$$
If nonnegative, Fourier inversion gives (1) by the triangle inequality. The Wigner function of the Fourier-transformed state is $\mathcal W(-p,x)$ in variables $(x,p)$ by substitution, giving the other half of (1). Thus pp. 3–8 apply verbatim.

For completeness let $\rho$ be an arbitrary such state and $\gamma>0$. Multiply its purification first in momentum and then in position by $e^{-\gamma t^2}$ in the respective coordinate, then normalize. This gives Schwartz vectors: the first step smooths in position with bounded derivatives of every order by Cauchy–Schwarz, and the second gives rapid decay. The vector converges in norm as $\gamma\downarrow0$ by strong convergence of both contractions. A purification exists by the spectral decomposition, with components $\sqrt{\lambda_i}\psi_i$ for the eigenpairs of $\rho$.

Nonnegativity is preserved. Multiplication in position multiplies the kernel at $x\pm t/2$ by $e^{-2\gamma x^2}e^{-\gamma t^2/2}$, so it convolves in momentum with a positive Gaussian and multiplies by a positive function of position. The other step follows by rotation. These identities hold in $L^2$ for Hilbert–Schmidt kernels by Plancherel and density, so almost everywhere positivity suffices. Pass to the limit in the two tail probabilities by norm convergence. This extension is not required for the product-input proof.
