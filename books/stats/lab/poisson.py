"""Orders per minute: observed counts vs the Poisson distribution with the same mean."""
import numpy as np
from scipy import stats
rng = np.random.default_rng(9)
times = np.sort(rng.uniform(0, 600, 1800))             # 1,800 independent orders in 600 minutes
counts = np.bincount(times.astype(int), minlength=600)
lam = counts.mean()
print(f"mean {lam:.2f} orders/minute, variance {counts.var(ddof=1):.2f} (Poisson: variance = mean)")
print(" k  observed minutes  Poisson expected")
for k in range(0, 9):
    print(f"{k:2d} {np.sum(counts == k):12d} {600 * stats.poisson.pmf(k, lam):17.1f}")
print(f"P(at least 8 orders in a minute) = {stats.poisson.sf(7, lam):.4f}  -> about {600*stats.poisson.sf(7, lam):.1f} minutes per 10 h")
