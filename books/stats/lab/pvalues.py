"""p-values under the null hypothesis, false positives, and power (two-sample t-test, n per group)."""
import numpy as np
from scipy import stats
rng = np.random.default_rng(11); trials = 20_000
a = rng.normal(0, 1, (trials, 50)); b = rng.normal(0, 1, (trials, 50))
p = stats.ttest_ind(a, b, axis=1).pvalue
print("no real difference (null true), 20,000 experiments with n = 50 per group:")
print(f"   share with p < 0.05: {np.mean(p < 0.05):.4f}   p < 0.01: {np.mean(p < 0.01):.4f}")
print("   p-value histogram (deciles):", " ".join(f"{h/trials:.2f}" for h in np.histogram(p, bins=10, range=(0, 1))[0]))
print("real difference of 0.3 standard deviations: power = share of p < 0.05")
for n in (20, 50, 100, 175, 300):
    a = rng.normal(0, 1, (trials, n)); b = rng.normal(0.3, 1, (trials, n))
    pw = np.mean(stats.ttest_ind(a, b, axis=1).pvalue < 0.05)
    print(f"   n = {n:3d} per group: power {pw:.3f}")
