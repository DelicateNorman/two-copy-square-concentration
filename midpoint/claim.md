# Sharp tails at the difference port

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / [Proposal #3369](https://github.com/OpenRSI-Foundation/physics-commons/issues/3369)

Take unit vectors $f,g\in L^2(\mathbb R)$ for two independent modes, with $[X,P]=i/(2\pi)$ and $\widehat f(p)=\int f(x)e^{-2\pi ipx}\,dx$ in the Plancherel sense. With independent draws from $|f|^2,|g|^2$ in position and from $|\widehat f|^2,|\widehat g|^2$ in a separate momentum experiment, write
$$
 T(f,g;m)=\Pr(|X_1-X_2|\ge m)+\Pr(|P_1-P_2|\ge m).
$$
This is the sum of the two homodyne tails at output threshold $m/\sqrt2$ on the difference port of a balanced beam splitter. Put
$$
 D(m)=\inf_{f,g} T(f,g;m),\qquad D_-(m)=\inf_f T(f,f;m).
$$
The inputs may vary with the real number $m>0$.

**Theorem.** For Catalan's constant $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$,
$$
 \begin{aligned}
 -\log D(m)&=\frac{16G}{\pi}m^2+O(\log m),\\
 -\log D_-(m)&=\frac{16G}{\pi}m^2+O(\log m)
                         \qquad (m\to\infty).
 \end{aligned}
$$
Thus the proposed equality holds, with a limit. Neither asymmetry nor different independent inputs improve the exponent.

The key is to apply the finite Fourier estimate to the **output**, keeping its signed quadratic form. For this state a matrix entry is controlled by the probability density at the midpoint. Reflection now puts that midpoint in the tail for every contributing pair.
