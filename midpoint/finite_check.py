"""Direct certification on the original Fourier coordinates, without a matrix inverse."""

from flint import acb, acb_mat, arb, ctx

ctx.prec = 256


def position(n, reverse=True, sign=1):
    L = 4 * n
    P = acb_mat(L, L)
    for row in range(2 * n):
        col = 2 * n - 1 - row if reverse else row
        # j=row-n+1/2, so (-1)^n eta_j=(-1)^row
        P[2 * n + row, col] = P[col, 2 * n + row] = arb(sign * (-1) ** row) / 2
    return P


def verify(M):
    d = M.nrows()
    # Hermitian LDL*: a rigorously negative pivot gives a negative direction.
    for i in range(d):
        q = M[i, i]
        assert q.imag.contains(0)
        if q.real < 0:
            return -(i + 1)
        assert q.real > 0
        for j in range(i + 1, d):
            v = M[j, i] / q.real
            for k in range(i + 1, j + 1):
                z = M[j, k] - v * M[i, k]
                M[j, k] = z
                M[k, j] = z.conjugate()
    return d


def trial(n):
    L = 4 * n
    x = list(range(1 - 2 * n, 6 * n, 2))
    F = acb_mat(
        [[(acb(-v * w) / (2 * L)).exp_pi_i() / arb(L).sqrt() for v in x] for w in x]
    )
    FH = F.conjugate().transpose()
    idx = x[: 2 * n]
    trace = arb(0)
    for j in idx:
        c = arb(1)
        for k in idx:
            c *= (arb(j - k) / (2 * L)).cos_pi()
        trace += c**2 * 2 ** (L - 1) / L / (arb(j) / L).cos_pi()
    B = 1 + 2 * trace
    total = acb_mat(L, L)
    outer = acb_mat(L, L)
    for i in range(L):
        total[i, i] = 2
        if i >= 2 * n:
            outer[i, i] = 1

    def residual(P):
        A = outer * (B + 1) + P * (B - 1)
        return verify(A + FH * A * F - total)

    results = [
        residual(position(n)),
        residual(position(n, False)),
        residual(position(n, True, -1)),
    ]
    print(n, *results)
    assert results[0] == L and max(results[1:]) < 0


if __name__ == "__main__":
    print(
        "n, certified pivots, minus first negative pivot index (no reflection, opposite sign)"
    )
    for n in [1, 2, 3, 4, 5, 6, 8, 10, 12]:
        trial(n)
