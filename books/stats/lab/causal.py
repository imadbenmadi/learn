"""Confounding: a naive comparison vs regression adjustment vs the randomised truth."""
import numpy as np
import statsmodels.api as sm
rng = np.random.default_rng(24); n = 50_000
engagement = rng.normal(0, 1, n)                                   # confounder
# engaged users are more likely to adopt the feature AND spend more anyway
adopt = rng.random(n) < 1 / (1 + np.exp(-(-1 + 1.5 * engagement)))
spend = 100 + 30 * engagement + 5 * adopt + rng.normal(0, 20, n)   # true effect +5
naive = spend[adopt].mean() - spend[~adopt].mean()
adj = sm.OLS(spend, sm.add_constant(np.column_stack([adopt, engagement]))).fit()
print(f"adopters {adopt.mean():.1%} of {n:,} users;  true effect of the feature: +5.0")
print(f"naive difference adopters - non-adopters:      {naive:+.1f}")
print(f"regression adjusted for engagement:            {adj.params[1]:+.1f}  (SE {adj.bse[1]:.2f})")
r = rng.random(n) < 0.5                                            # randomised experiment
spend_r = 100 + 30 * engagement + 5 * r + rng.normal(0, 20, n)
print(f"randomised experiment, difference in means:    {spend_r[r].mean() - spend_r[~r].mean():+.1f}")
