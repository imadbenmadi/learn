"""Bootstrap confidence interval for the median order value (skewed data), vs a naive normal interval."""
import numpy as np
rng = np.random.default_rng(21)
orders = np.round(rng.lognormal(mean=9.5, sigma=0.9, size=400))          # order values in HUF, skewed
med = np.median(orders)
boots = np.median(rng.choice(orders, size=(20_000, orders.size), replace=True), axis=1)
lo, hi = np.percentile(boots, [2.5, 97.5])
print(f"400 orders: mean {orders.mean():,.0f} HUF, median {med:,.0f} HUF, max {orders.max():,.0f} HUF")
print(f"bootstrap 95% CI for the median (20,000 resamples): {lo:,.0f} .. {hi:,.0f} HUF")
se = orders.std(ddof=1) / np.sqrt(orders.size)
print(f"normal 95% CI for the mean: {orders.mean() - 1.96*se:,.0f} .. {orders.mean() + 1.96*se:,.0f} HUF")
# coverage check of the bootstrap percentile interval against the known population median
true_median = np.exp(9.5); hits = 0; reps = 400
for _ in range(reps):
    s = rng.lognormal(9.5, 0.9, 400); b = np.median(rng.choice(s, (2000, 400)), axis=1)
    l, h = np.percentile(b, [2.5, 97.5]); hits += l <= true_median <= h
print(f"coverage of the bootstrap interval in {reps} repeated studies: {100*hits/reps:.1f} %")
