"""Base rates: a fraud detector with 99% sensitivity and 98% specificity, fraud rate 0.5%."""
import numpy as np
prev, sens, spec = 0.005, 0.99, 0.98
p_pos = sens * prev + (1 - spec) * (1 - prev)
print(f"P(flag) = {sens}*{prev} + {1-spec:.2f}*{1-prev} = {p_pos:.5f}")
print(f"P(fraud | flag) = {sens}*{prev} / {p_pos:.5f} = {sens*prev/p_pos:.3f}")
rng = np.random.default_rng(1); n = 1_000_000
fraud = rng.random(n) < prev
flag = np.where(fraud, rng.random(n) < sens, rng.random(n) < 1 - spec)
print(f"simulation of {n:,} transactions: {fraud.sum():,} frauds, {flag.sum():,} flagged,")
print(f"   of which fraud {(fraud & flag).sum():,} -> share {(fraud & flag).sum() / flag.sum():.3f}")
