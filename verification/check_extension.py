"""Finite window and convex reduction tests. Requires NumPy."""
import numpy as np


def window_test(L, n):
    w = np.sqrt(2 / (L + 1)) * np.sin(np.pi * np.arange(1, L + 1) / (L + 1))
    A = np.zeros((n + L - 1, n))
    for k, s in enumerate(range(1 - L, n)):
        for j in range(L):
            if 0 <= s + j < n:
                A[k, s + j] = w[j]
    t = 2 * np.pi * np.arange(256) / 256
    mass = abs(np.exp(1j * np.outer(t, np.arange(L))) @ w) ** 2 / len(t)
    U = np.exp(-1j * np.outer(np.arange(n), t))
    assert np.allclose(A.T @ A, (U * mass) @ U.conj().T, atol=1e-12)
    assert np.allclose(np.diag(A.T @ A), 1)
    assert np.sum(A[L - 1:, 0] ** 2) < .99
    assert abs(mass @ np.cos(t) - np.cos(np.pi / (L + 1))) < 1e-12


def reduction_test():
    # L = d, identity branch decoder, bimodal phase density.
    d, branches = 3, 28
    rng = np.random.default_rng(315)
    z = rng.normal(size=(2, branches * d, d))
    V = np.linalg.qr(z[0] + 1j * z[1])[0].reshape(branches, d, d)
    B = V.conj().transpose(0, 2, 1) @ V
    scale = B.trace(axis1=1, axis2=2).real
    C = V / np.sqrt(scale)[:, None, None]
    t = np.arange(256) * (2 * np.pi / 256)
    p = (1 + .8 * np.cos(2 * t)) / len(t)
    phases = np.exp(-1j * np.outer(np.arange(d), t))
    score = abs(C.diagonal(axis1=1, axis2=2) @ phases) ** 2 @ p / d**2
    E = B / scale[:, None, None]
    rows = [np.ones(branches), score]
    for i in range(d):
        if i:
            rows.append(E[:, i, i].real)
        for j in range(i):
            rows.extend([E[:, i, j].real, E[:, i, j].imag])
    A = np.array(rows)
    a = scale / d
    while np.count_nonzero(a) > d*d + 1:
        ix = np.flatnonzero(a)
        v = np.linalg.svd(A[:, ix], full_matrices=True)[2][-1]
        j = np.argmin(np.divide(a[ix], v, out=np.full_like(v, np.inf), where=v > 0))
        a[ix] -= (a[ix[j]] / v[j]) * v
        a[ix[j]] = 0.
    assert a.min() >= -1e-13
    assert np.max(abs(d * np.einsum("s,sij->ij", a, E) - np.eye(d))) < 1e-11
    assert abs(scale @ score - d * a @ score) < 1e-11
    print("Branches", branches, "to", np.count_nonzero(a), "score", scale @ score)


if __name__ == "__main__":
    for length in (2, 5, 13):
        window_test(length, 24)
    reduction_test()
