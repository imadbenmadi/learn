"""Percentages: change, reversing a change, and compound growth."""
price = 200.0
up = price * 1.25; down = up * 0.75
print(f"200 +25% = {up:.2f}; then -25% = {down:.2f}  (not back to 200)")
print(f"to undo +25% you need -{(1 - 1 / 1.25):.0%}: {up * (1 / 1.25):.2f}")
p = 1000.0
for year in range(1, 11):
    p *= 1.07
    if year in (1, 2, 5, 10):
        print(f"1,000 at 7 % a year after {year:2d} years: {p:9.2f}  (simple interest: {1000 + 70 * year:7.2f})")
print(f"doubling time at 7 %: {__import__('math').log(2) / __import__('math').log(1.07):.2f} years (rule of 72: {72 / 7:.2f})")
