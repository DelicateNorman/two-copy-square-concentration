# Square tails for two arbitrary inputs · 19 December 2026 UTC

02:28. Reopened [#3369](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369) and [the earlier proof](https://github.com/DelicateNorman/two-copy-square-concentration/blob/9d5967da7afba63893136dcf7d3377a528b7cc22/proof.pdf). The positive secant formula uses a reversal. Removing it, or choosing a different center to compare scalar sums to differences, fails as on p. 10 there.

02:29. Switched the object of the Fourier inequality to the reduced output density. The known Wigner identity [Gröchenig and Nicola, (3.5)](https://arxiv.org/abs/2611.31326v2) suggests using the density at a midpoint to control an off-diagonal entry. Keep the signed Hermitian form before the absolute values on p. 5 of the earlier paper. Take n near 2m²: the midpoint threshold is m/√2. A uniform offset would produce sinc weights without absolute summability; the triangular offset has the same integer zeros and nonnegative summable sinc² weights. This removes the need to vary the mesh. Also found a direct Cauchy–Schwarz proof of the midpoint inequality by crossing one factor between the two columns of a beam splitter. It applies to *unrelated* product inputs, for both quadratures.

02:30. Checked earlier Fourier constants and the dependence on symmetry in the proposal, and the sources on beam-splitter positivity and centered balls. Targeted OpenAlex queries included:

- "cross-ambiguity" square asymptotic optimal concentration time frequency "localization"
- "short-time Fourier transform" "square" "concentration" optimizers two windows leakage exponential rate Gabor
- "Wigner positive" concentration "uncertainty" quadrature tails probability square
- "Wigner" "beam-splitter" "positivity" convolution partial trace interference formula Van Herstraeten Cerf
- "Wigner" "beam splitter" "ambiguity" concentration square homodyne exponent
- "Wigner entropy conjecture and the interference formula in quantum phase space"

02:30–02:31. Drafted the result for two arbitrary product inputs. Reused pp. 3–5 of the proposal up to the spectral estimate, with the trace as an explicit upper bound. Kept the expectation of the signed form. The new choice n=ceil(2m²)+2 makes the entire midpoint strip lie in the tail. The integer vanishing and parity sum of the triangular weights give the bounds directly. Wrote out a second proof of midpoint control for states with nonnegative Wigner function, including Gaussian regularization.

02:31–02:32. Adapted the full construction from the earlier cosine paper. Checked the normalization through the endpoint subtraction and the continuous transform beyond one, the use of floor(m²) for real m, and both probability factors. Averaging the squared scalar tail gives a converse without the earlier parity restriction.

02:32–02:33. Tested 168 kernel entries by two methods. The wrong midpoint gives 84 failures. Checked 360 period-sum averages from direct quadrature and the Fourier formula; detected the missing fractional offset every time. For a separate certificate, placed (6) directly on the original Fourier coordinates. Nine positive-definiteness checks by ball arithmetic; both wrong signs and wrong reflection fail for all sizes.

02:33–02:34. Compiled and checked the 18-page manuscript. Confirmed the two-by-two spectral derivation, the parity projection argument and the change of variables for the output Wigner identity, including its factor two. Expanded the Poisson summation phases. No limit exchange over candidate minimizers is needed. Checked that the result concerns an infimum, not classification of optimizers. See [verification](verification.md) and [test output](check_output.txt).

[Selected, redacted technical excerpts](trace.jsonl) include draft and test timestamps, not a full session transcript. Commands omit machine-specific prefixes. The papers used in the derivation are linked in the manuscript.
