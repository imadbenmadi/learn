"""Floating point: rounding, cancellation and summation order."""
import math
print("0.1 + 0.2       =", repr(0.1 + 0.2))
print("1e16 + 1 - 1e16 =", 1e16 + 1 - 1e16)
print("smallest step above 1.0:", repr(math.nextafter(1.0, 2.0) - 1.0), "(machine epsilon)")
total = 0.0
for _ in range(10_000_000):
    total += 0.1                                   # plain loop: one rounding error per addition
print("adding 0.1 ten million times in a loop:", repr(total))
print("same with math.fsum (exact rounding)  :", repr(math.fsum([0.1] * 10_000_000)))
x = 1e-8
print("(1 - cos x) / x^2 for x = 1e-8, direct:", (1 - math.cos(x)) / x ** 2, "  stable 2 sin^2(x/2)/x^2:", 2 * math.sin(x / 2) ** 2 / x ** 2)
