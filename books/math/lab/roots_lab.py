"""Solve x^2 = 2 (find sqrt 2) by bisection and by Newton's method; count steps to full precision."""
import math
f = lambda x: x * x - 2
lo, hi = 1.0, 2.0
print("bisection:")
for i in range(1, 41):
    mid = (lo + hi) / 2
    if f(lo) * f(mid) <= 0: hi = mid
    else: lo = mid
    if i in (1, 2, 3, 10, 20, 40): print(f"  step {i:2d}: {mid:.15f}  error {abs(mid - math.sqrt(2)):.1e}")
print("Newton (x_new = x - f(x)/f'(x) = x - (x^2 - 2)/(2x)):")
x = 1.0
for i in range(1, 6):
    x = x - f(x) / (2 * x)
    print(f"  step {i}: {x:.15f}  error {abs(x - math.sqrt(2)):.1e}")
