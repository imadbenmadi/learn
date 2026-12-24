"""Simpson's paradox: a treatment better in every group, worse overall."""
data = {  # (successes, cases) for treatment A and B, by severity
    "mild cases":   {"A": (234, 270), "B": (81, 87)},
    "severe cases": {"A": (55, 80),   "B": (192, 263)},
}
tot = {"A": [0, 0], "B": [0, 0]}
print("group           A success rate        B success rate")
for g, d in data.items():
    for k in "AB": tot[k][0] += d[k][0]; tot[k][1] += d[k][1]
    print(f"{g:14s} {d['A'][0]:4d}/{d['A'][1]:<4d} = {d['A'][0]/d['A'][1]:.3f}   {d['B'][0]:4d}/{d['B'][1]:<4d} = {d['B'][0]/d['B'][1]:.3f}")
print(f"{'all cases':14s} {tot['A'][0]:4d}/{tot['A'][1]:<4d} = {tot['A'][0]/tot['A'][1]:.3f}   {tot['B'][0]:4d}/{tot['B'][1]:<4d} = {tot['B'][0]/tot['B'][1]:.3f}")
