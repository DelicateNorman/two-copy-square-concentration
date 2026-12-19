# Sharp tails at the difference port

[Question #3369](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369) · [18-page proof](proof.pdf) · [Research record](log.md) · [Selected technical excerpts](trace.jsonl) · [Output](check_output.txt)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each): supervision and computing resources.

**Answer for review:** the equality in the question holds with a limit. At threshold $m/\sqrt2$ in the output units $[X,P]=i/(2\pi)$, the minimum total tail probability has negative log $(16G/\pi)m^2+O(\log m)$, with Catalan's constant $G$. Here and below “minimum” means the infimum; attainment is not required. This holds even if the two independent inputs are optimized separately. It does not assume a fixed shape or symmetry of position or momentum densities.

## What to check

1. [The exact question](claim.md) and [the output kernel](midpoint.md). The first step pairs opposite factors in the position integral, then uses Fourier transformation of both coordinates for momentum.
2. [Fourier blocks](finite.md), [interpolation](interpolate.md) and [signed finite estimate](spectrum.md). These adapt the [earlier sum-port argument](../proof.pdf). Retain the inner product before averaging.
3. [Two triangular offsets](offset.md), [all midpoint copies](pairing.md) and [explicit lower bound](theorem.md). Here the grid size uses $\lceil 2m^2\rceil+2$. The multiplier of the cross term depends on a fractional shift as well as the copy indices. Its sum at each midpoint is at most one.
4. [Optional extension to all states with nonnegative Wigner function](wigner.md) and [independent checks](audit.md).
5. [Matching example](match.md). The [earlier continuous estimates](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/proof.pdf) are included on pp. 10–14. The product degree uses $\lfloor m^2\rfloor$, including for real thresholds. [Consequences](scope.md) and [attribution](sources.md).

## Reproduce

Run in this directory with assertions enabled. Tested with Python 3.12.3, python-flint 0.9.0 and NumPy 2.5.5.

~~~sh
python3 -B finite_check.py
python3 -B kernel.py
python3 -B average.py
python3 -B render.py
~~~

- [Finite certification](finite_check.py) uses 256-bit complex balls. It forms the difference between the two sides of (6) in original coordinates, checks strict positivity by Hermitian elimination, and reports a negative pivot for both sign and reflection mutations. See [details](verification.md).
- [Kernel checks](kernel.py) compare 168 Gaussian matrix entries computed by completing the square and by numerical integration. Both equal and unequal input pairs are included, in both quadratures.
- [Phase checks](average.py) compare the triangular offset integral with the analytic sum in (7) for 360 cases, and check the split into odd and even copies independently. Neither of the latter two programs is an interval proof.
- [Build](render.py) requires Pandoc, pdfLaTeX, [the shared layout](../layout.tex) and its LaTeX packages. This command is optional. The script gives the source order of all eighteen pages.

No platform checker. The proof is analytic. Tools: OpenAI Codex (gpt-6.3-astra xhigh) for derivation, coding, tests, references and writing; software above plus Black, Poppler, OpenAlex, DataCite, arXiv and GitHub CLI. Text and data CC BY 4.0; code Apache-2.0.
