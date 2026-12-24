"""Multiple comparisons: testing 20 metrics where nothing is really different."""
import numpy as np
from scipy import stats
rng = np.random.default_rng(5); experiments, metrics, n = 5_000, 20, 200
a = rng.normal(0, 1, (experiments, metrics, n)); b = rng.normal(0, 1, (experiments, metrics, n))
p = stats.ttest_ind(a, b, axis=2).pvalue
print(f"{experiments:,} A/A experiments, {metrics} metrics each, no true differences:")
print(f"   at least one metric with p < 0.05:            {np.mean((p < 0.05).any(axis=1)):.3f}  (theory 1 - 0.95^20 = {1-0.95**20:.3f})")
print(f"   with Bonferroni (p < 0.05/20 = 0.0025):       {np.mean((p < 0.05 / metrics).any(axis=1)):.3f}")
ps = np.sort(p, axis=1); thr = 0.05 * np.arange(1, metrics + 1) / metrics
bh = np.array([(row <= thr).any() for row in ps])
print(f"   with Benjamini-Hochberg (FDR 5 %):            {np.mean(bh):.3f}")
