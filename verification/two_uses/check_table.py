"""Independent real Gram matrix check for the stored 288-level shift table."""
import numpy as np
from shifts import calc

n, d, t = 288, 24, 12
f = np.loadtxt("shifts-288.txt", dtype=int)
assert f.shape == (t, t)
assert f.min() >= 0 and f.max() < d
i, j = np.indices((n, n))
colors = (i // t + j // t + f[i % t, j % t]) % d
I = np.eye(n)
avg = np.zeros((2*n,2*n))
for k in range(d):
    A = (colors == k)
    assert (A.sum(axis=0) == t).all() and (A.sum(axis=1) == t).all()
    C = A / t
    G = np.block([[I, C], [C.T, I]])
    s, v = np.linalg.eigh(G)
    assert s.min() > -1e-11
    root = (v * np.sqrt(np.where(s > 1e-11, s, 0))) @ v.T
    np.testing.assert_allclose(root @ root, G, atol=1e-10, rtol=0)
    avg += root / d
score = (1 + np.linalg.norm(avg)**2 / n + 1/d) / 4
np.testing.assert_allclose(score, calc(d, f)[1], atol=1e-10, rtol=0)
assert score > 0.75
print(f"N={n}, d={d}, average of 24 real 576 by 576 Gram roots, F={score:.12f}")
