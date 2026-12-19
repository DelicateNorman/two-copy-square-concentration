"""Average the full phase before taking absolute values."""

import numpy as np
from kernel import f, g, kernel, fourier, pi


def triangular(k):
    x, w = np.polynomial.legendre.leggauss(k)
    y = (1 + x) / 2
    return np.r_[y, -y], np.tile(w * (1 - y) / 2, 2)


def experiment(n, j, alpha, mode):
    a, b = (f, g) if mode == 1 else (fourier(f), fourier(g))
    L = 4 * n
    h = 1 / np.sqrt(L)
    r = np.arange(-3, 4)[:, None]
    s = r.T
    t = h * (-j + alpha + L * r)
    z = h * (j + 2 * n + alpha + L * s)
    K = h * kernel(a, b, t, z)
    sign = (-1.0) ** (r + s)
    delta = (2 * j + 2 * n) / L
    v = delta + s - r
    target = np.sum(sign * K * np.sinc(v) ** 2)
    beta, w = triangular(40)

    def integrate(v):
        u = np.exp(2j * pi * mode * beta[:, None, None] * v)
        return np.sum(w[:, None, None] * u * sign * K)

    direct = integrate(v)
    missing = integrate(s - r)
    # Independent envelope: one diagonal per midpoint.
    ell = np.arange(-6, 7)
    mid = h * (n + alpha + 2 * n * ell)
    rho = kernel(a, b, mid, mid).real
    assert np.min(abs(mid)) >= (n - 1) * h - 1e-12
    envelope = h * np.sum(rho)
    assert abs(direct) <= envelope + 1e-12
    return abs(target - direct), abs(target - missing) > 1e-9


if __name__ == "__main__":
    data = [
        experiment(n, j, alpha, mode)
        for n in [3, 4, 8]
        for j in np.arange(2 * n) - n + 0.5
        for alpha in [-1, -0.62, 0, 0.21, 0.93, 1]
        for mode in [1, -1]
    ]
    err = max(x[0] for x in data)
    count = sum(int(x[1]) for x in data)
    assert err < 1e-12 and count > 100
    print(
        len(data),
        "triangular phase averages, max residual",
        err,
        "missing fractional offset detected in",
        count,
    )
    for n in (3, 4, 8, 12):
        for j in np.arange(2 * n) - n + 0.5:
            v = (2 * j + 2 * n) / (4 * n)
            # Different parity weights from evaluating Parseval at half-step.
            for parity in (0, 1):
                seq = v + parity + 2 * np.arange(-2000, 2001)
                total = np.sum(np.sinc(seq) ** 2)
                assert total <= 1 + 1e-14
                assert abs(total - np.cos(pi * (v + parity) / 2) ** 2) < 3e-5
    print("parity class controls: even and odd copies")
