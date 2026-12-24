"""Alert thresholds on a daily metric: 3-sigma on raw data vs robust scores on deseasonalised data."""
import numpy as np
rng = np.random.default_rng(28)
days = 364; t = np.arange(days)
week = np.array([1.0, 1.0, 1.0, 1.0, 1.05, 0.75, 0.70])                # weekend dip
metric = 10_000 * week[t % 7] * (1 + rng.normal(0, 0.03, days))         # e.g. daily orders
incidents = [60, 140, 141, 250, 300]                                    # true problems: -12 % drop
metric[incidents] *= 0.88
metric[200] *= 1.8                                                      # one huge spike in history
truth = np.zeros(days, bool); truth[incidents] = True
spike = np.zeros(days, bool); spike[200] = True
print("rule                               alerts  drops caught  spike caught  false alarms")
def report(name, flag):
    tp = (flag & truth).sum(); sp = (flag & spike).sum(); fp = (flag & ~truth & ~spike).sum()
    print(f"{name:34s} {flag.sum():6d}  {tp:7d} of 5  {'yes' if sp else 'no':>12s}  {fp:12d}")
z = (metric - metric.mean()) / metric.std()
report("raw, |z| > 3 (mean, SD)", np.abs(z) > 3)
report("raw, |z| > 2 (mean, SD)", np.abs(z) > 2)
# remove the weekday pattern: ratio to the median of the same weekday
ratio = metric / np.array([np.median(metric[t % 7 == d]) for d in t % 7])
zr = (ratio - ratio.mean()) / ratio.std()
report("deseasonalised, |z| > 3", np.abs(zr) > 3)
med = np.median(ratio); mad = np.median(np.abs(ratio - med)) * 1.4826
rz = (ratio - med) / mad
report("deseasonalised, robust |z| > 3.5", np.abs(rz) > 3.5)
print(f"spread of deseasonalised ratio: SD {ratio.std():.4f}, MAD-based {mad:.4f} (true noise 0.03)")
