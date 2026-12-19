# How different are the two output ports?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026

Send two independent copies of a normalized pure state $f\in L^2(\mathbb R)$ through a balanced beam splitter. Use $[X,P]=i/(2\pi)$ and $\widehat f(p)=\int f(x)e^{-2\pi ipx}dx$ in the Plancherel sense. For a radius $m>0$ define
$$
 T_\pm(f,m)=\Pr(|X_1\pm X_2|\ge m)+\Pr(|P_1\pm P_2|\ge m)
$$
using independent draws from $|f|^2$ in the first term, from $|\widehat f|^2$ in the second. These are separate homodyne settings on fresh copies. The threshold in the output quadrature is $m/\sqrt2$. Put $D_\pm(m)=\inf_f T_\pm(f,m)$ and let $D_{\rm sym}$ restrict the minus infimum to states whose two densities are even. States may depend on $m$.

**Theorem.** With $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$,
$$
 \begin{aligned}
 -\log D_+(m)&=\frac{16G}{\pi}m^2+O(\log m),\\
 -\log D_{\rm sym}(m)&=\frac{16G}{\pi}m^2+O(\log m).
 \end{aligned}
$$
For general states we have
$$
 \frac{16G}{\pi}\le\liminf_{m\to\infty}\frac{-\log D_-(m)}{m^2}
 \le\limsup_{m\to\infty}\frac{-\log D_-(m)}{m^2}\le 2\pi .
$$
**Question.** Is the last limsup $16G/\pi$? Equivalently, does allowing asymmetric input densities leave the sharp exponential rate unchanged?

Our proof of the sum law couples the two representations on a finite grid. A positive matrix appears only after reflection. This is the obstruction to applying that proof directly to the difference port.
