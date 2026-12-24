import sys, math
sys.path.insert(0, '/home/claude/books')
from figlib import *
import numpy as np
from scipy import stats as st
R = globals().setdefault("R", {})

# ---------- helpers ----------
def area(pts, cls='t', op=0.8):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'
    return f'<path d="{d}" class="{cls}" style="fill-opacity:{op};stroke-width:0.8"/>'

def circ(x, y, r, cls='t', op=1.0):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" class="{cls}" style="fill-opacity:{op}"/>'

class Panel:
    """Maps data coordinates (x in [a, b], y in [c, d]) to a pixel box."""
    def __init__(self, px, py, pw, ph, xr, yr):
        self.px, self.py, self.pw, self.ph, self.xr, self.yr = px, py, pw, ph, xr, yr
    def X(self, x): return self.px + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.pw
    def Y(self, y): return self.py + self.ph - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.ph
    def frame(self, xl='', yl='', title=''):
        o = [line(self.px, self.py + self.ph, self.px + self.pw, self.py + self.ph, 'l', None),
             line(self.px, self.py, self.px, self.py + self.ph, 'l', None)]
        if xl: o.append(T(self.px + self.pw, self.py + self.ph + 30, xl, 's', 'end'))
        if yl: o.append(T(self.px + 4, self.py - 4, yl, 's'))
        if title: o.append(T(self.px + self.pw / 2, self.py - 10, title, 'bd', 'middle'))
        return ''.join(o)
    def curve(self, xs, ys, cls='lt'):
        return poly([(self.X(x), self.Y(y)) for x, y in zip(xs, ys)], cls)
    def fill(self, xs, ys, cls='t', op=0.8):
        pts = [(self.X(xs[0]), self.Y(self.yr[0]))] + [(self.X(x), self.Y(y)) for x, y in zip(xs, ys)] + \
              [(self.X(xs[-1]), self.Y(self.yr[0]))]
        return area(pts, cls, op)
    def bars(self, xs, hs, width, cls='t'):
        o = []
        for x, h in zip(xs, hs):
            x0 = self.X(x - width / 2); x1 = self.X(x + width / 2)
            o.append(box(x0, self.Y(h), x1 - x0, self.Y(0) - self.Y(h), cls, 1))
        return ''.join(o)
    def xtick(self, v, lab=None):
        x = self.X(v); y = self.py + self.ph
        return line(x, y, x, y + 4, 'l', None) + T(x, y + 15, lab if lab is not None else str(v), 's', 'middle')
    def ytick(self, v, lab=None):
        y = self.Y(v)
        return line(self.px - 4, y, self.px, y, 'l', None) + T(self.px - 7, y + 4, lab if lab is not None else str(v), 's', 'end')

# ---------- Ch3 ----------
def _shapes():
    rng = np.random.default_rng(3); o = []
    sets = [("Symmetric", rng.normal(0, 1, 20000), (-4, 4)),
            ("Right-skewed", rng.lognormal(0, 0.6, 20000), (0, 6)),
            ("Bimodal", np.concatenate([rng.normal(-1.8, 0.7, 10000), rng.normal(1.8, 0.7, 10000)]), (-4.5, 4.5)),
            ("Heavy-tailed", rng.standard_t(2, 20000), (-8, 8))]
    for i, (name, d, rg) in enumerate(sets):
        h, e = np.histogram(d, bins=30, range=rg); h = h / h.max()
        p = Panel(20 + i * 222, 40, 196, 170, rg, (0, 1.05))
        o.append(p.frame(title=name)); c = (e[:-1] + e[1:]) / 2
        o.append(p.bars(c, h, (e[1] - e[0]) * 0.9, 't'))
        if name == "Right-skewed":
            for v, lab, cls in ((np.median(d), 'median', 'ld'), (d.mean(), 'mean', 'lh')):
                o.append(line(p.X(v), p.py, p.X(v), p.py + p.ph, cls, None))
            o.append(T(p.px + p.pw - 4, p.py + 30, 'dashed: median', 's', 'end'))
            o.append(T(p.px + p.pw - 4, p.py + 46, 'red: mean', 's', 'end'))
        if name == "Heavy-tailed":
            o.append(T(p.px + p.pw / 2, p.py + p.ph + 20, 'rare huge values far out', 's', 'middle'))
    return ''.join(o)
R['SHAPES'] = _shapes()

def _anscombe():
    x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
    ys = [[8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68],
          [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74],
          [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73],
          [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]]
    x4 = [8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8]; o = []
    for i, y in enumerate(ys):
        xx = x4 if i == 3 else x
        p = Panel(30 + i * 220, 30, 190, 170, (2, 20), (2, 14))
        o.append(p.frame(title=["I", "II", "III", "IV"][i]))
        o.append(line(p.X(2), p.Y(4), p.X(20), p.Y(13), 'lh', None))
        for a, b in zip(xx, y): o.append(circ(p.X(a), p.Y(b), 3.6, 'tf'))
    o.append(T(450, 226, 'Same mean, variance, correlation 0.816 and line y = 3 + 0.5x in all four', 's', 'middle'))
    return ''.join(o)
R['ANSCOMBE'] = _anscombe()

# ---------- Ch4 ----------
def _venn():
    o = [box(200, 15, 500, 190, 'w', 4), T(212, 34, 'Sample space Ω (100 %)', 's')]
    o.append(circ(375, 112, 82, 't', 0.55)); o.append(circ(485, 112, 72, 'h', 0.55))
    o.append(T(337, 108, 'A only', 'bd', 'middle')); o.append(T(337, 126, '22 %', 's', 'middle'))
    o.append(T(435, 108, 'A and B', 'bd', 'middle')); o.append(T(435, 126, '8 %', 's', 'middle'))
    o.append(T(515, 108, 'B only', 'bd', 'middle')); o.append(T(515, 126, '12 %', 's', 'middle'))
    o.append(T(620, 190, 'neither: 58 %', 's', 'middle'))
    o.append(T(288, 60, 'A: 30 %', 's', 'end')); o.append(T(565, 60, 'B: 20 %', 's'))
    o.append(T(450, 218, 'P(A or B) = 0.30 + 0.20 − 0.08 = 0.42', 's', 'middle'))
    return ''.join(o)
R['VENN'] = _venn()

# ---------- Ch5 ----------
def _tree():
    o = [card(20, 100, 150, 50, '100,000', ['transactions'], 'w')]
    o.append(card(260, 30, 150, 50, '500 fraud', ['0.5 %'], 'h'))
    o.append(card(260, 170, 150, 50, '99,500 legitimate', ['99.5 %'], 'b'))
    leaves = [(20, '495 flagged', ['99 % detected'], 'hf'), (80, '5 missed', ['1 %'], 'h'),
              (150, '1,990 flagged', ['2 % false alarms'], 't'), (210, '97,510 pass', ['98 %'], 'b')]
    for y, a, b, c in leaves: o.append(card(500, y - 18, 160, 42, a, b, c))
    o.append(line(170, 125, 258, 55)); o.append(line(170, 125, 258, 195))
    for y in (20, 80): o.append(line(410, 55, 498, y + 3))
    for y in (150, 210): o.append(line(410, 195, 498, y + 3))
    o.append(card(720, 70, 165, 100, 'Flagged: 2,485', ['fraud 495 of 2,485', '= 19.9 %'], 'tf'))
    o.append(path('M660,5 L700,5 L700,90 L718,90', 'ld', 'a')); o.append(path('M660,135 L700,135 L700,150 L718,150', 'ld', 'a'))
    o.append(T(450, 246, 'Most flags are legitimate because legitimate transactions vastly outnumber fraud', 's', 'middle'))
    return ''.join(o)
R['TREE'] = _tree()

# ---------- Ch7 ----------
def _pmfs():
    o = []
    specs = [("Binomial(20, 0.05)", range(0, 9), lambda k: st.binom.pmf(k, 20, 0.05)),
             ("Poisson(3)", range(0, 12), lambda k: st.poisson.pmf(k, 3)),
             ("Geometric(0.25)", range(1, 13), lambda k: st.geom.pmf(k, 0.25))]
    for i, (name, ks, f) in enumerate(specs):
        ks = list(ks); p = Panel(40 + i * 290, 30, 250, 160, (ks[0] - 0.7, ks[-1] + 0.7), (0, 0.42))
        o.append(p.frame(title=name)); o.append(p.bars(ks, [f(k) for k in ks], 0.7, 't'))
        for k in ks[::2]: o.append(p.xtick(k))
        if i == 0:
            for v in (0.1, 0.2, 0.3, 0.4): o.append(p.ytick(v))
        o.append(T(p.px + p.pw, p.py + p.ph + 32, 'k', 's', 'end'))
    return ''.join(o)
R['PMFS'] = _pmfs()

# ---------- Ch8 ----------
def _normal():
    p = Panel(80, 20, 740, 190, (-3.8, 3.8), (0, 0.42)); o = [p.frame()]
    for k, op in ((3, 0.25), (2, 0.45), (1, 0.75)):
        xs = np.linspace(-k, k, 200); o.append(p.fill(xs, st.norm.pdf(xs), 't', op))
    xs = np.linspace(-3.8, 3.8, 400); o.append(p.curve(xs, st.norm.pdf(xs), 'lt'))
    for v in (-3, -2, -1, 0, 1, 2, 3): o.append(p.xtick(v, f'{v:+d}σ' if v else 'μ'))
    for v in (-1.96, 1.96):
        o.append(line(p.X(v), p.Y(0.0), p.X(v), p.Y(0.2), 'lh', None))
    o.append(T(p.X(1.96) + 4, p.Y(0.2) + 4, '+1.96', 's')); o.append(T(p.X(-1.96) - 4, p.Y(0.2) + 4, '−1.96', 's', 'end'))
    o.append(T(p.X(0), p.Y(0.2), '68.3 %', 'bd', 'middle'))
    o.append(T(p.X(-1.5), p.Y(0.06), '95.4 %', 's', 'middle')); o.append(T(p.X(2.55), p.Y(0.035), '99.7 %', 's', 'middle'))
    return ''.join(o)
R['NORMAL'] = _normal()

# ---------- Ch10 ----------
def _cltfig():
    rng = np.random.default_rng(10); o = []
    for i, n in enumerate((1, 5, 30, 100)):
        m = rng.exponential(1, (40000, n)).mean(axis=1)
        h, e = np.histogram(m, bins=40, range=(0, 3)); h = h / h.max()
        p = Panel(30 + i * 220, 30, 195, 160, (0, 3), (0, 1.05))
        o.append(p.frame(title=f'n = {n}')); c = (e[:-1] + e[1:]) / 2
        o.append(p.bars(c, h, (e[1] - e[0]) * 0.9, 't'))
        o.append(line(p.X(1), p.py, p.X(1), p.py + p.ph, 'lh', None))
        for v in (0, 1, 2, 3): o.append(p.xtick(v))
        o.append(T(p.px + p.pw, p.py + 14, f'SD {1 / math.sqrt(n):.2f}', 's', 'end'))
    o.append(T(450, 232, 'Means of exponential samples: centred at μ = 1, SD = 1/√n, increasingly normal', 's', 'middle'))
    return ''.join(o)
R['CLTFIG'] = _cltfig()

# ---------- Ch11 ----------
def _sampling():
    o = []
    p1 = Panel(30, 40, 220, 150, (0, 6), (0, 0.75)); xs = np.linspace(0.01, 6, 200)
    o.append(p1.frame(title='Population (individuals)')); o.append(p1.fill(xs, st.gamma.pdf(xs, 2.5, scale=0.8), 'b', 1))
    o.append(p1.curve(xs, st.gamma.pdf(xs, 2.5, scale=0.8), 'l'))
    o.append(line(p1.X(2), p1.py, p1.X(2), p1.py + p1.ph, 'lh', None)); o.append(T(p1.X(2) + 4, p1.py + 12, 'μ', 's'))
    rng = np.random.default_rng(11)
    for j in range(4):
        y = 50 + j * 40; s = rng.gamma(2.5, 0.8, 12)
        o.append(box(320, y, 240, 28, 'w', 4))
        for v in s: o.append(circ(330 + min(v, 6) / 6 * 220, y + 14, 2.6, 'tf'))
        mx = 330 + s.mean() / 6 * 220; o.append(line(mx, y + 2, mx, y + 26, 'lh', None))
        o.append(T(570, y + 18, f'x̄ = {s.mean():.2f}', 's'))
    o.append(T(440, 40, 'Repeated samples of size n', 'bd', 'middle'))
    o.append(line(252, 115, 316, 115)); o.append(line(624, 115, 668, 115))
    p3 = Panel(670, 40, 210, 150, (0, 4), (0, 1.9)); xs = np.linspace(0, 4, 200); se = 0.4
    o.append(p3.frame(title='Distribution of x̄')); o.append(p3.fill(xs, st.norm.pdf(xs, 2, se), 't', 0.8))
    o.append(p3.curve(xs, st.norm.pdf(xs, 2, se), 'lt'))
    o.append(T(p3.X(2), p3.py + p3.ph + 18, 'centred at μ, SD = σ/√n', 's', 'middle'))
    return ''.join(o)
R['SAMPLING'] = _sampling()

# ---------- Ch12 ----------
def _biasvar():
    rng = np.random.default_rng(12); o = []
    cases = [("Low bias, low variance", 0, 0, 8), ("Low bias, high variance", 0, 0, 26),
             ("High bias, low variance", 28, -18, 8), ("High bias, high variance", 28, -18, 26)]
    for i, (name, bx, by, sd) in enumerate(cases):
        cx, cy = 115 + i * 223, 110
        for r, c in ((70, 'w'), (48, 'b'), (26, 'w'), (8, 'h')): o.append(circ(cx, cy, r, c))
        for _ in range(12):
            dx, dy = rng.normal(bx, sd), rng.normal(by, sd)
            o.append(circ(cx + max(min(dx, 66), -66), cy + max(min(dy, 66), -66), 3.4, 'tf'))
        o.append(T(cx, 205, name, 's', 'middle'))
    return ''.join(o)
R['BIASVAR'] = _biasvar()

# ---------- Ch13 ----------
def _cis():
    rng = np.random.default_rng(1307); o = []; p = Panel(120, 10, 700, 220, (-1.6, 1.6), (0, 20))
    found = False
    while not found:
        rows = []
        for i in range(20):
            s = rng.normal(0, 1, 25); m = s.mean(); h = 2.064 * s.std(ddof=1) / 5
            rows.append((m, h))
        miss = [abs(m) > h for m, h in rows]
        found = sum(miss) == 1
    o.append(line(p.X(0), 5, p.X(0), 232, 'lh', None)); o.append(T(p.X(0) + 5, 244, 'true mean μ', 's'))
    for i, ((m, h), bad) in enumerate(zip(rows, miss)):
        y = 14 + i * 11
        o.append(line(p.X(m - h), y, p.X(m + h), y, 'lh' if bad else 'lt', None))
        o.append(circ(p.X(m), y, 2.6, 'hf' if bad else 'tf'))
    o.append(T(110, 130, '20 studies', 's', 'end'))
    o.append(T(830, 30, '19 cover μ', 's')); o.append(T(830, 46, '1 misses', 's'))
    return ''.join(o)
R['CIS'] = _cis()

# ---------- Ch14 ----------
def _power():
    p = Panel(40, 20, 820, 180, (-3.6, 6.4), (0, 0.43)); o = [p.frame()]
    d = 2.5; xs = np.linspace(-3.6, 6.4, 500)
    xa = np.linspace(1.96, 6.4, 200); o.append(p.fill(xa, st.norm.pdf(xa, d), 't', 0.55))
    xb = np.linspace(-3.6, 1.96, 200); o.append(p.fill(xb, st.norm.pdf(xb, d), 'b', 1))
    xr = np.linspace(1.96, 6.4, 200); o.append(p.fill(xr, st.norm.pdf(xr), 'h', 0.9))
    o.append(p.curve(xs, st.norm.pdf(xs), 'l')); o.append(p.curve(xs, st.norm.pdf(xs, d), 'lt'))
    o.append(line(p.X(1.96), 18, p.X(1.96), p.Y(0), 'ld', None)); o.append(T(p.X(1.96), p.Y(0) + 14, 'critical value 1.96', 's', 'middle'))
    o.append(T(p.X(0), p.Y(0.41), 'under H₀', 'bd', 'middle')); o.append(T(p.X(d), p.Y(0.41), 'under H₁', 'bd', 'middle'))
    o.append(T(p.X(3.4), p.Y(0.14), 'power = 1 − β', 's')); o.append(T(p.X(1.2), p.Y(0.05), 'β', 's', 'middle'))
    o.append(line(p.X(4.55), p.Y(0.075), p.X(2.25), p.Y(0.012), 'l', 'a')); o.append(T(p.X(4.6), p.Y(0.075), 'α/2: false positives (red)', 's'))
    o.append(T(450, 236, 'Bigger samples move the H₁ curve right (larger z), increasing power', 's', 'middle'))
    return ''.join(o)
R['POWER'] = _power()

# ---------- Ch17 ----------
def _boot():
    o = [card(20, 70, 170, 90, 'Original sample', ['n values', '3 8 2 9 5 7 …'], 'w')]
    res = [('Resample 1', '8 8 2 5 7 9 …', 'median 7'), ('Resample 2', '3 2 2 9 5 5 …', 'median 5'),
           ('Resample B', '9 7 7 3 8 2 …', 'median 7')]
    for i, (a, b, c) in enumerate(res):
        y = 18 + i * 70
        o.append(card(250, y, 190, 56, a, [b], 'b')); o.append(card(470, y + 8, 110, 40, c, [], 't'))
        o.append(line(190, 115, 248, y + 28)); o.append(line(440, y + 28, 468, y + 28))
    o.append(T(345, 160, '⋮', 'bd', 'middle'))
    p = Panel(640, 40, 240, 140, (3, 11), (0, 1.05)); o.append(p.frame(title='B medians'))
    xs = np.linspace(3, 11, 25); o.append(p.bars(xs, np.exp(-(xs - 6.6) ** 2 / 2.2), 0.28, 't'))
    for v in (4.6, 8.9): o.append(line(p.X(v), p.py, p.X(v), p.py + p.ph, 'lh', None))
    o.append(T(p.X(6.75), p.py + p.ph + 18, '2.5 % and 97.5 % percentiles = CI', 's', 'middle'))
    o.append(line(582, 110, 636, 110))
    o.append(T(345, 222, 'Each resample: n draws with replacement', 's', 'middle'))
    return ''.join(o)
R['BOOT'] = _boot()

# ---------- Ch18 ----------
def _peek():
    p = Panel(70, 20, 760, 170, (0.5, 20.5), (0, 1)); o = [p.frame('day', 'p-value')]
    pv = [0.62, 0.35, 0.21, 0.12, 0.07, 0.038, 0.09, 0.18, 0.27, 0.33, 0.24, 0.41, 0.52, 0.38, 0.46, 0.55, 0.43, 0.36, 0.44, 0.40]
    o.append(line(p.X(0.5), p.Y(0.05), p.X(20.5), p.Y(0.05), 'lh', None)); o.append(T(p.X(20.5), p.Y(0.05) - 4, 'p = 0.05', 's', 'end'))
    o.append(p.curve(range(1, 21), pv, 'lt'))
    for d, v in enumerate(pv, 1): o.append(circ(p.X(d), p.Y(v), 3, 'hf' if d == 6 else 'tf'))
    o.append(T(p.X(4), p.Y(0.9), 'day 6: p = 0.038, a peeker stops and declares a winner', 's'))
    o.append(line(p.X(5.5), p.Y(0.86), p.X(6), p.Y(0.06), 'l', 'a'))
    o.append(T(p.X(20), p.Y(0.7), 'planned end (day 20): p = 0.40', 's', 'end'))
    for d in (1, 5, 10, 15, 20): o.append(p.xtick(d))
    for v in (0.25, 0.5, 0.75): o.append(p.ytick(v))
    return ''.join(o)
R['PEEK'] = _peek()

# ---------- Ch19 ----------
def _regfig():
    rng = np.random.default_rng(4)
    area_ = rng.uniform(30, 120, 60).round(); price = 15 + 0.9 * area_ + rng.normal(0, 8, 60)
    b1, b0 = np.polyfit(area_, price, 1)
    p = Panel(80, 20, 760, 210, (25, 125), (30, 135)); o = [p.frame('area (m²)', 'price (million HUF)')]
    for i in np.argsort(np.abs(price - (b0 + b1 * area_)))[-6:]:
        o.append(line(p.X(area_[i]), p.Y(price[i]), p.X(area_[i]), p.Y(b0 + b1 * area_[i]), 'ld', None))
    o.append(line(p.X(30), p.Y(b0 + b1 * 30), p.X(120), p.Y(b0 + b1 * 120), 'lh', None))
    for a, b in zip(area_, price): o.append(circ(p.X(a), p.Y(b), 3.4, 'tf'))
    for v in (40, 60, 80, 100, 120): o.append(p.xtick(v))
    for v in (50, 75, 100, 125): o.append(p.ytick(v))
    o.append(T(p.X(105), p.Y(80), f'ŷ = {b0:.1f} + {b1:.3f}x', 'bd'))
    o.append(T(p.X(105), p.Y(72), 'dashed: largest residuals', 's'))
    return ''.join(o)
R['REGFIG'] = _regfig()

# ---------- Ch21 ----------
def _sigmoid():
    p = Panel(100, 15, 700, 180, (-6, 6), (0, 1)); xs = np.linspace(-6, 6, 300)
    o = [p.frame('η = β₀ + β₁x₁ + …', 'p'), p.curve(xs, 1 / (1 + np.exp(-xs)), 'lt')]
    o.append(line(p.X(-6), p.Y(0.5), p.X(0), p.Y(0.5), 'ld', None)); o.append(line(p.X(0), p.Y(0), p.X(0), p.Y(0.5), 'ld', None))
    for v in (-6, -4, -2, 0, 2, 4, 6): o.append(p.xtick(v))
    for v in (0.5, 1.0): o.append(p.ytick(v, f'{v:.1f}'))
    o.append(T(p.X(0.774) + 8, p.Y(0.684) + 14, 'η = 0.774 → p = 0.684', 's'))
    o.append(circ(p.X(0.774), p.Y(0.684), 4, 'hf'))
    return ''.join(o)
R['SIGMOID'] = _sigmoid()

def _roc():
    rng = np.random.default_rng(12); n = 20000
    months = rng.integers(1, 60, n); tickets = rng.poisson(1.5, n)
    logit = -1.0 - 0.04 * months + 0.5 * tickets
    churn = rng.random(n) < 1 / (1 + np.exp(-logit))
    score = -0.908 - 0.0417 * months + 0.483 * tickets; prob = 1 / (1 + np.exp(-score))
    order = np.argsort(-score); y = churn[order]
    tpr = np.concatenate([[0], np.cumsum(y) / y.sum()]); fpr = np.concatenate([[0], np.cumsum(~y) / (~y).sum()])
    auc = np.trapezoid(tpr, fpr)
    p = Panel(70, 20, 330, 200, (0, 1), (0, 1)); o = [p.frame('false positive rate', 'true positive rate', '')]
    o.append(line(p.X(0), p.Y(0), p.X(1), p.Y(1), 'ld', None))
    idx = np.linspace(0, len(tpr) - 1, 300).astype(int)
    o.append(p.curve(fpr[idx], tpr[idx], 'lt')); o.append(T(p.X(0.55), p.Y(0.3), f'AUC = {auc:.3f}', 'bd'))
    for v in (0.5, 1.0): o.append(p.xtick(v, f'{v:.1f}')); o.append(p.ytick(v, f'{v:.1f}'))
    q = Panel(520, 20, 330, 200, (0, 0.8), (0, 0.8)); o.append(q.frame('predicted probability', 'observed churn rate'))
    o.append(line(q.X(0), q.Y(0), q.X(0.8), q.Y(0.8), 'ld', None))
    bins = np.quantile(prob, np.linspace(0, 1, 11))
    for a, b in zip(bins[:-1], bins[1:]):
        m = (prob >= a) & (prob <= b); o.append(circ(q.X(prob[m].mean()), q.Y(churn[m].mean()), 4.5, 'tf'))
    for v in (0.4, 0.8): o.append(q.xtick(v, f'{v:.1f}')); o.append(q.ytick(v, f'{v:.1f}'))
    o.append(T(q.X(0.03), q.Y(0.7), 'ten bins on the diagonal: well calibrated', 's'))
    return ''.join(o)
R['ROC'] = _roc()

# ---------- Ch22 ----------
def _posteriors():
    p = Panel(70, 20, 780, 180, (0, 0.13), (0, 1.08)); xs = np.linspace(0.0005, 0.13, 600); o = [p.frame('conversion rate θ', '')]
    specs = [((2, 48), 'prior Beta(2, 48)', 'ld'), ((9, 141), '100 visits', 'l'), ((54, 996), '1,000 visits', 'lh'),
             ((482, 9568), '10,000 visits', 'lt')]
    for (a, b), name, cls in specs:
        ys = st.beta.pdf(xs, a, b); ys = ys / 195.0
        o.append(p.curve(xs, np.minimum(ys, 1.08), cls))

    for (x, y, name) in ((0.098, 0.07, 'prior Beta(2, 48)'), (0.082, 0.15, '100 visits: Beta(9, 141)'),
                         (0.064, 0.31, '1,000 visits'), (0.053, 0.93, '10,000 visits')):
        o.append(T(p.X(x), p.Y(y), name, 's'))
    for v in (0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12): o.append(p.xtick(v, f'{v:.0%}'))
    o.append(T(450, 236, 'Probability densities on one scale: more data, narrower and taller posterior', 's', 'middle'))
    return ''.join(o)
R['POSTERIORS'] = _posteriors()

# ---------- Ch23 ----------
def _decomp():
    rng = np.random.default_rng(23); t = np.arange(112)
    week = np.array([0.9, 0.95, 1.0, 1.0, 1.1, 1.35, 0.7]); trend = 200 + 0.3 * t
    noise = rng.normal(0, 12, t.size); obs = trend * week[t % 7] + noise
    o = []
    panels = [("observed", obs, (130, 300), 'lt'), ("trend", trend, (190, 240), 'lh'),
              ("weekly season", week[t % 7], (0.6, 1.45), 'l'), ("remainder", noise, (-40, 40), 'ld')]
    for i, (name, ys, yr, cls) in enumerate(panels):
        p = Panel(130, 8 + i * 62, 740, 48, (0, 111), yr)
        o.append(line(p.px, p.py + p.ph, p.px + p.pw, p.py + p.ph, 'l', None)); o.append(T(120, p.py + 30, name, 's', 'end'))
        o.append(p.curve(t, ys, cls))
    return ''.join(o)
R['DECOMP'] = _decomp()

# ---------- Ch24 ----------
def _dags():
    o = []
    def node(x, y, s, cls='b'): o.append(circ(x, y, 22, cls)); o.append(T(x, y + 5, s, 'bd', 'middle'))
    # confounder
    node(150, 50, 'Z', 'h'); node(70, 160, 'X', 't'); node(230, 160, 'Y', 't')
    o.append(line(136, 68, 84, 140)); o.append(line(164, 68, 216, 140)); o.append(line(94, 160, 204, 160, 'ld', None))
    o.append(T(150, 212, 'Confounder: adjust for Z', 'bd', 'middle'))
    # mediator
    node(370, 160, 'X', 't'); node(450, 60, 'M'); node(530, 160, 'Y', 't')
    o.append(line(384, 142, 436, 80)); o.append(line(464, 80, 516, 142)); o.append(line(394, 160, 504, 160))
    o.append(T(450, 212, 'Mediator: do not adjust for M', 'bd', 'middle'))
    # collider
    node(670, 60, 'X', 't'); node(830, 60, 'Y', 't'); node(750, 160, 'C', 'h')
    o.append(line(684, 78, 736, 140)); o.append(line(816, 78, 764, 140))
    o.append(T(750, 212, 'Collider: do not adjust for C', 'bd', 'middle'))
    o.append(T(150, 150, 'spurious', 's', 'middle'))
    return ''.join(o)
R['DAGS'] = _dags()

# ---------- Ch25 ----------
def _workflow():
    items = [("Question", ["descriptive,", "predictive, causal"], 'tf'), ("Data", ["provenance,", "unit, gaps"], 'b'),
             ("Explore", ["plots,", "summaries"], 'b'), ("Model / test", ["planned", "in advance"], 't'),
             ("Check", ["assumptions,", "simulation"], 'h'), ("Communicate", ["effects,", "intervals"], 'b'),
             ("Decide", ["costs and", "benefits"], 'tf')]
    s, xs, w = flow(items, 50, 80, 10, 16, 880)
    o = [s]
    o.append(path(f'M{xs[4] + w / 2:.1f},132 L{xs[4] + w / 2:.1f},158 L{xs[3] + w / 2:.1f},158 L{xs[3] + w / 2:.1f},134', 'lh', 'ah'))
    o.append(T((xs[3] + xs[4]) / 2 + w / 2, 174, 'fix and refit', 's', 'middle'))
    o.append(path(f'M{xs[6] + w / 2:.1f},48 L{xs[6] + w / 2:.1f},22 L{xs[0] + w / 2:.1f},22 L{xs[0] + w / 2:.1f},46', 'ld', 'a'))
    o.append(T(450, 16, 'decisions raise new questions', 's', 'middle'))
    return ''.join(o)
R['WORKFLOW'] = _workflow()

# ---------- Ch25 ----------
def _censor():
    o = []; x0, x1 = 120, 760
    X = lambda m: x0 + m / 24 * (x1 - x0)
    rows = [(2, 9, True), (5, 24, False), (7, 12, True), (10, 24, False), (12, 16, True), (15, 24, False),
            (18, 21, True), (20, 24, False)]
    o.append(line(X(24), 8, X(24), 200, 'lh', None)); o.append(T(X(24) + 6, 18, 'today', 'bd'))
    for i, (s, e, ev) in enumerate(rows):
        y = 22 + i * 22
        o.append(line(X(s), y, X(e), y, 'lt', None)); o.append(circ(X(s), y, 3, 'b'))
        o.append(circ(X(e), y, 5, 'tf' if ev else 'w'))
        o.append(T(110, y + 4, f'customer {i + 1}', 's', 'end'))
        o.append(T(X(e) + 10 if not ev else X(e) + 9, y + 4, f'{e - s} mo' + ('' if ev else '+ (censored)'), 's'))
    for m in (0, 6, 12, 18, 24): o.append(T(X(m), 216, f'month {m}', 's', 'middle'))
    return ''.join(o)
R['CENSOR'] = _censor()

# ---------- Ch26 ----------
def _mcfig():
    rng = np.random.default_rng(26); N = 200_000
    rev = rng.normal(1_000_000, 80_000, N) * rng.beta(40, 960, N) * rng.lognormal(np.log(15_000), 0.10, N) / 1e6
    h, e = np.histogram(rev, bins=60, range=(250, 1050)); h = h / h.max(); c = (e[:-1] + e[1:]) / 2
    p = Panel(70, 20, 780, 180, (250, 1050), (0, 1.25)); o = [p.frame('revenue (million HUF)', '')]
    lo = c < 550
    o.append(p.bars(c[lo], h[lo], (e[1] - e[0]) * 0.9, 'h')); o.append(p.bars(c[~lo], h[~lo], (e[1] - e[0]) * 0.9, 't'))
    o.append(line(p.X(550), p.py, p.X(550), p.py + p.ph, 'lh', None)); o.append(T(p.X(550) + 6, p.py + 10, 'target 550', 's'))
    o.append(T(p.X(400), p.Y(0.8), f'P(miss) = {np.mean(rev < 550):.2f}', 'bd', 'middle'))
    for v, lab in ((np.percentile(rev, 5), '5th pct'), (np.percentile(rev, 95), '95th pct')):
        o.append(line(p.X(v), p.Y(0.45), p.X(v), p.py + p.ph, 'ld', None))
        o.append(T(p.X(v) + (-6 if v < 600 else 6), p.Y(0.47), f'{lab} {v:.0f}', 's', 'end' if v < 600 else None))
    for v in (300, 400, 500, 600, 700, 800, 900, 1000): o.append(p.xtick(v))
    return ''.join(o)
R['MCFIG'] = _mcfig()

# ---------- Ch27 ----------
def _bvcurve():
    p = Panel(80, 20, 740, 170, (0, 10), (0, 1.0)); o = [p.frame('model complexity', 'prediction error')]
    xs = np.linspace(0.3, 9.7, 200)
    train = 0.75 * np.exp(-xs / 3) + 0.04; test = 0.75 * np.exp(-xs / 3) + 0.2 + 0.006 * xs ** 2
    o.append(p.curve(xs, train, 'lt')); o.append(p.curve(xs, test, 'lh'))
    k = np.argmin(test); o.append(line(p.X(xs[k]), p.py, p.X(xs[k]), p.py + p.ph, 'ld', None))
    o.append(T(p.X(xs[k]) + 6, p.py + 12, 'best complexity', 's'))
    o.append(T(p.X(9.6), p.Y(test[-1]) - 8, 'test error', 'bd', 'end')); o.append(T(p.X(9.6), p.Y(train[-1]) - 8, 'training error', 'bd', 'end'))
    o.append(T(p.X(1.2), p.Y(0.95), 'underfitting: high bias', 's')); o.append(T(p.X(7.6), p.Y(0.95), 'overfitting: high variance', 's'))
    return ''.join(o)
R['BVCURVE'] = _bvcurve()

# ---------- Ch27 ----------
def _bandit():
    rng = np.random.default_rng(271); p = np.array([0.040, 0.044, 0.050]); NT = 30_000
    a, b = np.ones(3), np.ones(3); arms = np.empty(NT, int)
    for i in range(NT):
        k = np.argmax(rng.beta(a, b)); r = rng.random() < p[k]; a[k] += r; b[k] += 1 - r; arms[i] = k
    win = 1500; xs = np.arange(win, NT + 1, 500)
    shares = [[np.mean(arms[x - win:x] == k) for x in xs] for k in range(3)]
    q = Panel(80, 15, 740, 170, (0, NT), (0, 1)); o = [q.frame('visitors', 'share of traffic')]
    for k, cls, name in ((0, 'ld', '4.0 %'), (1, 'l', '4.4 %'), (2, 'lt', '5.0 % (best)')):
        o.append(q.curve(xs, shares[k], cls)); o.append(T(q.X(NT) + 6, q.Y(shares[k][-1]) + (4, -6, 4)[k] + (8 if k == 0 else 0), name, 's'))
    for v in (0, 10_000, 20_000, 30_000): o.append(q.xtick(v, f'{v:,}'))
    for v in (0.5, 1.0): o.append(q.ytick(v, f'{v:.0%}'))
    o.append(line(q.X(0), q.Y(1 / 3), q.X(NT), q.Y(1 / 3), 'ld', None)); o.append(T(q.X(300), q.Y(1 / 3) - 6, 'equal split', 's'))
    return ''.join(o)
R['BANDIT'] = _bandit()

# ---------- Ch28 ----------
def _anomfig():
    rng = np.random.default_rng(28); days = 364; t = np.arange(days)
    week = np.array([1.0, 1.0, 1.0, 1.0, 1.05, 0.75, 0.70])
    m = 10_000 * week[t % 7] * (1 + rng.normal(0, 0.03, days)); inc = [60, 140, 141, 250, 300]
    m[inc] *= 0.88; m[200] *= 1.8
    ratio = m / np.array([np.median(m[t % 7 == d]) for d in t % 7])
    med = np.median(ratio); mad = np.median(np.abs(ratio - med)) * 1.4826
    p1 = Panel(110, 10, 740, 85, (0, 363), (6000, 19000)); o = [T(100, 50, 'raw orders', 's', 'end')]
    o.append(line(p1.px, p1.py + p1.ph, p1.px + p1.pw, p1.py + p1.ph, 'l', None)); o.append(p1.curve(t, m, 'l'))
    for i in inc: o.append(circ(p1.X(i), p1.Y(m[i]), 3.5, 'hf'))
    p2 = Panel(110, 125, 740, 95, (0, 363), (0.8, 1.2)); o.append(T(100, 170, 'deseasonalised', 's', 'end'))
    o.append(line(p2.px, p2.py + p2.ph, p2.px + p2.pw, p2.py + p2.ph, 'l', None))
    o.append(p2.curve(t, np.clip(ratio, 0.8, 1.2), 'lt'))
    for v in (med - 3.5 * mad, med + 3.5 * mad): o.append(line(p2.X(0), p2.Y(v), p2.X(363), p2.Y(v), 'ld', None))
    for i in inc: o.append(circ(p2.X(i), p2.Y(ratio[i]), 3.5, 'hf'))
    o.append(T(p2.X(363), p2.Y(med + 3.5 * mad) - 5, '±3.5 robust SD', 's', 'end'))
    o.append(T(p2.X(200) + 6, p2.Y(1.2) + 10, 'spike (off scale)', 's'))
    for d in (0, 91, 182, 273, 363): o.append(p2.xtick(d, f'day {d}'))
    return ''.join(o)
R['ANOMFIG'] = _anomfig()
