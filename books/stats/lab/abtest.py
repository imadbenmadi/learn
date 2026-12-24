"""A/B testing: required sample size, and the cost of peeking at p-values every day."""
import numpy as np
from scipy import stats
p0, lift = 0.040, 0.10                                   # 4.0 % conversion, hoping for +10 % relative (4.4 %)
p1 = p0 * (1 + lift); za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.80)
pbar = (p0 + p1) / 2
n = (za * np.sqrt(2 * pbar * (1 - pbar)) + zb * np.sqrt(p0 * (1 - p0) + p1 * (1 - p1))) ** 2 / (p1 - p0) ** 2
print(f"baseline {p0:.1%}, target {p1:.2%}: n per group for 80 % power at alpha 0.05 = {np.ceil(n):,.0f}")
rng = np.random.default_rng(8); sims, days, per_day = 4_000, 20, int(np.ceil(n / 20))
false_fixed = false_peek = 0
for _ in range(sims):                                    # A/A test: both arms 4.0 %
    ca = rng.binomial(per_day, p0, days).cumsum(); cb = rng.binomial(per_day, p0, days).cumsum()
    nn = per_day * np.arange(1, days + 1)
    pa, pb = ca / nn, cb / nn; pp = (ca + cb) / (2 * nn)
    z = (pb - pa) / np.sqrt(pp * (1 - pp) * 2 / nn)
    pv = 2 * stats.norm.sf(np.abs(z))
    false_fixed += pv[-1] < 0.05; false_peek += (pv < 0.05).any()
print(f"A/A simulation, {sims:,} tests over {days} days ({per_day:,} users per arm per day):")
print(f"   look once at the planned end:      false positive rate {false_fixed / sims:.3f}")
print(f"   stop the first day p < 0.05:       false positive rate {false_peek / sims:.3f}")
