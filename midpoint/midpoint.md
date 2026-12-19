# 2. The output as a vector-valued function

Start with Schwartz $f,g$. In difference and sum coordinates put
$$
 F(t)(u)= f\big((u+t)/\sqrt2\big)\,g\big((u-t)/\sqrt2\big).
$$
This is a unit vector in $L^2(\mathbb R_t;\mathcal H)$ with $\mathcal H=L^2(\mathbb R_u)$. Write $\widehat F$ for its Fourier transform in $t$ alone. For $E=F,\widehat F$ put
$$
 K_E(t,z)=\langle E(z),E(t)\rangle,\qquad
 \rho_E(t)=K_E(t,t)
$$
with the inner product linear in the second entry. The two densities give the output quadrature laws, and
$$
          |K_E(t,z)|\le \rho_E\big((t+z)/2\big).               \tag{1}
$$
**Proof.** For $F$, the diagonal formula is the change of variables for $(X_1-X_2)/\sqrt2$. For the off-diagonal bound split the absolute product under the $u$ integral into the two crossed pairs. The first has squared $L^2$ norm
$$
 \int |f((u+t)/\sqrt2)|^2 |g((u-z)/\sqrt2)|^2\,du
            =\rho_F((t+z)/2)
$$
by replacing $u$ by $u+(t-z)/2$ as integration coordinate. The second pair interchanges $t,z$, giving the same number. Apply Cauchy–Schwarz.

For $\widehat F$, Fourier transformation in the remaining variable $u$ leaves the inner products unchanged. The full transform has the same product formula with $\widehat f,\widehat g$ by orthogonality of the change of variables. This proves both assertions in momentum.

This estimate differs from the usual geometric mean bound on a positive kernel, which uses the two endpoints. No symmetry, reality or relation between $f$ and $g$ was used.
