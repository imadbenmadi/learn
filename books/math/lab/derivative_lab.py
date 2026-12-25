"""A derivative is a limit of slopes: (f(x+h) - f(x)) / h for shrinking h, here for f(x) = x^2 at x = 3."""
f = lambda x: x ** 2
for h in (1, 0.1, 0.01, 0.001, 1e-6, 1e-12):
    print(f"h = {h:<8g} slope = {(f(3 + h) - f(3)) / h:.10f}")
print("exact derivative 2x at x = 3: 6")
