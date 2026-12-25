"""Matrices with NumPy: multiplication, solving a system, inverse, determinant, eigenvectors."""
import numpy as np
A = np.array([[2.0, 1.0], [1.0, 3.0]]); b = np.array([5.0, 10.0])
print("A @ [1, 2] =", A @ np.array([1.0, 2.0]))
x = np.linalg.solve(A, b)
print("solve 2x + y = 5, x + 3y = 10:  x, y =", x)
print("det(A) =", round(np.linalg.det(A), 6), "  inverse =", np.linalg.inv(A).round(4).tolist())
vals, vecs = np.linalg.eigh(A)
for v, w in zip(vals, vecs.T):
    print(f"eigenvalue {v:.4f}, eigenvector {w.round(4)}, A @ v = {(A @ w).round(4)} = {v:.4f} * v")
B = np.array([[1, 2], [3, 4]]); C = np.array([[0, 1], [1, 0]])
print("B @ C =", (B @ C).tolist(), "  C @ B =", (C @ B).tolist(), "  (order matters)")
