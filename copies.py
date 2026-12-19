"""Exact checks of alias geometry, the discrete countercontrol and exponent."""

from fractions import Fraction as F
from itertools import product
from mpmath import mp


def samples(n):
    L = 4 * n
    residues = set()
    total = 0
    for j2 in range(-2 * n + 1, 2 * n, 2):
        j = F(j2, 2)
        assert (j2 + 2 * n) % L not in residues
        residues.add((j2 + 2 * n) % L)
        for r, s in product((-19, -1, 0, 1, 23), repeat=2):
            for offset in [F(-1, 2), F(2, 7), F(1, 2)]:
                t = -j + offset + L * r
                z = j + 2 * n + offset + L * s
                d = z - t
                assert d.denominator == 1 and d % 2 == 1
                assert abs(t + z) >= 2 * n - 1 and abs(z) >= n
                assert (d % L) - 2 * n == 2 * j
                assert (d - d % L) / L == s - r
                total += 1
    assert residues == set(range(1, L, 2))
    assert (2 * n - 1) ** 2 * (1 - F(1, 4 * n)) ** 2 >= 4 * n * (n - 4)
    return total


def atoms():
    for b in (F(1, 5), F(1, 20), F(1, 128), F(1, 1000)):
        data = [(-F(4, 5), b), (0, 1 - b - b * b), (F(4, 5), b * b)]
        diff = sum(
            p * q for (x, p), (y, q) in product(data, repeat=2) if abs(x - y) >= 1
        )
        assert diff == 2 * b**3
        assert 2 * (1 - b - b * b) > 1 and 3 * F(4, 5) > 2


if __name__ == "__main__":
    atoms()
    print(
        sum(samples(n) for n in (5, 6, 9, 12, 32, 53)),
        "exact pairs and four asymmetric laws",
    )
    mp.dps = 60
    c = mp.quad(lambda t: mp.log(2 * mp.cos(t)), [0, mp.pi / 4])
    assert abs(2 * c - mp.catalan) < mp.mpf("1e-55")
    print("rate", mp.nstr(32 * c / mp.pi, 22))
    for n in [8, 32, 128, 512, 2048]:
        m = 2 * sum(
            mp.log(2 * mp.cospi(mp.mpf(j) / (4 * n))) for j in range(-n + 1, n + 1)
        )
        assert abs(m - 8 * n * mp.catalan / mp.pi) < 1 / n
        print(n, mp.nstr(2 * m / n, 16))
