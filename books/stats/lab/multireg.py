"""Multiple regression: confounding changes a coefficient; collinearity inflates standard errors."""
import numpy as np
import statsmodels.api as sm
rng = np.random.default_rng(21); n = 500
area = rng.uniform(30, 120, n)
dist = rng.uniform(1, 15, n)                                      # km from centre
age = rng.uniform(0, 60, n)
# large flats tend to be further out: area and distance are correlated
dist = np.clip(dist + 0.08 * (area - 75), 0.5, None)
price = 20 + 0.9 * area - 2.5 * dist - 0.15 * age + rng.normal(0, 8, n)
def fit(cols, names):
    m = sm.OLS(price, sm.add_constant(np.column_stack(cols))).fit()
    s = "  ".join(f"{k} {b:+.3f} (SE {e:.3f})" for k, b, e in zip(names, m.params[1:], m.bse[1:]))
    return m, s
m1, s1 = fit([area], ["area"]); print("price ~ area:              ", s1, f" R2 {m1.rsquared:.3f}")
m2, s2 = fit([area, dist, age], ["area", "dist", "age"])
print("price ~ area + dist + age:  ", s2.split("  dist")[0]); print("   ", "dist" + s2.split("  dist")[1], f" R2 {m2.rsquared:.3f}")
print(f"corr(area, dist) = {np.corrcoef(area, dist)[0,1]:.2f}  (true: area +0.9, dist -2.5, age -0.15)")
rooms = area / 25 + rng.normal(0, 0.15, n)                        # nearly redundant with area
m3, s3 = fit([area, rooms, dist, age], ["area", "rooms", "dist", "age"])
X = np.column_stack([area, rooms, dist, age]); Xc = sm.add_constant(X)
from statsmodels.stats.outliers_influence import variance_inflation_factor as vif
print("adding rooms (corr with area", f"{np.corrcoef(area, rooms)[0,1]:.3f}):", s3.split("  dist")[0])
print("   VIF area", f"{vif(Xc,1):.1f}", " rooms", f"{vif(Xc,2):.1f}", " dist", f"{vif(Xc,3):.1f}", " age", f"{vif(Xc,4):.1f}")
