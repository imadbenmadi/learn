"""Simple linear regression by the formulas, checked against numpy; residual diagnostics."""
import numpy as np
rng = np.random.default_rng(4)
area = rng.uniform(30, 120, 60).round()                       # flat size in m^2
price = 15 + 0.9 * area + rng.normal(0, 8, 60)                # price in million HUF
xb, yb = area.mean(), price.mean()
sxy = ((area - xb) * (price - yb)).sum(); sxx = ((area - xb) ** 2).sum()
b1 = sxy / sxx; b0 = yb - b1 * xb
pred = b0 + b1 * area; res = price - pred
sse = (res ** 2).sum(); sst = ((price - yb) ** 2).sum(); r2 = 1 - sse / sst
se_b1 = np.sqrt(sse / (60 - 2) / sxx)
print(f"x mean {xb:.2f}, y mean {yb:.2f}, Sxy {sxy:,.1f}, Sxx {sxx:,.1f}")
print(f"slope b1 = Sxy / Sxx = {b1:.4f}   intercept b0 = y mean - b1 x mean = {b0:.3f}")
print(f"numpy.polyfit gives: slope {np.polyfit(area, price, 1)[0]:.4f}, intercept {np.polyfit(area, price, 1)[1]:.3f}")
print(f"R^2 = 1 - SSE/SST = 1 - {sse:,.0f}/{sst:,.0f} = {r2:.3f};  SE(b1) = {se_b1:.4f};  95% CI b1: "
      f"{b1 - 2.002*se_b1:.3f} .. {b1 + 2.002*se_b1:.3f}")
print(f"residuals: mean {res.mean():.2e}, sd {res.std(ddof=2):.2f} (true noise sd 8)")
print(f"prediction for 75 m2: {b0 + b1*75:.1f} million HUF")
