"""Kaplan-Meier by hand on censored churn data; why naive averages of observed tenure mislead."""
import numpy as np
rng = np.random.default_rng(25); n = 2_000
true_t = rng.weibull(1.3, n) * 20                           # months until churn (true, unobserved)
start = rng.uniform(0, 24, n)                               # signed up during the last 24 months
follow = 24 - start                                         # months observed until today
time = np.minimum(true_t, follow); event = true_t <= follow # event = churn observed; else censored
print(f"{n:,} customers, churn observed for {event.sum():,}, censored (still active) {(~event).sum():,}")
print(f"naive mean tenure of churned customers only: {time[event].mean():5.1f} months")
print(f"naive mean of all observed times:            {time.mean():5.1f} months")
order = np.argsort(time); t_sorted, e_sorted = time[order], event[order]
at_risk, S, curve = n, 1.0, []
for t, e in zip(t_sorted, e_sorted):
    if e: S *= 1 - 1 / at_risk                              # Kaplan-Meier step at each churn
    at_risk -= 1; curve.append((t, S))
ts = np.array([c[0] for c in curve]); Ss = np.array([c[1] for c in curve])
def S_at(m): return Ss[ts <= m][-1]
med_km = ts[np.argmax(Ss <= 0.5)]
med_true = 20 * np.log(2) ** (1 / 1.3)
print(f"Kaplan-Meier: S(6) = {S_at(6):.3f}, S(12) = {S_at(12):.3f}, median {med_km:.1f} months")
print(f"truth:        S(6) = {np.exp(-(6/20)**1.3):.3f}, S(12) = {np.exp(-(12/20)**1.3):.3f}, median {med_true:.1f} months")
