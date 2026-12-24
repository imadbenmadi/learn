"""Time series: autocorrelation, seasonal naive forecast, and spurious correlation of random walks."""
import numpy as np
rng = np.random.default_rng(23)
t = np.arange(364)
week = np.array([0.9, 0.95, 1.0, 1.0, 1.1, 1.35, 0.7])            # Mon..Sun pattern
sales = (200 + 0.3 * t) * week[t % 7] + rng.normal(0, 12, t.size)
def acf(x, k):
    x = x - x.mean(); return (x[:-k] * x[k:]).sum() / (x * x).sum()
print("daily sales, 52 weeks: autocorrelation at lag 1 =", f"{acf(sales,1):.2f}, lag 7 = {acf(sales,7):.2f}")
train, test = sales[:336], sales[336:]                             # last 4 weeks held out
mean_f = np.full(28, train.mean())
naive = np.full(28, train[-1])
snaive = np.tile(train[-7:], 4)
mae = lambda f: np.abs(test - f).mean()
print(f"MAE on last 28 days: overall mean {mae(mean_f):.1f}, naive (last day) {mae(naive):.1f}, "
      f"seasonal naive {mae(snaive):.1f}")
n, big = 1000, 0
for _ in range(n):
    a = rng.normal(size=200).cumsum(); b = rng.normal(size=200).cumsum()
    big += abs(np.corrcoef(a, b)[0, 1]) > 0.5
print(f"two independent random walks: |r| > 0.5 in {big / n:.1%} of {n} pairs")
n, big = 1000, 0
for _ in range(n):
    a = np.diff(rng.normal(size=200).cumsum()); b = np.diff(rng.normal(size=200).cumsum())
    big += abs(np.corrcoef(a, b)[0, 1]) > 0.5
print(f"same pairs after differencing:   |r| > 0.5 in {big / n:.1%}")
