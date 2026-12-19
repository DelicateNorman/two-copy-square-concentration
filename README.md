# Can asymmetry improve concentration at the difference port?

**Proposed answer: no.** After submitting [#3369](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369) we found a [complete argument](midpoint/proof.pdf) · [reproduction](midpoint/README.md) · [checks](midpoint/verification.md). Applying the signed Fourier estimate to the output and bounding matrix entries by midpoint probabilities gives the sharp rate $16G/\pi$ even for different independent inputs. This is a claim for review.

## Original proposal and sum-port estimates

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST), proposers, equal contributions (50% each): supervision and computing resources.

[12-page proof](proof.pdf) · [Question](result.md) · [Work log](log.md) · [Timed technical excerpts](trace.jsonl) · [Numerical output](check_output.txt)

Measure one output of a balanced beam splitter fed two independent copies of the same pure state. Add the overflow probabilities in the two conjugate homodyne settings at threshold $m/\sqrt2$, using $[X,P]=i/(2\pi)$. How fast can the minimum go to zero? We allow a different input for each real $m$.

For the sum port the negative log of the optimum is $(16G/\pi)m^2+O(\log m)$, with Catalan's constant $G$. At the difference port the same is true for inputs with even position and momentum densities. The unrestricted difference rate lies between $16G/\pi$ and $2\pi$. Is its limsup the former?

- [Optical and phase-space formulations](ports.md). The sum port corresponds to squared Wigner energy and the difference port to squared ambiguity energy, up to the simple changes of coordinates and tail factor on p. 2.
- [Fourier blocks](finite.md), [secant positivity](interpolate.md), [reflected product inequality](spectrum.md). A bound linear in the large matrix norm is essential.
- [Averaging](grids.md), [pair geometry](layers.md), [alias multiplicity](estimate.md). Two shifts and a change of scale recover the continuum bound.
- [Matching pulses](pulse.md) using [the earlier cosine estimate](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf), [limits of the comparison](optimal.md), [second spectral derivation](checks.md), [literature and consequence for scalar tails](sources.md).

## Reproduce

Run in this directory with assertions enabled. Tested with Python 3.12.3, mpmath 1.3.0 and NumPy 2.5.5.

~~~sh
python3 -B blocks.py
python3 -B grid.py
python3 -B copies.py
python3 -B render.py
~~~

- [blocks.py](blocks.py): forms the full shifted Fourier matrix, solves for its two inner blocks and compares the resulting map with the secant formula. Checks Hermiticity, signed norm conservation and both branches of the spectrum with 91 digits. Detects a reversed sign and the failure of the unreflected kernel. The reported defect is the largest of the five matrix residuals, not a rigorous error bound.
- [grid.py](grid.py): transforms a complex sum of shifted and modulated Gaussians directly and by the dual grid at 80 choices of scale and offsets. The independent transforms use finite sums over 33 copies; the residuals are diagnostics. Dropping every noncentral frequency copy or omitting the alternating sign fails every case.
- [copies.py](copies.py): 17,550 pairs in rational arithmetic including both endpoint offsets, plus four exact three-point probability examples. Integrates the smooth logarithmic integrand independently and compares finite cosine sums to the leading term **before** the elementary normalization by $2L$.
- [render.py](render.py): rebuilds the paper using Pandoc and pdfLaTeX with newtxtext, newtxmath, sourcesanspro and the [preamble](layout.tex). The source order is specified in this file.

These scripts check parts of the argument. They do not settle the open question or certify an optimum by sampling. The proof of the estimates is analytic.

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, proof, code, checks and writing; software above, GitHub CLI, arXiv, OpenAlex, DataCite, Black and Poppler. Text and data CC BY 4.0; code Apache-2.0.
