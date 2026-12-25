"""Archimedes: squeeze pi between polygons inside and outside a circle of radius 1."""
import math
sides, inner, outer = 6, 3.0, 2 * math.sqrt(3)   # hexagon: half-perimeters for radius 1
print("sides   inside polygon   outside polygon")
for _ in range(6):
    print(f"{sides:5d}   {inner:.10f}     {outer:.10f}")
    outer = 2 * inner * outer / (inner + outer)   # harmonic mean step
    inner = math.sqrt(inner * outer)              # geometric mean step
    sides *= 2
print(f"math.pi = {math.pi:.10f}")
