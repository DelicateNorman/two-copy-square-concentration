"""Independent finite Fourier solve, eigenvalue and sign checks."""

from mpmath import mp

mp.dps = 91


def trial(n):
    L = 4 * n
    indices = [mp.mpf(1) / 2 + j - n for j in range(L)]
    F = mp.matrix(L, L)
    for j, v in enumerate(indices):
        for k, t in enumerate(indices):
            F[j, k] = mp.expjpi(-2 * v * t / L) / mp.sqrt(L)
    l = 2 * n
    A = F[:l, :l]
    B = F[:l, l:]
    C = F[l:, :l]
    E = F[l:, l:]
    # Direct solution from the entire DFT. No interpolation.
    R = C**-1
    U = -R * E
    V = A * U + B
    Y = A * R
    S = mp.matrix(L, L)
    S[:l, :l], S[:l, l:], S[l:, :l], S[l:, l:] = U, R, V, Y
    T = mp.matrix(L, L)
    for i in range(L):
        k = l * (i // l) + l - 1 - i % l
        T[i, :] = S[k, :] * ((-1) ** (n + 1) * mp.j * mp.expjpi(-indices[k % l]))
    q = T[:l, :l]
    Z = mp.diag([1] * l + [-1] * l)
    w = [mp.fprod(mp.cospi(mp.mpf(i - j) / L) for j in range(l)) for i in range(l)]
    exact = mp.matrix(l, l)
    for i in range(l):
        for j in range(l):
            exact[i, j] = (
                (-1) ** (i + j)
                * w[i]
                * w[j]
                * mp.power(2, L - 1)
                / L
                / mp.cospi((indices[i] + indices[j]) / L)
            )
    err = max(
        mp.norm(q - exact),
        mp.norm(T[l:, l:] - exact),
        mp.norm(T - T.H),
        mp.norm(T * Z * T + Z),
        mp.norm(F * F.H - mp.eye(L)),
    )
    assert err < mp.mpf("1e-46")
    a = mp.eighe((T + T.H) / 2, eigvals_only=True)
    b = mp.eighe((q + q.H) / 2, eigvals_only=True)
    assert b[0] > 0 and a[0] > -1 and a[L - 1] <= 1 + 2 * b[l - 1]
    for k in range(l):
        for i in [k, l + k]:
            assert abs(
                a[i] - b[k] - (-1 if i < l else 1) * mp.sqrt(1 + b[k] ** 2)
            ) < mp.mpf("1e-42")
    assert -a[L - 1] < -1
    assert 1 - mp.sec(mp.pi / L) ** 2 < 0
    print(
        n,
        "defect",
        mp.nstr(err, 4),
        "min+1",
        mp.nstr(a[0] + 1, 10),
        "max",
        mp.nstr(a[L - 1], 10),
    )


if __name__ == "__main__":
    for n in [1, 2, 3, 4, 7, 8, 10, 13, 16]:
        trial(n)
