"""Euler's method for dy/dt = 0.5 y (growth), y(0) = 100, up to t = 4; exact 100 e^2."""
import math
exact = 100 * math.exp(0.5 * 4)
for h in (1.0, 0.5, 0.1, 0.01):
    y, t = 100.0, 0.0
    while t < 4 - 1e-12:
        y += h * 0.5 * y; t += h
    print(f"step {h:<5}: y(4) = {y:9.4f}   error {abs(y - exact):8.4f}")
print(f"exact      : y(4) = {exact:9.4f}")
