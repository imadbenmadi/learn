def T(x, y, s, cls='s', anchor=None, extra=''):
    a = f' text-anchor="{anchor}"' if anchor else ''
    return f'<text x="{x:.1f}" y="{y:.1f}"{a} class="{cls}"{extra}>{s}</text>'
def box(x, y, w, h, cls='b', rx=6):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" class="{cls}"/>'
def line(x1, y1, x2, y2, cls='l', end='a', start=None):
    m = f' marker-end="url(#{end})"' if end else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"{m}/>'
def path(d, cls='l', end='a'):
    m = f' marker-end="url(#{end})"' if end else ''
    return f'<path d="{d}" class="{cls}" fill="none"{m}/>'
def tc(cls, base='bd'):
    return ('wt bd' if base == 'bd' else 'wt') if cls in ('tf', 'hf') else base
def card(x, y, w, h, title, lines=(), cls='b', rx=8):
    n = len(lines); block = 18 + 16 * (n - 1) if n else 0; ty = y + h / 2 - block / 2 + 5
    out = [box(x, y, w, h, cls, rx), T(x + w / 2, ty, title, tc(cls, 'bd'), 'middle')]
    for i, l in enumerate(lines): out.append(T(x + w / 2, ty + 18 + 16 * i, l, tc(cls, 's'), 'middle'))
    return ''.join(out)
def flow(items, y, h, x0=20, gap=26, total=860):
    n = len(items); w = (total - gap * (n - 1)) / n; out, xs = [], []
    for i, (name, lines_, cls) in enumerate(items):
        x = x0 + i * (w + gap); xs.append(x); out.append(card(x, y, w, h, name, lines_, cls))
        if i: out.append(line(x - gap + 1, y + h / 2, x - 2, y + h / 2, 'lt', 'at'))
    return ''.join(out), xs, w
def poly(pts, cls='l', end=None):
    return path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), cls, end)
