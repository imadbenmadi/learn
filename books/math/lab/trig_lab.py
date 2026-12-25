"""Check SOH CAH TOA and the unit circle with Python's math module."""
import math
a, b = 3.0, 4.0
c = math.hypot(a, b)
A = math.degrees(math.atan2(a, b))
print(f"right triangle 3-4-5: hypotenuse {c}, angle opposite 3 = {A:.4f} degrees")
print(f"sin = 3/5 = {math.sin(math.radians(A)):.4f}, cos = 4/5 = {math.cos(math.radians(A)):.4f}, tan = 3/4 = {math.tan(math.radians(A)):.4f}")
print(" deg   rad      sin      cos      sin^2+cos^2")
for d in (0, 30, 45, 60, 90, 180, 270):
    r = math.radians(d)
    print(f"{d:4d}  {r:6.4f}  {math.sin(r):7.4f}  {math.cos(r):7.4f}  {math.sin(r) ** 2 + math.cos(r) ** 2:.4f}")
