"""Mean vs median vs trimmed mean when one value is wrong (salaries in thousand HUF per month)."""
import numpy as np
from scipy import stats
s = np.array([620, 680, 700, 720, 750, 780, 800, 850, 900, 950])
bad = s.copy(); bad[-1] = 95000                                   # a typo: 95,000 instead of 950
for name, x in (("correct data", s), ("one typo (950 -> 95000)", bad)):
    q1, q3 = np.percentile(x, [25, 75])
    print(f"{name}:")
    print(f"   mean {x.mean():9.1f}   median {np.median(x):6.1f}   10% trimmed mean {stats.trim_mean(x, 0.1):6.1f}")
    print(f"   std  {x.std(ddof=1):9.1f}   IQR {q3 - q1:9.1f}   MAD {stats.median_abs_deviation(x):6.1f}")
