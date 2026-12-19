# 8. A finite bound and the exponent

Add $\|a\|^2+\|b\|^2$ to both sides of (6) and average. By (7),
$$
 \begin{aligned}
 2 &\le (B+1)\mathbb E(\|a\|^2+\|b\|^2)
                       +(B-1)\mathbb E\langle v,Wv\rangle \\
   &\le (B+1+2n(B-1))(\tau_F+\tau_{\widehat F}).
 \end{aligned}
$$
Since $B=1+2\operatorname{tr}Q$, we have proved
$$
 T(f,g;m)\ge\frac{1}{1+(2n+1)\operatorname{tr}Q},
 \qquad n=\lceil2m^2\rceil+2 .                                \tag{8}
$$
This formula uses the explicit positive matrix (4) and holds for every $m>0$. Normalized Schwartz approximation extends (8) to arbitrary unit inputs: their densities converge in $L^1$ in both representations and hence so do the corresponding product densities. The right side is unchanged in the limit.

By p. 5 and $n=2m^2+O(1)$,
$$
       -\log D_-(m)\le-\log D(m)
                    \le (16G/\pi)m^2+O(\log m).
$$
This is the new direction. Pages 10–15 give the reverse inequality with identical even inputs. There is no assumption that either infimum is attained.

**Why the new step is needed.** Bounding $\mathbb E|\langle a_j,x_{-j}\rangle|$ by taking norms before averaging would discard the cancellation in the periodic copies. Using only an endpoint Cauchy–Schwarz bound can cost the square root of the tail. Either loss would prevent the present argument from giving the sharp exponent.
