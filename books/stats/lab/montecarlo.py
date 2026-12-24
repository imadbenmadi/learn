"""Monte Carlo: revenue-plan risk from uncertain inputs, and the 1/sqrt(N) accuracy of simulation."""
import numpy as np
rng = np.random.default_rng(26); N = 200_000
visits = rng.normal(1_000_000, 80_000, N)                  # quarterly visits, uncertain
conv = rng.beta(40, 960, N)                                 # conversion around 4 %, uncertain
basket = rng.lognormal(np.log(15_000), 0.10, N)             # average basket (HUF), uncertain
revenue = visits * conv * basket / 1e6                      # million HUF
point = 1_000_000 * 0.04 * 15_000 / 1e6
print(f"plug-in point estimate: {point:,.0f} million HUF")
print(f"simulated mean {revenue.mean():,.0f}, median {np.median(revenue):,.0f}, "
      f"5th-95th percentile {np.percentile(revenue, 5):,.0f} .. {np.percentile(revenue, 95):,.0f}")
print(f"P(revenue < target 550) = {np.mean(revenue < 550):.3f}")
print("re-estimating that probability with N simulations, 200 repeats each:")
for n in (100, 1_000, 10_000, 100_000):
    est = [np.mean(rng.choice(revenue, n) < 550) for _ in range(200)]
    print(f"   N = {n:7,d}: SD of the estimate {np.std(est):.4f}, theory {np.sqrt(0.357 * 0.643 / n):.4f}")
