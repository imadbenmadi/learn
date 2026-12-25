"""Least squares three ways (normal equations, QR, lstsq) and what bad conditioning does."""
import numpy as np
rng = np.random.default_rng(37)
x = rng.uniform(0, 10, 50); y = 2.0 + 0.5 * x + rng.normal(0, 0.5, 50)
X = np.column_stack([np.ones_like(x), x])
b_normal = np.linalg.solve(X.T @ X, X.T @ y)
Q, R = np.linalg.qr(X); b_qr = np.linalg.solve(R, Q.T @ y)
b_ls = np.linalg.lstsq(X, y, rcond=None)[0]
print("intercept, slope via normal equations:", b_normal.round(6))
print("                 via QR              :", b_qr.round(6))
print("                 via lstsq           :", b_ls.round(6))
print(f"condition number of X: {np.linalg.cond(X):.1f}, of X^T X: {np.linalg.cond(X.T @ X):.1f}")
xs = np.linspace(0, 1, 30); V = np.vander(xs, 12, increasing=True)
print(f"polynomial degree 11 design: cond(V) = {np.linalg.cond(V):.2e}, cond(V^T V) = {np.linalg.cond(V.T @ V):.2e}")
