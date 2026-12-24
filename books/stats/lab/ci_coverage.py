"""How often does a 95% confidence interval contain the true mean? z vs t intervals, small samples."""
import numpy as np
from scipy import stats
rng = np.random.default_rng(3); mu, sd, trials = 50.0, 10.0, 100_000
print("  n   z-interval coverage   t-interval coverage   t critical value")
for n in (3, 5, 10, 30, 100):
    x = rng.normal(mu, sd, size=(trials, n)); m = x.mean(1); s = x.std(1, ddof=1); se = s / np.sqrt(n)
    tc = stats.t.ppf(0.975, n - 1)
    cz = np.mean(np.abs(m - mu) <= 1.96 * se); ct = np.mean(np.abs(m - mu) <= tc * se)
    print(f"{n:3d} {100*cz:17.1f} % {100*ct:19.1f} % {tc:17.3f}")
