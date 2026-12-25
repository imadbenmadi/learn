"""Area under f(x) = x^2 from 0 to 3 by rectangles, trapezoids and Simpson's rule; exact value 9."""
f = lambda x: x ** 2
def riemann(n):
    h = 3 / n; return sum(f(i * h) for i in range(n)) * h
def trapezoid(n):
    h = 3 / n; return h * (f(0) / 2 + sum(f(i * h) for i in range(1, n)) + f(3) / 2)
def simpson(n):
    h = 3 / n; return h / 3 * (f(0) + f(3) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n)))
print("    n   left rectangles   trapezoids      Simpson")
for n in (4, 10, 100, 1000):
    print(f"{n:5d}   {riemann(n):14.6f}   {trapezoid(n):11.6f}   {simpson(n):11.6f}")
