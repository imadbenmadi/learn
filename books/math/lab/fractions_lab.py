"""Fractions exactly (fractions.Fraction) versus floating-point decimals."""
from fractions import Fraction as F
print("1/3 + 1/6           =", F(1, 3) + F(1, 6))
print("3/4 - 2/5           =", F(3, 4) - F(2, 5))
print("2/3 * 9/10          =", F(2, 3) * F(9, 10))
print("(5/6) / (10/9)      =", F(5, 6) / F(10, 9))
print("1/3 as a decimal    =", float(F(1, 3)))
print("0.1 + 0.2 (floats)  =", 0.1 + 0.2, "  equal to 0.3?", 0.1 + 0.2 == 0.3)
print("1/10 + 2/10 (exact) =", F(1, 10) + F(2, 10), "  equal to 3/10?", F(1, 10) + F(2, 10) == F(3, 10))
