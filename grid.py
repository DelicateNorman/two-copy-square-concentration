"""Off-grid Poisson checks with several significant period copies and a chirp-free Gaussian mixture."""

import numpy as np

pi = np.pi
data = [
    (0.5, 0.23, 0.37, 1.0),
    (1.7, -1.1, 2.2, 1j),
    (0.7, 7.3, -6.4, 0.5 - 0.6j),
    (2.0, -14.2, 15.7, -0.3j),
]


def signal(x):
    return sum(
        c * np.exp(-pi * a * (x - t) ** 2 + 2j * pi * w * x) for a, t, w, c in data
    )


def dual(p):
    return sum(
        c / np.sqrt(a) * np.exp(-pi * (p - w) ** 2 / a - 2j * pi * (p - w) * t)
        for a, t, w, c in data
    )


def evaluate(n, u, alpha, beta):
    L = 4 * n
    h = (1 + u / n) / (2 * np.sqrt(n))
    k = 1 / (L * h)
    j = np.arange(L) - n + 0.5
    r = np.arange(-16, 17)[:, None]
    grid = j + alpha + L * r
    f = signal(h * grid) * np.exp(-2j * pi * beta * grid / L)
    X = np.sqrt(h) * np.sum((-1.0) ** r * f, axis=0)
    Y = np.exp(-2j * pi * np.outer(j, j) / L) @ X / np.sqrt(L)
    coeff = np.sqrt(k) * np.exp(2j * pi * j * alpha / L)
    g = dual(k * (j + beta + L * r)) * np.exp(2j * pi * r * alpha)
    expected = coeff * np.sum((-1.0) ** r * g, axis=0)
    bad = coeff * np.sum(g, axis=0)
    alt = coeff * np.sum((-1.0) ** r * g * (r == 0), axis=0)
    assert np.linalg.norm(expected - Y) < 2e-12
    assert np.linalg.norm(alt - Y) > 0.1
    assert np.linalg.norm(bad - Y) > 0.1
    return np.linalg.norm(expected - Y)


if __name__ == "__main__":
    e = [
        evaluate(n, u, a, b)
        for n in (5, 8, 13, 29, 53)
        for u in (-0.25, 0, 0.12, 0.25)
        for a, b in [(0.5, -0.5), (-0.27, 0.17), (0.123, 0.231), (0.0, 0.0)]
    ]
    print(len(e), "Poisson comparisons; max error", max(e))
    print("Missing sign and dropped-copy controls rejected for all cases.")
