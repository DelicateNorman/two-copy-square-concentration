"""Two unrelated incident states. Exact Gaussian formulas vs direct integration."""

import numpy as np

pi = np.pi
rt = np.sqrt(2)
# complex amplitude, width, position, frequency
f = [(1, 1.2, -0.27, 0.6), (0.45 - 0.3j, 0.75, 1.15, -0.4)]
g = [(0.8, 0.85, 0.3, -0.22), (0.5j, 1.4, -1.48, 0.96)]


def fourier(terms):
    return [
        (c * np.exp(-2j * pi * p * x) / np.sqrt(a), 1 / a, p, -x)
        for c, a, x, p in terms
    ]


def values(terms, t):
    return sum(
        c * np.exp(-pi * a * (t - x) ** 2 + 2j * pi * p * t) for c, a, x, p in terms
    )


def overlap(left, right):
    result = 0
    for c, a, x, p in left:
        for e, b, y, q in right:
            w = a + b
            z = (a * x + b * y) / w
            result += (
                c
                * e.conjugate()
                * np.exp(
                    -pi * (a * b * (x - y) ** 2 + (p - q) ** 2) / w
                    + 2j * pi * (p - q) * z
                )
                / np.sqrt(w)
            )
    return result


def output(f, g, t):
    terms = []
    for c, a, x, p in f:
        for e, b, y, q in g:
            w = a + b
            v = rt * x - t
            u = rt * y + t
            center = (a * v + b * u) / w
            amp = (
                c
                * e
                * np.exp(
                    -pi * a * b * (u - v) ** 2 / (2 * w) + 2j * pi * (p - q) * t / rt
                )
            )
            terms.append((amp, w / 2, center, (p + q) / rt))
    return terms


def kernel(f, g, t, z):
    return overlap(output(f, g, t), output(f, g, z)) / (overlap(f, f) * overlap(g, g))


def direct(f, g, t, z):
    grid, weights = np.polynomial.legendre.leggauss(24)
    u = (np.arange(-20, 20)[:, None] + (grid + 1) / 2) / 2

    def phi(t):
        return values(f, (u + t) / rt) * values(g, (u - t) / rt)

    def integrate(x):
        return np.sum(x * weights) / 4

    return integrate(phi(t) * phi(z).conj()) / (
        integrate(abs(values(f, u)) ** 2) * integrate(abs(values(g, u)) ** 2)
    )


if __name__ == "__main__":
    errors = []
    controls = 0
    for a, b in [(f, f), (f, g), (fourier(f), fourier(f)), (fourier(f), fourier(g))]:
        for t in (-2, -1.3, -0.52, 0, 0.37, 1.7, 2.4):
            for z in (-1.8, -0.57, 0, 0.63, 1.13, 2):
                v = kernel(a, b, t, z)
                e = direct(a, b, t, z)
                errors.append(abs(e - v))
                m = (t + z) / 2
                assert abs(e) <= kernel(a, b, m, m).real + 1e-12
                controls += int(abs(e) > kernel(a, b, t + z, t + z).real + 1e-8)
    assert max(errors) < 1e-12 and controls > 10
    print(
        len(errors),
        "entries, worst residual",
        max(errors),
        "failures without the half",
        controls,
    )

    def odd(t):
        return t * np.exp(-pi * t * t)

    assert abs(odd(0.3) * odd(-0.3)) > abs(odd(0)) ** 2
    print(
        "arbitrary pure output in the first excited state violates the midpoint estimate"
    )
