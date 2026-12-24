"""Logistic regression on simulated churn data: coefficients are log-odds; compare with the truth."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
rng = np.random.default_rng(12); n = 20_000
months = rng.integers(1, 60, n); tickets = rng.poisson(1.5, n)
logit = -1.0 - 0.04 * months + 0.5 * tickets                     # true model
churn = rng.random(n) < 1 / (1 + np.exp(-logit))
X = np.column_stack([months, tickets])
m = LogisticRegression(C=1e6, max_iter=1000).fit(X, churn)
b0, (bm, bt) = m.intercept_[0], m.coef_[0]
print(f"churn rate {churn.mean():.3f} among {n:,} customers")
print(f"intercept {b0:.3f} (true -1.0); months {bm:.4f} (true -0.04); tickets {bt:.3f} (true 0.5)")
print(f"odds ratio per extra support ticket: e^{bt:.3f} = {np.exp(bt):.2f}")
print(f"odds ratio per extra 12 months as customer: e^(12 x {bm:.4f}) = {np.exp(12*bm):.2f}")
p = m.predict_proba(X)[:, 1]
print(f"AUC {roc_auc_score(churn, p):.3f};  P(churn) for 6 months, 4 tickets: {m.predict_proba([[6, 4]])[0,1]:.3f}")
