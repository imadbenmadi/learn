"""Stratified vs simple randomisation, and a Thompson-sampling bandit vs a fixed 50/50 test."""
import numpy as np
rng = np.random.default_rng(27)
# --- stratification: users are 30 % heavy (spend ~ 300) and 70 % light (spend ~ 50); true effect +5
n, reps, simple, strat = 400, 2_000, [], []
for _ in range(reps):
    heavy = rng.random(n) < 0.3
    base = np.where(heavy, rng.normal(300, 40, n), rng.normal(50, 15, n))
    t = rng.random(n) < 0.5                                         # simple randomisation
    simple.append((base[t] + 5).mean() - base[~t].mean())
    t = np.zeros(n, bool)                                           # stratified: half of each stratum
    for g in (heavy, ~heavy):
        idx = np.flatnonzero(g); rng.shuffle(idx)
        k = len(idx) // 2 + (len(idx) % 2) * (rng.random() < 0.5)   # odd stratum: coin flip
        t[idx[:k]] = True
    strat.append((base[t] + 5).mean() - base[~t].mean())
print(f"estimated effect (truth +5), {reps:,} experiments of {n} users:")
print(f"   simple randomisation:      mean {np.mean(simple):+.2f}, SD {np.std(simple):5.2f}")
print(f"   stratified by user type:   mean {np.mean(strat):+.2f}, SD {np.std(strat):5.2f}")
# --- bandit: 3 variants with true conversion 4.0 %, 4.4 %, 5.0 %; 30,000 visitors
p = np.array([0.040, 0.044, 0.050]); T, runs = 30_000, 200
lost_fixed, lost_ts, share_best = [], [], []
for _ in range(runs):
    lost_fixed.append(T * (p.max() - p.mean()))                    # equal split for the whole period
    a, b, conv = np.ones(3), np.ones(3), 0
    pulls = np.zeros(3)
    for _ in range(T):
        k = np.argmax(rng.beta(a, b)); r = rng.random() < p[k]
        a[k] += r; b[k] += 1 - r; conv += r; pulls[k] += 1
    lost_ts.append(T * p.max() - (pulls * p).sum()); share_best.append(pulls[2] / T)
print(f"bandit, 3 variants (4.0 / 4.4 / 5.0 %), {T:,} visitors, {runs} runs:")
print(f"   expected conversions lost vs always-best: equal split {np.mean(lost_fixed):.0f}, "
      f"Thompson {np.mean(lost_ts):.0f}")
print(f"   Thompson sampling sent {np.mean(share_best):.0%} of traffic to the best variant")
