"""Bayesian estimate of a conversion rate: Beta prior + binomial data -> Beta posterior."""
from scipy import stats
a0, b0 = 2, 48                                    # prior belief: about 4 %, weak (worth 50 visits)
print(f"prior Beta({a0}, {b0}): mean {a0/(a0+b0):.3f}, 95% interval {stats.beta.ppf(0.025,a0,b0):.3f}..{stats.beta.ppf(0.975,a0,b0):.3f}")
for visits, conv in ((100, 7), (1_000, 52), (10_000, 480)):
    a, b = a0 + conv, b0 + visits - conv
    lo, hi = stats.beta.ppf([0.025, 0.975], a, b)
    print(f"after {visits:6,d} visits, {conv:4d} conversions: Beta({a}, {b}) mean {a/(a+b):.4f}, "
          f"95% interval {lo:.4f}..{hi:.4f}")
# probability that variant B beats A, by sampling posteriors
import numpy as np
rng = np.random.default_rng(2)
A = rng.beta(a0 + 480, b0 + 10_000 - 480, 200_000); B = rng.beta(a0 + 530, b0 + 10_000 - 530, 200_000)
print(f"A: 480/10,000, B: 530/10,000 -> P(B > A) = {np.mean(B > A):.3f}, expected lift {np.mean(B/A - 1):+.1%}")
