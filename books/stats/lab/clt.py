"""Central limit theorem: means of samples from a skewed (exponential) distribution."""
import numpy as np
from scipy import stats
rng = np.random.default_rng(7); mu = sigma = 1.0          # exponential with mean 1 has sd 1
print("  n   mean of means   sd of means   sigma/sqrt(n)   skewness  P(z<-1.96)  P(z>1.96)")
for n in (1, 2, 5, 30, 100):
    means = rng.exponential(1.0, size=(200_000, n)).mean(axis=1)
    z = (means - mu) / (sigma / np.sqrt(n))
    print(f"{n:3d} {means.mean():14.4f} {means.std():13.4f} {sigma/np.sqrt(n):15.4f} {stats.skew(means):10.3f} {np.mean(z < -1.96):11.4f} {np.mean(z > 1.96):10.4f}")
print("normal distribution: skewness 0, each tail 0.0250")
