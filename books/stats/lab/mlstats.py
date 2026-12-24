"""Bias-variance in practice: polynomial degree vs training, test and 5-fold CV error; ridge shrinkage."""
import numpy as np
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import cross_val_score
rng = np.random.default_rng(27)
f = lambda x: np.sin(2 * x) + 0.5 * x
x = rng.uniform(0, 3, 40); y = f(x) + rng.normal(0, 0.3, 40)
xt = rng.uniform(0, 3, 2000); yt = f(xt) + rng.normal(0, 0.3, 2000)
print("degree  train RMSE  test RMSE  5-fold CV RMSE      (noise SD 0.30)")
for d in (1, 3, 5, 9, 15):
    m = make_pipeline(PolynomialFeatures(d), StandardScaler(), LinearRegression()).fit(x[:, None], y)
    tr = np.sqrt(np.mean((m.predict(x[:, None]) - y) ** 2)); te = np.sqrt(np.mean((m.predict(xt[:, None]) - yt) ** 2))
    cv = np.sqrt(-cross_val_score(m, x[:, None], y, cv=5, scoring="neg_mean_squared_error").mean())
    print(f"{d:6d}  {tr:10.3f}  {te:9.3f}  {cv:14.3f}")
print("degree 15 with ridge penalty alpha:")
for a in (1e-6, 1e-3, 1e-1, 1.0, 10.0):
    m = make_pipeline(PolynomialFeatures(15), StandardScaler(), Ridge(alpha=a)).fit(x[:, None], y)
    te = np.sqrt(np.mean((m.predict(xt[:, None]) - yt) ** 2)); w = np.abs(m[-1].coef_).sum()
    print(f"   alpha {a:8.0e}: test RMSE {te:.3f}, sum |coefficients| {w:10.1f}")
