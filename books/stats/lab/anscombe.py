"""Anscombe's quartet: four datasets with (almost) identical summary statistics."""
import numpy as np
x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ys = {"I":   [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68],
      "II":  [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74],
      "III": [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]}
x4 = [8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8]; y4 = [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]
print("set   mean x  var x   mean y  var y   corr    regression line")
for name, xx, yy in [(k, x, v) for k, v in ys.items()] + [("IV", x4, y4)]:
    xx, yy = np.array(xx, float), np.array(yy, float)
    b, a = np.polyfit(xx, yy, 1)
    print(f"{name:4s} {xx.mean():7.2f} {xx.var(ddof=1):6.2f} {yy.mean():7.2f} {yy.var(ddof=1):6.2f} {np.corrcoef(xx, yy)[0,1]:7.3f}   y = {a:.2f} + {b:.3f} x")
