"""Logistic regression from scratch: sigmoid, log loss, gradient by calculus, gradient descent; compared with sklearn."""
import numpy as np
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(39)
n = 1000
hours = rng.uniform(0, 10, n)                                   # study hours
p_true = 1 / (1 + np.exp(-(-4 + 0.8 * hours)))                  # true model: b0 = -4, b1 = 0.8
passed = (rng.random(n) < p_true).astype(float)
X = np.column_stack([np.ones(n), hours])                       # column of ones for the intercept
w = np.zeros(2); lr = 0.05
def loss(w):
    p = 1 / (1 + np.exp(-X @ w)); return -np.mean(passed * np.log(p) + (1 - passed) * np.log(1 - p))
for step in range(20001):
    if step in (0, 100, 1000, 5000, 20000):
        print(f"step {step:5d}: b0 = {w[0]:7.4f}, b1 = {w[1]:6.4f}, log loss = {loss(w):.5f}")
    p = 1 / (1 + np.exp(-X @ w))
    grad = X.T @ (p - passed) / n                               # derivative of the mean log loss
    w -= lr * grad
sk = LogisticRegression(C=1e9, max_iter=10000).fit(hours[:, None], passed)
print(f"scikit-learn:        b0 = {sk.intercept_[0]:7.4f}, b1 = {sk.coef_[0, 0]:6.4f}")
print(f"P(pass | 6 hours) = 1 / (1 + e^-({w[0]:.3f} + {w[1]:.3f}*6)) = {1 / (1 + np.exp(-(w[0] + 6 * w[1]))):.3f}")
