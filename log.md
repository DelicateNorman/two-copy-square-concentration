# Sum and difference ports · 19 Dec 2026 UTC

02:17. Revisited [the scalar tail in #2935](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf), pp. 6 and 11–12. A bound using intervals of concentration loses information about products of opposite samples. Compared the central and opposite halves of a Fourier matrix at length 4n.

02:18. Inverting the central block gave an imaginary symmetric matrix H of signed products. After reversing indices it becomes a secant kernel of the sum instead of the difference. Tried the resulting Hermitian map W from the two outer blocks to the inner ones. A double precision experiment gave a lower edge near −1 but below −1 at n=8. Need to verify signs, unitarity, conditioning and the exact lower bound independently.

02:19. Converted the reflection constraint to two copies of a state. The sampling method controls large sums of two quadratures, hence also large differences for reflection-symmetric densities. Searched OpenAlex on radar concentration, beam splitters, Wigner and ambiguity concentration and contiguous Fourier submatrices. Read the centered ball result of Gröchenig and Nicola, the fixed-set existence paper of Nicola, Romero and Trapasso, and the condition number result of Shah and Urschel. The rate in the half-size matrix norm occurs already in the latter. Our question is about the difference port; the new inequality uses the reflected products as well as the norm.

02:20. For probability tails rather than pointwise samples, vary the aspect ratio in addition to both fractional offsets. The two time points have an odd integer difference in grid units. This makes the change of variables nonsingular. Bounding multiplicity with the reciprocal of this integer handles all period copies without regularity assumptions.

02:21. Proved positivity by sine interpolation and a Vandermonde expansion. Verified the missing factor 2 in the exponent by tracking the squared densities and probability square root. Used integer N=floor(m²) for the matching family, not floor(m)². Corrected a draft scalar example: the first two relevant sums in the preliminary choice fit in the same interval. Moving the light masses to opposite sides with weights b and b² forces the two events at −1.6 and 0.8.

02:22–02:23. Nine high-precision block tests, maximum matrix defect below 4×10⁻⁶³. The n=8 negative edge is above −1. Compared the transformed and direct period sums for a Gaussian mixture. Checked both changes that remove data from the frequency sum. Tested alias separations and residue recovery in exact arithmetic, including widely separated copies. Compared the product exponent with the integral. Read related free-boundary abstracts; varying the region is distinct from the fixed square.

02:24–02:25. Read back the PDF and corrected the page span of the cosine estimate (the estimate beyond the transition is on p. 6). Separated the product and normalization displays. Fixed a broken display delimiter and rebuilt. Rechecked the assignment of the Wigner and ambiguity squares and the gate at real m. The integral of the squared tail is bounded by the squared uniform translated sum. This also gives sharpness in the symmetric class for that earlier scalar method. Checked the two public catalogues, community list and related GitHub posts, including the separate homodyne tomography problem.

Targeted OpenAlex queries included:

- "ambiguity function" concentration "square" time frequency localization Lieb
- "concentration" "ambiguity functions" uncertainty radar extremizers
- "beam splitter" identical states "concentration" quadrature probability uncertainty
- "Wigner distribution" concentration rectangle Lieb Flandrin conjecture
- "contiguous" Fourier submatrix smallest singular value Catalan constant Barnett
- "quantum" uncertainty "two copies" "difference" position momentum tail probability
- "ambiguity function" "square" "concentration" rectangle Gaussian optimal square radar localization
- "beam splitter" "Wigner" "concentration" "ambiguity function" maximum leakage
- "ambiguity function" "concentration" "convex" Gabor centered squares Groenchenig Nicola
- "time-frequency" "square" ambiguity function  "Lieb" Hermite optimum 2026
- "Wigner" "Catalan" Fourier transform concentration squares uncertainty principle

The [timed record](trace.jsonl) is a selection of redacted technical tool excerpts from the work, including preliminary drafts, not a full transcript. Commands omit machine-specific prefixes. Early code and text may differ from the final files.
