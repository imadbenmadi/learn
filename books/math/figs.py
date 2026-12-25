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

def axes0(p, xl='x', yl='y', ticks=True, xt=None, yt=None):
    """Axes through the origin with arrows, for coordinate-plane figures."""
    o = []
    y0 = p.Y(0) if p.yr[0] <= 0 <= p.yr[1] else p.py + p.ph
    x0 = p.X(0) if p.xr[0] <= 0 <= p.xr[1] else p.px
    o.append(line(p.px, y0, p.px + p.pw + 8, y0, 'l', 'a'))
    o.append(line(x0, p.py + p.ph, x0, p.py - 8, 'l', 'a'))
    o.append(T(p.px + p.pw + 10, y0 + 4, xl, 's'))
    o.append(T(x0 + 6, p.py - 6, yl, 's'))
    if ticks:
        for v in (xt if xt is not None else range(int(math.ceil(p.xr[0])), int(p.xr[1]) + 1)):
            if v == 0: continue
            o.append(line(p.X(v), y0 - 3, p.X(v), y0 + 3, 'l', None)); o.append(T(p.X(v), y0 + 15, str(v), 's', 'middle'))
        for v in (yt if yt is not None else range(int(math.ceil(p.yr[0])), int(p.yr[1]) + 1)):
            if v == 0: continue
            o.append(line(x0 - 3, p.Y(v), x0 + 3, p.Y(v), 'l', None)); o.append(T(x0 - 6, p.Y(v) + 4, str(v), 's', 'end'))
    return ''.join(o)

def dot(p, x, y, cls='hf', r=4):
    return circ(p.X(x), p.Y(y), r, cls)

# ---------- Ch0 ----------
def _roadmap():
    o = []
    nodes = {"I Numbers": (30, 100, 'b'), "II Algebra": (190, 100, 'b'), "III Applied": (370, 20, 'w'),
             "IV Geometry & trig": (370, 100, 'w'), "V Calculus": (370, 180, 'w'), "VI Advanced (data)": (560, 140, 't'),
             "VII Numerical": (560, 40, 't'), "VIII Statistics & data": (740, 100, 'tf')}
    W, H = 140, 44
    for name, (x, y, c) in nodes.items():
        o.append(box(x, y, W, H, c, 8)); o.append(T(x + W / 2, y + 27, name, tc(c), 'middle'))
    def link(a, b):
        xa, ya, _ = nodes[a]; xb, yb, _ = nodes[b]
        o.append(line(xa + W, ya + H / 2, xb - 4, yb + H / 2))
    for a, b in [("I Numbers", "II Algebra"), ("II Algebra", "III Applied"), ("II Algebra", "IV Geometry & trig"),
                 ("II Algebra", "V Calculus"), ("V Calculus", "VI Advanced (data)"), ("IV Geometry & trig", "VI Advanced (data)"),
                 ("III Applied", "VII Numerical"), ("IV Geometry & trig", "VII Numerical"), ("VI Advanced (data)", "VIII Statistics & data"),
                 ("VII Numerical", "VIII Statistics & data")]:
        link(a, b)
    o.append(T(450, 245, 'Read in order; each part uses the ones before it', 's', 'middle'))
    return ''.join(o)
R['ROADMAP'] = _roadmap()

# ---------- Ch1 ----------
def _numline():
    p = Panel(60, 40, 780, 40, (-5, 5), (0, 1)); y = p.Y(0.5)
    o = [line(p.X(-5.3), y, p.X(5.3), y, 'l', 'a')]
    for v in range(-5, 6):
        o.append(line(p.X(v), y - 6, p.X(v), y + 6, 'l', None)); o.append(T(p.X(v), y + 22, str(v), 's', 'middle'))
    for v, lab, up in ((-3.5, '−3.5', 1), (-1, '−1', 1), (0.5, '½', 1), (math.sqrt(2), '√2 ≈ 1.41', 0), (math.pi, 'π ≈ 3.14', 1)):
        o.append(circ(p.X(v), y, 5, 'hf'))
        o.append(T(p.X(v), y - 14 if up else y - 28, lab, 'bd', 'middle'))
    o.append(T(p.X(-4.5), 128, '← smaller', 's', 'middle')); o.append(T(p.X(4.5), 128, 'larger →', 's', 'middle'))
    return ''.join(o)
R['NUMLINE'] = _numline()

# ---------- Ch2 ----------
def _distrib():
    s = 30; x0, y0 = 160, 40
    o = [box(x0, y0, 10 * s, 3 * s, 't', 2), box(x0 + 10 * s, y0, 2 * s, 3 * s, 'h', 2)]
    o.append(T(x0 + 5 * s, y0 + 1.5 * s + 5, '3 × 10 = 30', 'bd', 'middle')); o.append(T(x0 + 11 * s, y0 + 1.5 * s + 5, '6', 'bd', 'middle'))
    o.append(T(x0 + 5 * s, y0 + 3 * s + 20, '10', 's', 'middle')); o.append(T(x0 + 11 * s, y0 + 3 * s + 20, '2', 's', 'middle'))
    o.append(T(x0 - 10, y0 + 1.5 * s + 5, '3', 's', 'end'))
    o.append(T(620, 80, '3 × (10 + 2)', 'bd')); o.append(T(620, 104, '= 3 × 10 + 3 × 2', 's')); o.append(T(620, 128, '= 30 + 6 = 36', 's'))
    return ''.join(o)
R['DISTRIB'] = _distrib()

# ---------- Ch3 ----------
def _fracbars():
    o = []
    for row, (n, k, lab) in enumerate(((4, 3, '3/4'), (8, 6, '6/8'), (2, 1, '1/2'))):
        y = 20 + row * 50; w = 560 / n
        for i in range(n):
            o.append(box(160 + i * w, y, w, 34, 'tf' if i < k else 'w', 0))
        o.append(T(140, y + 23, lab, 'bd', 'end'))
    o.append(line(160 + 420, 12, 160 + 420, 120, 'ld', None)); o.append(T(740, 75, '3/4 = 6/8', 's'))
    return ''.join(o)
R['FRACBARS'] = _fracbars()

# ---------- Ch7 ----------
def _square():
    a, b = 120, 50; x0, y0 = 300, 15
    o = [box(x0, y0, a, a, 't', 0), box(x0 + a, y0, b, a, 'h', 0), box(x0, y0 + a, a, b, 'h', 0), box(x0 + a, y0 + a, b, b, 'b', 0)]
    o += [T(x0 + a / 2, y0 + a / 2 + 5, 'a²', 'bd', 'middle'), T(x0 + a + b / 2, y0 + a / 2 + 5, 'ab', 'bd', 'middle'),
          T(x0 + a / 2, y0 + a + b / 2 + 5, 'ab', 'bd', 'middle'), T(x0 + a + b / 2, y0 + a + b / 2 + 5, 'b²', 'bd', 'middle')]
    o += [T(x0 + a / 2, y0 - 3, 'a', 's', 'middle'), T(x0 + a + b / 2, y0 - 3, 'b', 's', 'middle'),
          T(x0 - 8, y0 + a / 2, 'a', 's', 'end'), T(x0 - 8, y0 + a + b / 2, 'b', 's', 'end')]
    o.append(T(560, 100, '(a + b)² = a² + 2ab + b²', 'bd'))
    return ''.join(o)
R['SQUARE'] = _square()

# ---------- Ch9 ----------
def _lines():
    p = Panel(260, 20, 380, 240, (-2, 7), (-2, 9)); o = [axes0(p, xt=range(-1, 7), yt=range(-1, 9))]
    xs = np.array([-1.2, 4.0]); o.append(p.curve(xs, 2 * xs + 1, 'lt'))
    xs2 = np.array([-2, 7]); o.append(p.curve(xs2, -0.5 * xs2 + 4, 'ld'))
    o.append(line(p.X(1), p.Y(3), p.X(3), p.Y(3), 'lh', None)); o.append(line(p.X(3), p.Y(3), p.X(3), p.Y(7), 'lh', None))
    o.append(T(p.X(2), p.Y(3) + 16, 'run 2', 's', 'middle')); o.append(T(p.X(3) + 6, p.Y(5), 'rise 4', 's'))
    o += [dot(p, 1, 3), dot(p, 3, 7), dot(p, 0, 1, 'tf')]
    o.append(T(p.X(0) + 8, p.Y(1) + 14, 'intercept 1', 's'))
    o.append(T(p.X(4) + 4, p.Y(9) + 6, 'y = 2x + 1', 'bd')); o.append(T(p.X(6.2), p.Y(1.5), 'y = −½x + 4', 's', 'end'))
    o.append(T(700, 120, 'slope = rise / run', 'bd')); o.append(T(700, 142, '= 4 / 2 = 2', 's'))
    return ''.join(o)
R['LINES'] = _lines()

# ---------- Ch10 ----------
def _systems():
    o = []
    cases = [("one solution", [(1, 0), (-1, 4)], True), ("no solution (parallel)", [(0.5, 0), (0.5, 2)], False),
             ("infinitely many (same line)", [(0.5, 1), (0.5, 1)], False)]
    for i, (name, ls, cross) in enumerate(cases):
        p = Panel(40 + i * 290, 25, 230, 190, (0, 4), (0, 5)); o.append(p.frame(title=name))
        for j, (m, b) in enumerate(ls):
            xs = np.array([0, 4]); o.append(p.curve(xs, np.clip(m * xs + b, 0, 5), 'lt' if j == 0 else ('lh' if i != 2 else 'ld')))
        if cross: o.append(dot(p, 2, 2))
    return ''.join(o)
R['SYSTEMS'] = _systems()

# ---------- Ch11 ----------
def _parabola():
    p = Panel(240, 20, 420, 240, (-1, 5), (-2, 8)); o = [axes0(p, xt=range(1, 5), yt=[-1, 2, 4, 6, 8])]
    xs = np.linspace(-0.6, 4.6, 200); o.append(p.curve(xs, xs ** 2 - 4 * xs + 3, 'lt'))
    xs2 = np.linspace(0.2, 3.8, 100); o.append(p.curve(xs2, -(xs2 - 2) ** 2 + 6, 'ld'))
    o.append(line(p.X(2), p.Y(-2), p.X(2), p.Y(8), 'ld', None))
    o += [dot(p, 1, 0), dot(p, 3, 0), dot(p, 2, -1, 'tf'), dot(p, 0, 3, 'tf')]
    o.append(T(p.X(2) + 8, p.Y(-1) + 4, 'vertex (2, −1)', 's')); o.append(T(p.X(0) + 8, p.Y(3), '(0, 3)', 's'))
    o.append(T(p.X(4.5), p.Y(7.4), 'y = x² − 4x + 3', 'bd', 'end')); o.append(T(p.X(2.4), p.Y(6.4), 'a &lt; 0: opens down', 's'))
    o.append(T(700, 150, 'roots at 1 and 3', 's')); o.append(T(700, 170, 'axis of symmetry x = 2', 's'))
    return ''.join(o)
R['PARABOLA'] = _parabola()

# ---------- Ch12 ----------
def _polys():
    o = []; specs = [("degree 1", lambda x: 0.8 * x + 0.5), ("degree 2", lambda x: x ** 2 - 2),
                     ("degree 3", lambda x: x ** 3 - 3 * x)]
    for i, (name, f) in enumerate(specs):
        p = Panel(40 + i * 290, 30, 230, 180, (-2.3, 2.3), (-3.5, 3.5)); o.append(axes0(p, ticks=False))
        xs = np.array([x for x in np.linspace(-2.3, 2.3, 400) if abs(f(x)) <= 3.4]); ys = [f(x) for x in xs]
        o.append(p.curve(xs, ys, 'lt')); o.append(T(p.px + p.pw / 2, 228, name, 'bd', 'middle'))
    return ''.join(o)
R['POLYS'] = _polys()

# ---------- Ch13 ----------
def _explog():
    p = Panel(60, 20, 380, 220, (-2.5, 6), (-2.5, 6)); o = [axes0(p, ticks=False)]
    xs = np.linspace(-2.5, 2.58, 200); o.append(p.curve(xs, 2 ** xs, 'lt'))
    xs2 = np.linspace(0.18, 6, 200); o.append(p.curve(xs2, np.log2(xs2), 'lh'))
    o.append(p.curve(np.array([-2.5, 6]), np.array([-2.5, 6]), 'ld'))
    o.append(T(p.X(2.6), p.Y(5.6), 'y = 2ˣ', 'bd')); o.append(T(p.X(5.2), p.Y(2.7), 'y = log₂ x', 'bd'))
    o.append(T(p.X(5.0), p.Y(5.6), 'y = x', 's')); o += [dot(p, 0, 1, 'tf'), dot(p, 1, 0, 'hf')]
    q = Panel(560, 20, 300, 220, (-1, 6), (0, 4)); o.append(axes0(q, ticks=False))
    xs3 = np.linspace(-1, 6, 200); o.append(q.curve(xs3, np.minimum(0.5 ** xs3 * 2, 4), 'lt'))
    o.append(T(q.X(1.5), q.Y(2.2), 'y = 2 · (½)ˣ: decay', 'bd'))
    return ''.join(o)
R['EXPLOG'] = _explog()

# ---------- Ch17 ----------
def _ctree():
    o = [circ(60, 110, 8, 'tf'), T(60, 135, 'start', 's', 'middle')]
    for i in range(3):
        y = 35 + i * 75; o.append(line(68, 110, 196, y)); o.append(box(200, y - 14, 90, 28, 'b', 6)); o.append(T(245, y + 5, f'shirt {i + 1}', 'bd', 'middle'))
        for j in range(4):
            yy = y - 27 + j * 18; o.append(line(290, y, 396, yy, 'l', None)); o.append(T(402, yy + 4, f'trousers {j + 1}', 's'))
    o.append(T(620, 100, '3 × 4 = 12 outfits', 'bd')); o.append(T(620, 124, 'one path = one outfit', 's'))
    return ''.join(o)
R['CTREE'] = _ctree()

# ---------- Ch18 ----------
def _venns():
    o = []
    labels = ["A ∪ B", "A ∩ B", "A ∖ B", "complement of A"]
    for i, lab in enumerate(labels):
        cx = 115 + i * 225; cy = 95; r = 48; o.append(box(cx - 100, 20, 200, 150, 'h' if i == 3 else 'w', 6))
        if i == 0:
            o.append(circ(cx - 25, cy, r, 'tf', 0.75)); o.append(circ(cx + 25, cy, r, 'tf', 0.75))
        elif i == 1:
            o.append(f'<clipPath id="cp{i}"><circle cx="{cx - 25}" cy="{cy}" r="{r}"/></clipPath>')
            o.append(f'<circle cx="{cx + 25}" cy="{cy}" r="{r}" class="tf" style="fill-opacity:.8" clip-path="url(#cp{i})"/>')
        elif i == 2:
            o.append(f'<mask id="mk{i}"><rect x="0" y="0" width="900" height="200" fill="white"/><circle cx="{cx + 25}" cy="{cy}" r="{r}" fill="black"/></mask>')
            o.append(f'<circle cx="{cx - 25}" cy="{cy}" r="{r}" class="tf" style="fill-opacity:.8" mask="url(#mk{i})"/>')
        else:
            o.append(circ(cx - 25, cy, r, 'w'))
        o.append(f'<circle cx="{cx - 25}" cy="{cy}" r="{r}" fill="none" class="l"/>'); o.append(f'<circle cx="{cx + 25}" cy="{cy}" r="{r}" fill="none" class="l"/>')
        o.append(T(cx - 52, cy - 34, 'A', 'bd')); o.append(T(cx + 44, cy - 34, 'B', 'bd'))
        o.append(T(cx, 190, lab, 'bd', 'middle'))
    return ''.join(o)
R['VENNS'] = _venns()

# ---------- Ch19 ----------
def _triangles():
    A, B, C = (60, 200), (360, 200), (230, 50)
    o = [poly([A, B, C, A], 'lt')]
    o.append(line(80, 50, 400, 50, 'ld', None))
    o.append(T(80, 195, 'A', 'bd')); o.append(T(330, 195, 'B', 'bd')); o.append(T(225, 75, 'C', 'bd', 'middle'))
    o.append(T(190, 45, 'A', 'bd', 'middle')); o.append(T(272, 45, 'B', 'bd', 'middle'))
    o.append(T(230, 222, 'A + C + B = 180° (straight line at the top)', 's', 'middle'))
    P, Q, Rr = (520, 200), (800, 200), (800, 60)
    o.append(poly([P, Q, Rr, P], 'lt')); o.append(box(786, 186, 14, 14, 'w', 0))
    o.append(T(660, 222, 'a (leg)', 's', 'middle')); o.append(T(812, 135, 'b (leg)', 's'))
    o.append(T(640, 118, 'c (hypotenuse)', 'bd', 'end'))
    return ''.join(o)
R['TRIANGLES'] = _triangles()

def _pyth():
    a, b = 60, 120; s = a + b; x0, y0 = 340, 30
    o = [box(x0, y0, s, s, 'w', 0)]
    pts = [(x0 + a, y0), (x0 + s, y0 + a), (x0 + b, y0 + s), (x0, y0 + b)]
    o.append(area(pts, 'tf', 0.35))
    corners = [[(x0, y0), (x0 + a, y0), (x0, y0 + b)], [(x0 + s, y0), (x0 + s, y0 + a), (x0 + a, y0)],
               [(x0 + s, y0 + s), (x0 + b, y0 + s), (x0 + s, y0 + a)], [(x0, y0 + s), (x0, y0 + b), (x0 + b, y0 + s)]]
    for c in corners: o.append(area(c, 'h', 0.9))
    o.append(T(x0 + s / 2, y0 + s / 2 + 5, 'c²', 'bd', 'middle'))
    o.append(T(x0 + a / 2, y0 - 4, 'a', 's', 'middle')); o.append(T(x0 + a + b / 2, y0 - 4, 'b', 's', 'middle'))
    o.append(T(x0 - 8, y0 + b / 2, 'b', 's', 'end')); o.append(T(x0 - 8, y0 + b + a / 2, 'a', 's', 'end'))
    o.append(T(x0 + (a + b) / 2 + 20, y0 + 40, 'c', 's'))
    o.append(T(600, 110, '(a + b)² = 4 · ½ab + c²', 'bd')); o.append(T(600, 134, '⇒ a² + b² = c²', 'bd'))
    return ''.join(o)
R['PYTH'] = _pyth()

# ---------- Ch20 ----------
def _circleparts():
    cx, cy, r = 260, 130, 100
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" class="lt"/>', circ(cx, cy, 4, 'hf'), T(cx - 14, cy + 4, 'O', 'bd')]
    a1, a2 = math.radians(-10), math.radians(-60)
    o.append(area([(cx, cy), (cx + r * math.cos(a1), cy + r * math.sin(a1))] +
                  [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.linspace(a1, a2, 20)], 't', 0.5))
    o.append(line(cx, cy, cx + r * math.cos(math.radians(-150)), cy + r * math.sin(math.radians(-150)), 'lh', None))
    o.append(T(cx - 58, cy - 34, 'r', 'bd'))
    o.append(line(cx - r, cy + 0, cx + r, cy, 'ld', None)); o.append(T(cx - 50, cy + 18, 'diameter d = 2r', 's'))
    c1, c2 = math.radians(110), math.radians(60)
    o.append(line(cx + r * math.cos(c1), cy + r * math.sin(c1), cx + r * math.cos(c2), cy + r * math.sin(c2), 'l', None))
    o.append(T(cx + 10, cy + 105, 'chord', 's'))
    o.append(T(cx + 80, cy - 52, 'sector', 's')); o.append(T(cx + 98, cy - 90, 'arc', 's'))
    o.append(T(560, 80, 'circumference C = 2πr', 'bd')); o.append(T(560, 110, 'area A = πr²', 'bd'))
    o.append(T(560, 140, 'π = C / d ≈ 3.14159', 's'))
    return ''.join(o)
R['CIRCLEPARTS'] = _circleparts()

def _archi():
    o = []
    for i, n in enumerate((6, 12, 24)):
        cx, cy, r = 150 + i * 300, 110, 85
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" class="lt"/>')
        inner = [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
        R2 = r / math.cos(math.pi / n)
        outer = [(cx + R2 * math.cos(2 * math.pi * k / n + math.pi / n), cy + R2 * math.sin(2 * math.pi * k / n + math.pi / n)) for k in range(n + 1)]
        o.append(poly(inner, 'lh')); o.append(poly(outer, 'ld'))
        o.append(T(cx, 222, f'{n} sides', 'bd', 'middle'))
    return ''.join(o)
R['ARCHI'] = _archi()

def _unroll():
    n = 16; cx, cy, r = 130, 100, 75; o = []
    for k in range(n):
        a, b = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        o.append(area([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * math.cos(b), cy + r * math.sin(b))], 'tf' if k % 2 else 'h', 0.85))
    w = math.pi * r / (n / 2); x0 = 330; base = 165
    for k in range(n):
        x = x0 + k * w / 2
        if k % 2 == 0:
            o.append(area([(x, base), (x + w, base), (x + w / 2, base - r)], 'h', 0.85))
        else:
            o.append(area([(x, base - r), (x + w, base - r), (x + w / 2, base)], 'tf', 0.85))
    L = x0 + n * w / 2 + w / 2
    o.append(T((x0 + L) / 2, base + 22, 'length ≈ half the circumference = πr', 's', 'middle'))
    o.append(T(L + 10, base - r / 2, 'height r', 's'))
    return ''.join(o)
R['UNROLL'] = _unroll()

# ---------- Ch21 ----------
def _sohcahtoa():
    A, B, C = (80, 220), (420, 220), (420, 40)
    o = [poly([A, B, C, A], 'lt'), box(406, 206, 14, 14, 'w', 0)]
    o.append(path('M130,220 A50,50 0 0,0 124,197', 'lh', None)); o.append(T(140, 212, 'θ', 'bd'))
    o.append(T(250, 242, 'adjacent', 'bd', 'middle')); o.append(T(432, 135, 'opposite', 'bd'))
    o.append(T(230, 118, 'hypotenuse', 'bd', 'end'))
    o.append(T(560, 80, 'sin θ = opposite / hypotenuse   (SOH)', 'bd'))
    o.append(T(560, 120, 'cos θ = adjacent / hypotenuse   (CAH)', 'bd'))
    o.append(T(560, 160, 'tan θ = opposite / adjacent      (TOA)', 'bd'))
    o.append(T(560, 196, 'tan θ = sin θ / cos θ = slope', 's'))
    return ''.join(o)
R['SOHCAHTOA'] = _sohcahtoa()

# ---------- Ch22 ----------
def _unitcircle():
    p = Panel(200, 30, 260, 260, (-1.3, 1.3), (-1.3, 1.3)); o = [axes0(p, ticks=False)]
    o.append(f'<circle cx="{p.X(0)}" cy="{p.Y(0)}" r="{p.X(1) - p.X(0):.1f}" fill="none" class="lt"/>')
    t = math.radians(40); c, s = math.cos(t), math.sin(t)
    o.append(line(p.X(0), p.Y(0), p.X(c), p.Y(s), 'lh', None)); o.append(line(p.X(c), p.Y(s), p.X(c), p.Y(0), 'ld', None))
    o.append(dot(p, c, s)); o.append(T(p.X(c) + 8, p.Y(s) - 6, '(cos θ, sin θ)', 'bd'))
    o.append(T(p.X(c) + 6, p.Y(s / 2) + 4, 'sin θ', 's')); o.append(T(p.X(c / 2), p.Y(0) + 16, 'cos θ', 's', 'middle'))
    o.append(T(p.X(0.25), p.Y(0.08), 'θ', 'bd')); o.append(T(p.X(0.25), p.Y(0.48), '1', 's'))
    for lab, (x, y) in (('(1, 0)', (1, 0)), ('(0, 1)', (0, 1)), ('(−1, 0)', (-1, 0)), ('(0, −1)', (0, -1))):
        o.append(dot(p, x, y, 'tf', 3)); o.append(T(p.X(x) + (8 if x >= 0 else -8), p.Y(y) + (-8 if y > 0 else 16), lab, 's', None if x >= 0 else 'end'))
    for lab, (x, y) in (('cos +, sin +', (1.05, 1.1)), ('cos −, sin +', (-1.05, 1.1)), ('cos −, sin −', (-1.05, -1.15)), ('cos +, sin −', (1.05, -1.15))):
        o.append(T(p.X(x), p.Y(y), lab, 's', 'middle'))
    o.append(T(560, 110, 'radius 1 ⇒ hypotenuse = 1', 's')); o.append(T(560, 135, 'so opposite = sin θ, adjacent = cos θ', 's'))
    o.append(T(560, 160, 'x² + y² = 1 ⇒ sin²θ + cos²θ = 1', 'bd'))
    return ''.join(o)
R['UNITCIRCLE'] = _unitcircle()

def _waves():
    p = Panel(80, 30, 760, 180, (0, 4 * math.pi), (-1.3, 1.3)); o = [axes0(p, 'θ', '', ticks=False)]
    xs = np.linspace(0, 4 * math.pi, 400)
    o.append(p.curve(xs, np.sin(xs), 'lt')); o.append(p.curve(xs, np.cos(xs), 'lh'))
    for v, lab in ((math.pi / 2, 'π/2'), (math.pi, 'π'), (3 * math.pi / 2, '3π/2'), (2 * math.pi, '2π'), (3 * math.pi, '3π'), (4 * math.pi, '4π')):
        o.append(line(p.X(v), p.Y(0) - 3, p.X(v), p.Y(0) + 3, 'l', None)); o.append(T(p.X(v), p.Y(0) + 16, lab, 's', 'middle'))
    for v in (1, -1): o.append(T(p.X(0) - 6, p.Y(v) + 4, str(v), 's', 'end')); o.append(line(p.X(0), p.Y(v), p.X(4 * math.pi), p.Y(v), 'ld', None))
    o.append(T(p.X(0.9), p.Y(1.18), 'sin θ', 'bd')); o.append(T(p.X(0.05) + 8, p.Y(1.18), '', 's'))
    o.append(T(p.X(6.6), p.Y(1.18), 'cos θ', 'bd'))
    o.append(line(p.X(0), 236, p.X(2 * math.pi), 236, 'l', 'a')); o.append(T(p.X(math.pi), 252, 'one period = 2π', 's', 'middle'))
    return ''.join(o)
R['WAVES'] = _waves()

# ---------- Ch23 ----------
def _vectors():
    p = Panel(60, 20, 300, 220, (0, 5), (0, 4)); o = [axes0(p, xt=range(1, 6), yt=range(1, 5))]
    o.append(line(p.X(0), p.Y(0), p.X(3), p.Y(1), 'lt', 'at')); o.append(line(p.X(3), p.Y(1), p.X(4), p.Y(3), 'lh', 'ah'))
    o.append(line(p.X(0), p.Y(0), p.X(4), p.Y(3), 'l', 'a'))
    o.append(T(p.X(1.6), p.Y(0.5) + 14, 'a = (3, 1)', 'bd')); o.append(T(p.X(3.6) + 6, p.Y(2), 'b = (1, 2)', 'bd'))
    o.append(T(p.X(1.4), p.Y(2.1), 'a + b = (4, 3)', 'bd', 'end'))
    q = Panel(520, 20, 320, 220, (0, 5), (0, 4)); o.append(axes0(q, ticks=False))
    u = np.array([3.0, 3.2]); v = np.array([4.5, 1.0])
    o.append(line(q.X(0), q.Y(0), q.X(u[0]), q.Y(u[1]), 'lt', 'at')); o.append(line(q.X(0), q.Y(0), q.X(v[0]), q.Y(v[1]), 'lh', 'ah'))
    proj = (u @ v) / (v @ v) * v
    o.append(line(q.X(u[0]), q.Y(u[1]), q.X(proj[0]), q.Y(proj[1]), 'ld', None))
    o.append(T(q.X(u[0]) + 6, q.Y(u[1]), 'u', 'bd')); o.append(T(q.X(v[0]) + 6, q.Y(v[1]), 'v', 'bd'))
    o.append(path(f'M{q.X(0.9):.1f},{q.Y(0.2):.1f} A40,40 0 0,0 {q.X(0.66):.1f},{q.Y(0.7):.1f}', 'l', None)); o.append(T(q.X(1.0), q.Y(0.55), 'θ', 'bd'))
    o.append(T(q.X(proj[0]), q.Y(proj[1]) + 18, 'projection of u on v', 's', 'middle'))
    return ''.join(o)
R['VECTORS'] = _vectors()

# ---------- Ch24 ----------
def _limits():
    o = []
    p = Panel(40, 30, 230, 170, (0, 4), (0, 4)); o.append(p.frame(title='continuous'))
    xs = np.linspace(0, 4, 100); o.append(p.curve(xs, 1 + 0.8 * np.sin(xs) + 0.4 * xs, 'lt'))
    q = Panel(340, 30, 230, 170, (0, 20000), (0, 2000)); o.append(q.frame(title='a jump: no limit at 10,000'))
    o.append(line(q.X(0), q.Y(1500), q.X(10000), q.Y(1500), 'lt', None)); o.append(line(q.X(10000), q.Y(0) - 2, q.X(20000), q.Y(0) - 2, 'lt', None))
    o.append(circ(q.X(10000), q.Y(1500), 4, 'w')); o.append(circ(q.X(10000), q.Y(0) - 2, 4, 'tf'))
    o.append(T(q.X(2000), q.Y(1500) - 8, '1,500', 's')); o.append(T(q.X(10000), q.Y(0) + 16, '10,000', 's', 'middle'))
    r = Panel(640, 30, 230, 170, (0, 2.2), (0, 3.4)); o.append(r.frame(title='a hole: limit 2 exists'))
    xs = np.linspace(0, 2.2, 100); o.append(r.curve(xs, xs + 1, 'lt')); o.append(circ(r.X(1), r.Y(2), 4.5, 'w'))
    o.append(T(r.X(1) + 8, r.Y(2) + 16, 'x = 1, value 2 missing', 's'))
    return ''.join(o)
R['LIMITS'] = _limits()

# ---------- Ch25 ----------
def _tangent():
    p = Panel(200, 20, 460, 240, (0, 5.3), (0, 26)); o = [axes0(p, xt=range(1, 6), yt=[5, 10, 15, 20, 25])]
    xs = np.linspace(0, 5.1, 200); o.append(p.curve(xs, xs ** 2, 'lt'))
    for x2, cls in ((5, 'ld'), (4, 'ld'), (3.5, 'ld')):
        m = (x2 ** 2 - 9) / (x2 - 3); xa = np.array([2.2, 5.2]); o.append(p.curve(xa, 9 + m * (xa - 3), cls)); o.append(dot(p, x2, x2 ** 2, 'tf', 3))
    xa = np.array([1.6, 4.6]); o.append(p.curve(xa, 9 + 6 * (xa - 3), 'lh'))
    o.append(dot(p, 3, 9)); o.append(T(p.X(3) + 10, p.Y(9) + 16, '(3, 9)', 'bd'))
    o.append(T(700, 80, 'secant slopes: 8, 7, 6.5, …', 's')); o.append(T(700, 105, 'tangent slope: 6', 'bd'))
    o.append(T(700, 130, 'y = x², f′(x) = 2x', 's'))
    return ''.join(o)
R['TANGENT'] = _tangent()

# ---------- Ch26 ----------
def _critical():
    p = Panel(200, 15, 460, 170, (-2.3, 2.3), (-3, 3)); o = [axes0(p, ticks=False)]
    xs = np.linspace(-2.2, 2.2, 200); o.append(p.curve(xs, xs ** 3 - 3 * xs, 'lt'))
    for x, y, lab in ((-1, 2, 'local max, f′ = 0'), (1, -2, 'local min, f′ = 0')):
        o.append(line(p.X(x - 0.6), p.Y(y), p.X(x + 0.6), p.Y(y), 'lh', None)); o.append(dot(p, x, y))
        o.append(T(p.X(x), p.Y(y) + (-10 if y > 0 else 20), lab, 's', 'middle'))
    for x0, x1, s in ((-2.3, -1, '+'), (-1, 1, '−'), (1, 2.3, '+')):
        o.append(T(p.X((x0 + x1) / 2), 222, f"f′ {s}", 'bd', 'middle'))
    o.append(line(p.px, 205, p.px + p.pw, 205, 'l', None))
    for x in (-1, 1): o.append(line(p.X(x), 198, p.X(x), 212, 'l', None))
    o.append(T(700, 90, 'f(x) = x³ − 3x', 'bd'))
    return ''.join(o)
R['CRITICAL'] = _critical()

# ---------- Ch27 ----------
def _riemann():
    o = []
    for i, n in enumerate((4, 20)):
        p = Panel(60 + i * 430, 25, 360, 200, (0, 3.2), (0, 10)); o.append(axes0(p, ticks=False))
        h = 3 / n
        for k in range(n):
            x = k * h; o.append(box(p.X(x), p.Y(x ** 2), p.X(x + h) - p.X(x), p.Y(0) - p.Y(x ** 2), 't', 0))
        xs = np.linspace(0, 3.15, 200); o.append(p.curve(xs, xs ** 2, 'lh'))
        o.append(T(p.X(1.6), 245, f'{n} rectangles', 'bd', 'middle'))
    return ''.join(o)
R['RIEMANN'] = _riemann()

# ---------- Ch28 ----------
def _contour():
    p = Panel(200, 20, 440, 250, (-0.5, 6.5), (-3.5, 1.5)); o = [axes0(p, ticks=False)]
    f = lambda x, y: (x - 3) ** 2 + 2 * (y + 1) ** 2
    for c in (0.5, 2, 4.5, 8, 12.5):
        ts = np.linspace(0, 2 * math.pi, 120)
        xs = 3 + math.sqrt(c) * np.cos(ts); ys = -1 + math.sqrt(c / 2) * np.sin(ts)
        o.append(poly([(p.X(a), p.Y(b)) for a, b in zip(xs, ys)], 'l'))
    o.append(dot(p, 3, -1, 'tf')); o.append(T(p.X(3) + 8, p.Y(-1) + 4, 'minimum (3, −1)', 's'))
    for (x, y) in ((5.2, -1.6), (1.0, 0.3), (4.6, 0.2)):
        gx, gy = 2 * (x - 3), 4 * (y + 1); n = math.hypot(gx, gy)
        o.append(line(p.X(x), p.Y(y), p.X(x + 0.6 * gx / n), p.Y(y + 0.6 * gy / n), 'lh', 'ah'))
    pts = [(0.0, 0.0)]; x, y = 0.0, 0.0
    for _ in range(10):
        x, y = x - 0.1 * 2 * (x - 3), y - 0.1 * 4 * (y + 1); pts.append((x, y))
    o.append(poly([(p.X(a), p.Y(b)) for a, b in pts], 'lt'))
    for a, b in pts: o.append(dot(p, a, b, 'tf', 2.5))
    o.append(T(p.X(0) + 8, p.Y(0) - 8, 'start (0, 0)', 's'))
    o.append(T(680, 100, 'red arrows: gradient (uphill)', 's')); o.append(T(680, 124, 'teal path: descent steps', 's'))
    return ''.join(o)
R['CONTOUR'] = _contour()

# ---------- Ch29 ----------
def _transform():
    o = []
    p = Panel(60, 30, 260, 200, (-0.5, 3.6), (-0.5, 4.3)); o.append(axes0(p, ticks=False))
    o.append(area([(p.X(0), p.Y(0)), (p.X(1), p.Y(0)), (p.X(1), p.Y(1)), (p.X(0), p.Y(1))], 't', 0.5))
    o.append(line(p.X(0), p.Y(0), p.X(1), p.Y(0), 'lh', 'ah')); o.append(line(p.X(0), p.Y(0), p.X(0), p.Y(1), 'lt', 'at'))
    o.append(T(p.X(1), p.Y(0) + 16, 'e₁', 'bd')); o.append(T(p.X(0) - 18, p.Y(1), 'e₂', 'bd')); o.append(T(p.X(0.5), p.Y(1.4), 'area 1', 's', 'middle'))
    o.append(line(360, 130, 470, 130)); o.append(T(415, 118, 'A = [2 1 ; 1 3]', 'bd', 'middle'))
    q = Panel(520, 30, 320, 200, (-0.5, 3.6), (-0.5, 4.3)); o.append(axes0(q, ticks=False))
    o.append(area([(q.X(0), q.Y(0)), (q.X(2), q.Y(1)), (q.X(3), q.Y(4)), (q.X(1), q.Y(3))], 't', 0.5))
    o.append(line(q.X(0), q.Y(0), q.X(2), q.Y(1), 'lh', 'ah')); o.append(line(q.X(0), q.Y(0), q.X(1), q.Y(3), 'lt', 'at'))
    o.append(T(q.X(2) + 6, q.Y(1) + 10, '(2, 1)', 'bd')); o.append(T(q.X(1) - 6, q.Y(3), '(1, 3)', 'bd', 'end'))
    o.append(T(q.X(1.9), q.Y(2.1), 'area 5', 's', 'middle'))
    return ''.join(o)
R['TRANSFORM'] = _transform()

# ---------- Ch31 ----------
def _eigen():
    A = np.array([[2.0, 1.0], [1.0, 3.0]]); vals, vecs = np.linalg.eigh(A); o = []
    for k, (title, mat) in enumerate((("before", np.eye(2)), ("after multiplying by A", A))):
        lim = 1.4 if k == 0 else 4.2
        p = Panel(70 + k * 430, 30, 330, 220, (-lim, lim), (-lim, lim)); o.append(axes0(p, ticks=False)); o.append(T(p.px + p.pw / 2, 270, title + ('  (scale × 3)' if k == 0 else ''), 'bd', 'middle'))
        for t in np.linspace(0, math.pi, 7)[:-1] + 0.2:
            v = np.array([math.cos(t), math.sin(t)]); w = mat @ v
            o.append(line(p.X(0), p.Y(0), p.X(w[0]), p.Y(w[1]), 'ld', 'a'))
        for i in range(2):
            v = vecs[:, i]; w = mat @ v
            o.append(line(p.X(0), p.Y(0), p.X(w[0]), p.Y(w[1]), 'lh' if i == 1 else 'lt', 'ah' if i == 1 else 'at'))
            if k == 1: o.append(T(p.X(w[0]) + (6 if w[0] > 0 else -6), p.Y(w[1]) - 6, f'× {vals[i]:.2f}', 'bd', None if w[0] > 0 else 'end'))
    return ''.join(o)
R['EIGEN'] = _eigen()

def _pcafig():
    rng = np.random.default_rng(16)
    h = rng.normal(170, 8, 500); w = 0.9 * (h - 170) + rng.normal(70, 4, 500)
    X = np.column_stack([h, w]); m = X.mean(axis=0); C = np.cov(X.T); vals, vecs = np.linalg.eigh(C)
    p = Panel(240, 20, 420, 240, (140, 202), (42, 100)); o = [p.frame('height (cm)', 'weight (kg)')]
    for a, b in X: o.append(circ(p.X(a), p.Y(b), 2, 'tf', 0.45))
    for i, cls in ((1, 'lh'), (0, 'lt')):
        v = vecs[:, i] * math.sqrt(vals[i]) * 2
        if v[0] < 0: v = -v
        o.append(line(p.X(m[0]), p.Y(m[1]), p.X(m[0] + v[0]), p.Y(m[1] + v[1]), cls, 'ah' if i == 1 else 'at'))
    o.append(T(700, 90, 'first component: 94 % of variance', 's')); o.append(T(700, 114, 'second component: 6 %', 's'))
    for v in (150, 170, 190): o.append(p.xtick(v))
    for v in (50, 70, 90): o.append(p.ytick(v))
    return ''.join(o)
R['PCAFIG'] = _pcafig()

# ---------- Ch32 ----------
def _convex():
    o = []
    p = Panel(50, 30, 360, 170, (-2, 2), (0, 4.5)); o.append(p.frame(title='convex: one global minimum'))
    xs = np.linspace(-2, 2, 100); o.append(p.curve(xs, xs ** 2, 'lt'))
    o.append(line(p.X(-1.5), p.Y(2.25), p.X(1.0), p.Y(1.0), 'ld', None)); o.append(dot(p, 0, 0))
    q = Panel(490, 30, 360, 170, (-2.2, 2.2), (-1.5, 3.5)); o.append(q.frame(title='non-convex: local minima'))
    f = lambda x: 0.5 * x ** 4 - 1.6 * x ** 2 + 0.4 * x + 1.5
    xs = np.linspace(-2.1, 2.1, 200); o.append(q.curve(xs, f(xs), 'lt'))
    xm = [x for x in xs[1:-1] if f(x) < f(x - 0.021) and f(x) < f(x + 0.021)]
    for x in xm: o.append(dot(q, x, f(x)))
    o.append(T(q.X(1.3), q.Y(f(1.3)) + 22, 'local minimum', 's', 'middle')); o.append(T(q.X(-1.3), q.Y(f(-1.3)) + 22, 'global minimum', 's', 'middle'))
    return ''.join(o)
R['CONVEX'] = _convex()

# ---------- Ch33 ----------
def _complex():
    p = Panel(220, 20, 300, 230, (-3, 4), (-1.5, 4)); o = [axes0(p, 'real', 'imaginary', xt=[-2, -1, 1, 2, 3], yt=[1, 2, 3])]
    o.append(f'<circle cx="{p.X(0)}" cy="{p.Y(0)}" r="{p.X(1) - p.X(0):.1f}" fill="none" class="ld"/>')
    o.append(line(p.X(0), p.Y(0), p.X(3), p.Y(2), 'lt', 'at')); o.append(T(p.X(3) + 6, p.Y(2), 'z = 3 + 2i', 'bd'))
    o.append(line(p.X(0), p.Y(0), p.X(-2), p.Y(3), 'lh', 'ah')); o.append(T(p.X(-2) - 6, p.Y(3), 'i·z = −2 + 3i', 'bd', 'end'))
    o.append(dot(p, 0, 1, 'tf', 3)); o.append(T(p.X(0) + 6, p.Y(1) - 4, 'i', 's'))
    o.append(T(600, 100, '|z| = √(3² + 2²) ≈ 3.61', 's')); o.append(T(600, 124, 'multiplying by i: turn 90°', 's'))
    o.append(T(600, 148, 'e<tspan dy="-6" font-size="10">iθ</tspan><tspan dy="6"> = cos θ + i sin θ</tspan>', 'bd'))
    return ''.join(o)
R['COMPLEX'] = _complex()

# ---------- Ch34 ----------
def _floatbits():
    x0, w = 60, 780; unit = w / 64; o = []
    o.append(box(x0, 40, unit, 40, 'hf', 0)); o.append(box(x0 + unit, 40, 11 * unit, 40, 'b', 0)); o.append(box(x0 + 12 * unit, 40, 52 * unit, 40, 'tf', 0))
    o.append(T(x0 + unit / 2, 100, 'sign', 's', 'middle')); o.append(T(x0 + 6.5 * unit, 66, 'exponent (11 bits)', 'bd', 'middle'))
    o.append(T(x0 + 38 * unit, 66, 'fraction (52 bits)', tc('tf'), 'middle'))
    o.append(T(450, 135, 'value = (−1)<tspan dy="-6" font-size="9">sign</tspan><tspan dy="6"> × 1.fraction × 2</tspan><tspan dy="-6" font-size="9">exponent − 1023</tspan>', 'bd', 'middle'))
    o.append(T(450, 160, '≈ 15–16 significant decimal digits; largest ≈ 1.8 × 10<tspan dy="-6" font-size="9">308</tspan>', 's', 'middle'))
    return ''.join(o)
R['FLOATBITS'] = _floatbits()

# ---------- Ch35 ----------
def _newton():
    p = Panel(200, 20, 460, 230, (0.8, 2.2), (-1.5, 2.8)); o = [axes0(p, ticks=False)]
    xs = np.linspace(0.8, 2.15, 200); o.append(p.curve(xs, xs ** 2 - 2, 'lt'))
    x = 2.0
    for k in range(2):
        y = x * x - 2; xn = x - y / (2 * x)
        o.append(line(p.X(x), p.Y(0), p.X(x), p.Y(y), 'ld', None)); o.append(line(p.X(x), p.Y(y), p.X(xn), p.Y(0), 'lh', None))
        o.append(dot(p, x, y, 'hf', 3.5)); o.append(T(p.X(x), p.Y(0) + 16, f'x{k}' if k == 0 else 'x1', 's', 'middle'))
        x = xn
    o.append(T(p.X(x) - 4, p.Y(0) + 16, 'x2', 's', 'end')); o.append(dot(p, math.sqrt(2), 0, 'tf', 3.5))
    o.append(T(p.X(math.sqrt(2)) - 4, p.Y(0) - 8, '√2', 'bd', 'end'))
    o.append(T(700, 100, 'x₀ = 2', 's')); o.append(T(700, 124, 'x₁ = 1.5', 's')); o.append(T(700, 148, 'x₂ = 1.41667', 's'))
    return ''.join(o)
R['NEWTON'] = _newton()

# ---------- Ch36 ----------
def _quad():
    f = lambda x: 0.6 + 0.5 * np.sin(1.6 * x) + 0.15 * x; o = []
    for k, name in enumerate(('rectangles', 'trapezoids', 'Simpson (parabolas)')):
        p = Panel(40 + k * 290, 20, 240, 170, (0, 4), (0, 1.6)); o.append(axes0(p, ticks=False))
        xs = np.linspace(0, 4, 5)
        if k == 0:
            for a in xs[:-1]: o.append(box(p.X(a), p.Y(f(a)), p.X(a + 1) - p.X(a), p.Y(0) - p.Y(f(a)), 't', 0))
        elif k == 1:
            for a in xs[:-1]: o.append(area([(p.X(a), p.Y(0)), (p.X(a), p.Y(f(a))), (p.X(a + 1), p.Y(f(a + 1))), (p.X(a + 1), p.Y(0))], 't', 0.6))
        else:
            for a in (0, 2):
                xx = np.array([a, a + 1, a + 2]); c = np.polyfit(xx, f(xx), 2); t = np.linspace(a, a + 2, 40)
                o.append(area([(p.X(a), p.Y(0))] + [(p.X(u), p.Y(np.polyval(c, u))) for u in t] + [(p.X(a + 2), p.Y(0))], 't', 0.6))
        t = np.linspace(0, 4, 200); o.append(p.curve(t, f(t), 'lh')); o.append(T(p.px + p.pw / 2, 220, name, 'bd', 'middle'))
    return ''.join(o)
R['QUAD'] = _quad()

# ---------- Ch37 ----------
def _projection():
    o = [area([(150, 200), (560, 200), (700, 110), (290, 110)], 'b', 1)]
    o.append(T(200, 190, 'all predictions Xb', 's'))
    O = (330, 180); yh = (520, 150); y = (520, 30)
    o.append(line(*O, *yh, 'lt', 'at')); o.append(line(*O, *y, 'l', 'a')); o.append(line(*yh, *y, 'lh', 'ah'))
    o.append(box(520, 136, 12, 12, 'w', 0))
    o.append(T(yh[0] + 10, yh[1] + 22, 'ŷ = Xb (fitted)', 'bd')); o.append(T(y[0] + 10, y[1] + 4, 'y (data)', 'bd'))
    o.append(T(yh[0] + 10, 90, 'residual y − ŷ, perpendicular', 's'))
    o.append(T(760, 70, 'Xᵀ(y − Xb) = 0', 'bd')); o.append(T(760, 94, '⇒ XᵀXb = Xᵀy', 'bd'))
    return ''.join(o)
R['PROJECTION'] = _projection()

# ---------- Ch38 ----------
def _mapfig():
    left = ["Fractions, %", "Powers, logs", "Sums Σ", "Functions, graphs", "Distance, angles", "Derivatives",
            "Integrals", "Vectors, matrices", "Eigenvectors", "Optimisation", "Numerical methods"]
    right = ["Probability", "Mean, variance", "Distributions", "Likelihood, MLE", "Regression", "PCA",
             "ML training", "Intervals, tests"]
    links = {0: [0, 1, 7], 1: [2, 3, 6], 2: [1, 3, 4], 3: [2, 4], 4: [1, 5, 6], 5: [3, 6], 6: [0, 2, 7],
             7: [4, 5, 6], 8: [5], 9: [3, 4, 6], 10: [2, 4, 6, 7]}
    o = []; ly = lambda i: 20 + i * 32; ry = lambda j: 30 + j * 42
    for i, ts in links.items():
        for j in ts: o.append(line(270, ly(i) + 12, 600, ry(j) + 14, 'ld', None))
    for i, s in enumerate(left): o.append(box(90, ly(i), 180, 24, 'b', 6)); o.append(T(180, ly(i) + 17, s, 'bd', 'middle'))
    for j, s in enumerate(right): o.append(box(600, ry(j), 200, 28, 'tf', 6)); o.append(T(700, ry(j) + 19, s, tc('tf'), 'middle'))
    return ''.join(o)
R['MAPFIG'] = _mapfig()

# ---------- Ch39 ----------
def _logregfig():
    rng = np.random.default_rng(39); n = 1000
    hours = rng.uniform(0, 10, n); passed = rng.random(n) < 1 / (1 + np.exp(-(-4 + 0.8 * hours)))
    p = Panel(120, 20, 640, 220, (0, 10), (-0.05, 1.05)); o = [p.frame('hours studied', 'P(pass)')]
    for hrs, ok in list(zip(hours, passed))[:250]:
        o.append(circ(p.X(hrs), p.Y(1.0 if ok else 0.0) + rng.uniform(-5, 5), 2.2, 'tf' if ok else 'hf', 0.35))
    xs = np.linspace(0, 10, 200); o.append(p.curve(xs, 1 / (1 + np.exp(-(-3.989 + 0.787 * xs))), 'lt'))
    pr = 1 / (1 + math.exp(-(-3.989 + 0.787 * 6)))
    o.append(line(p.X(6), p.Y(0), p.X(6), p.Y(pr), 'ld', None)); o.append(line(p.X(0), p.Y(pr), p.X(6), p.Y(pr), 'ld', None))
    o.append(dot(p, 6, pr)); o.append(T(p.X(6) + 8, p.Y(pr) + 16, '6 h → 0.675', 'bd'))
    for v in (0, 2, 4, 6, 8, 10): o.append(p.xtick(v))
    for v in (0, 0.5, 1): o.append(p.ytick(v, f'{v:g}'))
    return ''.join(o)
R['LOGREGFIG'] = _logregfig()
