"""PCA from the eigenvectors of a covariance matrix, checked against the SVD."""
import numpy as np
rng = np.random.default_rng(16)
h = rng.normal(170, 8, 500); w = 0.9 * (h - 170) + rng.normal(70, 4, 500)     # height cm, weight kg
X = np.column_stack([h, w]); Xc = X - X.mean(axis=0)
C = Xc.T @ Xc / (len(X) - 1)
vals, vecs = np.linalg.eigh(C); order = vals.argsort()[::-1]; vals, vecs = vals[order], vecs[:, order]
print("covariance matrix:\n", C.round(2))
print("eigenvalues (variance along each axis):", vals.round(2))
print("share of variance on the first axis:", f"{vals[0] / vals.sum():.1%}")
print("first direction (unit vector):", vecs[:, 0].round(4))
U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
print("same from SVD: variances", (S ** 2 / (len(X) - 1)).round(2), " direction", (Vt[0] * np.sign(Vt[0, 0])).round(4))
