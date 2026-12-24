import sys, math
sys.path.insert(0, '/home/claude/books')
from figlib import *
R = globals().setdefault("R", {})

def axes(x0, y0, x1, y1, xl='', yl=''):
    o = [line(x0, y1, x1, y1, 'l', None), line(x0, y0, x0, y1, 'l', None)]
    if xl: o.append(T(x1, y1 + 18, xl, 's', 'end'))
    if yl: o.append(T(x0 + 6, y0 + 4, yl, 's'))
    return ''.join(o)

def _bigo():
    o = [axes(70, 20, 860, 270, 'n', 'operations')]
    xs = [i / 10 for i in range(0, 61)]
    def curve(f, cls):
        pts = [(70 + x / 6 * 790, 270 - min(f(x), 200) / 200 * 250) for x in xs if f(x) <= 200 or x == xs[-1]]
        return poly(pts, cls)
    o.append(curve(lambda n: 28 * n * n, 'lh')); o.append(curve(lambda n: 3 * n * n + 5 * n + 20, 'lt')); o.append(curve(lambda n: 3 * n * n, 'ld'))
    o.append(T(300, 40, 'c·g(n) = 28n²', 's')); o.append(T(560, 110, 'f(n) = 3n² + 5n + 20', 's')); o.append(T(700, 175, '3n²', 's'))
    o.append(line(70 + 1 / 6 * 790, 20, 70 + 1 / 6 * 790, 270, 'ld', None)); o.append(T(70 + 1 / 6 * 790 + 4, 262, 'n₀ = 1', 's'))
    return ''.join(o)
R['BIGO'] = _bigo()

def _curves():
    o = [axes(70, 20, 860, 270, 'n (1 to 30)', 'steps')]
    fs = [('log n', lambda n: math.log2(n), 'ld'), ('n', lambda n: n, 'l'), ('n log n', lambda n: n * math.log2(n), 'lt'),
          ('n²', lambda n: n * n, 'lh'), ('2ⁿ', lambda n: 2 ** n, 'lh')]
    for name, f, cls in fs:
        pts = []
        for i in range(1, 301):
            n = i / 10; v = f(n)
            if v > 300: break
            pts.append((70 + n / 30 * 790, 270 - v / 300 * 250))
        o.append(poly(pts, cls)); x, y = pts[-1]; o.append(T(x + 4, max(y, 30), name, 'bd'))
    return ''.join(o)
R['CURVES'] = _curves()

def _rectree():
    o = []
    levels = [(1, 'cn'), (2, 'cn/2'), (4, 'cn/4'), (8, 'c n/8')]
    for k, (cnt, lab) in enumerate(levels):
        y = 25 + k * 62; w = 700 / cnt
        for i in range(cnt):
            x = 60 + i * w + w / 2
            o.append(box(x - min(70, w / 2 - 4), y, 2 * min(70, w / 2 - 4), 30, 't' if k < 3 else 'b', 5)); o.append(T(x, y + 20, lab, 's', 'middle'))
            if k:
                px = 60 + (i // 2) * (700 / (cnt // 2)) + (700 / (cnt // 2)) / 2; o.append(line(px, y - 32, x, y, 'l', None))
        o.append(T(790, y + 20, 'level total: cn', 'bd'))
    o.append(T(60, 275, '… log₂ n levels until size 1  →  total cn · log₂ n = Θ(n log n)', 's'))
    return ''.join(o)
R['RECTREE'] = _rectree()

def _amort():
    o = [axes(60, 20, 860, 200, 'append number', 'cost')]
    for i in range(1, 65):
        c = 1 + (i - 1 if (i - 1) and ((i - 1) & (i - 2)) == 0 else 0)
        h = c * 2.6; x = 60 + i * 12
        o.append(box(x, 200 - h, 8, h, 'hf' if c > 1 else 't', 1))
    y = 200 - 3 * 2.6; o.append(line(60, y, 860, y, 'lt', None)); o.append(T(840, y - 6, 'amortised ≈ 3', 's', 'end'))
    o.append(T(470, 70, 'copy all elements when full (sizes 1, 2, 4, 8, 16, 32)', 's'))
    return ''.join(o)
R['AMORT'] = _amort()

def _arraymem():
    o = []; vals = [7, 3, 9, 1, 4, 8, 2, 6]
    for i, v in enumerate(vals):
        x = 120 + i * 80
        o.append(box(x, 50, 76, 44, 'tf' if i == 5 else 't', 3)); o.append(T(x + 38, 78, str(v), tc('tf' if i == 5 else 't', 'bd'), 'middle'))
        o.append(T(x + 38, 40, f'[{i}]', 's', 'middle')); o.append(T(x + 38, 112, str(1000 + 4 * i), 's', 'middle'))
    o.append(T(20, 78, 'int[] a', 'bd')); o.append(T(20, 112, 'address', 's'))
    o.append(T(120, 150, 'a[5] → 1000 + 4 × 5 = 1020: one multiply and add, O(1)', 's'))
    for i in range(2, 7): o.append(path(f'M{120 + i * 80 + 60},128 C{120 + i * 80 + 75},150 {120 + (i + 1) * 80 + 5},150 {120 + (i + 1) * 80 + 20},128', 'lh', 'ah'))
    o.append(T(120, 185, 'insert at index 2: shift elements 2..7 right, O(n)', 's'))
    return ''.join(o)
R['ARRAYMEM'] = _arraymem()

def _linked():
    o = []; o.append(T(20, 37, 'singly', 'bd'))
    for i, v in enumerate([7, 3, 9]):
        x = 120 + i * 180; o.append(box(x, 15, 60, 34, 't', 4)); o.append(T(x + 30, 37, str(v), 'bd', 'middle'))
        o.append(box(x + 60, 15, 34, 34, 'b', 4)); o.append(line(x + 80, 32, x + 178, 32))
    o.append(T(660, 37, 'null', 's')); o.append(T(112, 37, 'head →', 's', 'end'))
    o.append(T(20, 140, 'doubly', 'bd'))
    labels = ['head', '7', '3', '9', 'tail']
    for i, v in enumerate(labels):
        x = 110 + i * 150; cls = 'w' if v in ('head', 'tail') else 't'
        o.append(box(x, 120, 90, 40, cls, 4)); o.append(T(x + 45, 145, v, 'bd', 'middle'))
        if i < 4:
            o.append(line(x + 90, 132, x + 148, 132, 'lt', 'at')); o.append(line(x + 150, 150, x + 92, 150, 'lh', 'ah'))
    o.append(T(110, 200, 'sentinel head and tail remove empty-list special cases; prev pointers allow O(1) unlink', 's'))
    return ''.join(o)
R['LINKED'] = _linked()

def _ring():
    o = []; cx, cy, r = 220, 115, 85
    for i in range(8):
        a = math.radians(i * 45 - 90); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        occ = i in (6, 7, 0, 1)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" class="{"t" if occ else "w"}"/>'); o.append(T(x, y + 4, str(i), 'bd', 'middle'))
    o.append(T(cx, cy + 4, 'capacity 8', 's', 'middle'))
    o.append(T(460, 60, 'head = 6 (next to dequeue)', 's')); o.append(T(460, 85, 'tail = (head + size) % 8 = 2', 's'))
    o.append(T(460, 110, 'size = 4: slots 6, 7, 0, 1', 's'))
    o.append(T(460, 150, 'enqueue: write at tail, size++', 's')); o.append(T(460, 175, 'dequeue: read at head, head = (head + 1) % 8', 's'))
    o.append(T(460, 200, 'full: copy into a 2× array in queue order', 's'))
    return ''.join(o)
R['RING'] = _ring()

def _hash():
    o = []; keys = [('apple', 3), ('kiwi', 6), ('plum', 3), ('fig', 0)]
    for k, (name, b) in enumerate(keys):
        y = 30 + k * 55; o.append(card(20, y, 110, 36, name, [], 'w')); o.append(T(150, y + 22, f'hash % 8 = {b}', 's'))
        o.append(line(250, y + 18, 418, 30 + b * 27 + 12, 'l'))
    for i in range(8):
        y = 30 + i * 27; o.append(box(420, y, 60, 24, 'tf' if i in (0, 3, 6) else 'b', 3)); o.append(T(450, y + 17, str(i), tc('tf' if i in (0, 3, 6) else 'b', 's'), 'middle'))
    for b, chain in ((0, ['fig']), (3, ['apple', 'plum']), (6, ['kiwi'])):
        y = 30 + b * 27
        for j, c in enumerate(chain):
            x = 520 + j * 120; o.append(box(x, y, 100, 24, 'h' if len(chain) > 1 else 't', 3)); o.append(T(x + 50, y + 17, c, 's', 'middle'))
            o.append(line(x - 38 if j == 0 else x - 18, y + 12, x - 2, y + 12))
    o.append(T(520, 250, 'bucket 3: collision, chain compared with equals()', 's'))
    return ''.join(o)
R['HASH'] = _hash()

def _tree(nodes, edges, cls_fn=lambda k: 't'):
    o = []
    for a, b in edges: o.append(line(nodes[a][0], nodes[a][1] + 14, nodes[b][0], nodes[b][1] - 14, 'l', None))
    for k, (x, y) in nodes.items():
        c = cls_fn(k); o.append(f'<circle cx="{x}" cy="{y}" r="16" class="{c}"/>'); o.append(T(x, y + 5, str(k).split('_')[0], tc(c, 'bd'), 'middle'))
    return ''.join(o)

def _bst():
    left = {4: (200, 40), 2: (120, 110), 6: (280, 110), 1: (80, 180), 3: (160, 180), 5: (240, 180), 7: (320, 180)}
    o = [T(200, 250, 'insert 4,2,6,1,3,5,7: height 2', 's', 'middle'), _tree(left, [(4, 2), (4, 6), (2, 1), (2, 3), (6, 5), (6, 7)])]
    chain = {k: (480 + (k - 1) * 55, 25 + (k - 1) * 33) for k in range(1, 8)}
    o.append(_tree(chain, [(k, k + 1) for k in range(1, 7)], lambda k: 'h'))
    o.append(T(560, 260, 'insert 1..7 in order: chain, height 6', 's'))
    return ''.join(o)
R['BST'] = _bst()

def _rotate():
    o = []
    a = {'y': (220, 40), 'x': (150, 110), 'C': (290, 110), 'A': (100, 180), 'B': (200, 180)}
    b = {'x': (660, 40), 'A': (590, 110), 'y': (730, 110), 'B': (680, 180), 'C': (780, 180)}
    for nodes, edges in ((a, [('y', 'x'), ('y', 'C'), ('x', 'A'), ('x', 'B')]), (b, [('x', 'A'), ('x', 'y'), ('y', 'B'), ('y', 'C')])):
        o.append(_tree(nodes, edges, lambda k: 'b' if k in 'ABC' else ('tf' if k == 'x' else 't')))
    o.append(line(360, 110, 520, 110, 'lt', 'at')); o.append(T(440, 100, 'rotateRight(y)', 's', 'middle'))
    o.append(T(450, 220, 'in-order stays A, x, B, y, C', 's', 'middle'))
    return ''.join(o)
R['ROTATE'] = _rotate()

def _btree():
    o = []
    o.append(card(370, 20, 160, 40, '30 | 60', [], 'tf'))
    leaves = ['5 10 20', '30 40 50', '60 70 80 90']
    for i, l in enumerate(leaves):
        x = 90 + i * 270; o.append(card(x, 130, 200, 40, l, [], 't')); o.append(line(410 + i * 40, 60, x + 100, 128))
        if i < 2: o.append(line(x + 200, 150, x + 268, 150, 'lh', 'ah'))
    o.append(T(90, 210, 'leaves linked: range 40..75 = one descent + sequential leaf reads', 's'))
    o.append(T(90, 232, 'real pages hold hundreds of keys: height ≈ 4 for a billion keys', 's'))
    return ''.join(o)
R['BTREE'] = _btree()

def _heap():
    nodes = {2: (200, 35), 5: (120, 100), 3: (280, 100), 9: (80, 170), 7: (160, 170), 8: (240, 170), 4: (320, 170)}
    o = [_tree(nodes, [(2, 5), (2, 3), (5, 9), (5, 7), (3, 8), (3, 4)])]
    arr = [2, 5, 3, 9, 7, 8, 4]
    for i, v in enumerate(arr):
        x = 440 + i * 60; o.append(box(x, 100, 56, 40, 'tf' if i == 0 else 't', 3)); o.append(T(x + 28, 126, str(v), tc('tf' if i == 0 else 't', 'bd'), 'middle')); o.append(T(x + 28, 92, str(i), 's', 'middle'))
    o.append(path('M528,142 C540,190 640,190 652,142', 'lt', 'at')); o.append(path('M528,142 C560,215 690,215 712,142', 'lt', 'at'))
    o.append(T(440, 235, 'children of i: 2i+1, 2i+2   parent: (i−1)/2', 's'))
    return ''.join(o)
R['HEAP'] = _heap()

def _triefig():
    nodes = {'root': (450, 30), 'c': (330, 85), 'd_1': (600, 85), 'a': (330, 140), 'o': (600, 140), 'r': (250, 195), 't': (410, 195), 'd': (190, 250), 'e': (310, 250)}
    ends = {'r', 't', 'd', 'e', 'o'}
    o = []
    for a, b in [('root', 'c'), ('root', 'd_1'), ('c', 'a'), ('d_1', 'o'), ('a', 'r'), ('a', 't'), ('r', 'd'), ('r', 'e')]:
        o.append(line(nodes[a][0], nodes[a][1] + 14, nodes[b][0], nodes[b][1] - 14, 'l', None))
    for k, (x, y) in nodes.items():
        c = 'tf' if k in ends else 't'; lab = '' if k == 'root' else k.split('_')[0]
        o.append(f'<circle cx="{x}" cy="{y}" r="15" class="{c}"/>'); o.append(T(x, y + 5, lab, tc(c, 'bd'), 'middle'))
    for k, w in (('r', 'car'), ('t', 'cat'), ('d', 'card'), ('e', 'care'), ('o', 'do')):
        x, y = nodes[k]; o.append(T(x + 20, y + 5, w, 's'))
    return ''.join(o)
R['TRIEFIG'] = _triefig()

def _graphrep():
    pos = {0: (60, 60), 1: (160, 40), 2: (130, 140), 3: (230, 170), 4: (290, 90)}
    o = []
    for u, v in [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4)]:
        (x1, y1), (x2, y2) = pos[u], pos[v]; d = math.hypot(x2 - x1, y2 - y1)
        o.append(line(x1 + (x2 - x1) * 17 / d, y1 + (y2 - y1) * 17 / d, x2 - (x2 - x1) * 19 / d, y2 - (y2 - y1) * 19 / d))
    for k, (x, y) in pos.items(): o.append(f'<circle cx="{x}" cy="{y}" r="16" class="t"/>'); o.append(T(x, y + 5, str(k), 'bd', 'middle'))
    adj = {0: '1, 2', 1: '2', 2: '3', 3: '4', 4: '—'}
    o.append(T(360, 30, 'adjacency list', 'bd'))
    for k, s_ in adj.items():
        y = 50 + k * 34; o.append(box(360, y, 30, 26, 'tf', 3)); o.append(T(375, y + 18, str(k), 'wt bd', 'middle')); o.append(T(400, y + 18, '→ ' + s_, 's'))
    o.append(T(560, 30, 'adjacency matrix', 'bd'))
    E = {(0, 1), (0, 2), (1, 2), (2, 3), (3, 4)}
    for i in range(5):
        for j in range(5):
            x, y = 580 + j * 50, 50 + i * 34; on = (i, j) in E
            o.append(box(x, y, 46, 30, 'tf' if on else 'w', 2)); o.append(T(x + 23, y + 20, '1' if on else '0', tc('tf' if on else 'w', 's'), 'middle'))
    o.append(T(560, 240, 'O(V²) memory, O(1) edge test', 's')); o.append(T(360, 240, 'O(V + E) memory', 's'))
    return ''.join(o)
R['GRAPHREP'] = _graphrep()

def _backtrack():
    o = []
    o.append(card(400, 10, 100, 30, 'empty', [], 'w'))
    first = [(1, 'h'), (2, 't'), (3, 't'), (4, 'h')]
    for i, (c, cls) in enumerate(first):
        x = 80 + i * 210; o.append(card(x, 70, 120, 30, f'r1: col {c}', [], cls)); o.append(line(450, 40, x + 60, 68, 'l', None))
    o.append(T(80, 120, 'dead ends after a few rows (pruned)', 's'))
    for i, (path, ok) in enumerate(((('r2: 4', 'r3: 1', 'r4: 3')), (('r2: 1', 'r3: 4', 'r4: 2')))):
        x0 = 290 + i * 210
        for k, lab in enumerate(path):
            y = 120 + k * 40; o.append(card(x0, y, 120, 30, lab, [], 'tf' if k == 2 else 't'))
            o.append(line(x0 + 60, y - 10, x0 + 60, y, 'l', None))
    o.append(T(290, 245, 'solutions: 2-4-1-3 and 3-1-4-2', 's'))
    for x in (80, 710): o.append(T(x + 60, 115, '✗', 'bd', 'middle'))
    return ''.join(o)
R['BACKTRACK'] = _backtrack()

def _partition():
    o = []
    before = [7, 2, 9, 4, 3, 8, 5]; after = [2, 4, 3, 5, 7, 9, 8]
    o.append(T(20, 32, 'before', 's')); o.append(T(20, 82, 'after', 's'))
    for i, v in enumerate(before):
        x = 90 + i * 50; o.append(box(x, 14, 46, 28, 'hf' if v == 5 else 'b', 3)); o.append(T(x + 23, 33, str(v), tc('hf' if v == 5 else 'b', 'bd'), 'middle'))
    for i, v in enumerate(after):
        x = 90 + i * 50; cls = 'hf' if v == 5 else ('t' if v < 5 else 'b')
        o.append(box(x, 64, 46, 28, cls, 3)); o.append(T(x + 23, 83, str(v), tc(cls, 'bd'), 'middle'))
    o.append(T(90, 112, '< pivot', 's')); o.append(T(290, 112, 'pivot in final place', 's'))
    o.append(T(520, 30, 'balanced pivots: log n levels', 'bd'))
    for lvl in range(4):
        n = 2 ** lvl; w = 320 / n
        for k in range(n): o.append(box(520 + k * w, 42 + lvl * 22, w - 3, 16, 't', 2))
    o.append(T(520, 150, 'min/max pivots: n levels', 'bd'))
    for lvl in range(6): o.append(box(520 + lvl * 10, 160 + lvl * 13, 320 - lvl * 10, 10, 'h', 2))
    return ''.join(o)
R['PARTITION'] = _partition()

def _firsttrue():
    o = []
    for i in range(12):
        x = 90 + i * 60; t = i >= 7
        o.append(box(x, 50, 56, 40, 'tf' if t else 'b', 4)); o.append(T(x + 28, 75, 'T' if t else 'F', tc('tf' if t else 'b', 'bd'), 'middle')); o.append(T(x + 28, 40, str(i), 's', 'middle'))
    o.append(T(20, 75, 'pred(i)', 's'))
    o.append(line(90 + 7 * 60 + 28, 140, 90 + 7 * 60 + 28, 94, 'lh', 'ah')); o.append(T(90 + 7 * 60 + 28, 160, 'answer: first true = 7', 's', 'middle'))
    o.append(T(90, 120, 'lo moves right past F, hi moves left onto T, until lo == hi', 's'))
    return ''.join(o)
R['FIRSTTRUE'] = _firsttrue()

def _window():
    o = []; s = 'abcabcbb'
    for i, c in enumerate(s):
        x = 90 + i * 70; inw = 3 <= i <= 5
        o.append(box(x, 50, 64, 44, 't' if inw else 'b', 4)); o.append(T(x + 32, 78, c, 'bd', 'middle')); o.append(T(x + 32, 40, str(i), 's', 'middle'))
    o.append(box(90 + 3 * 70 - 4, 46, 3 * 70 + 2, 52, 'dash', 6))
    o.append(T(90 + 3 * 70, 125, 'left', 's')); o.append(line(90 + 3 * 70 + 10, 112, 90 + 3 * 70 + 10, 98, 'lt', 'at'))
    o.append(T(90 + 5 * 70 + 40, 125, 'right', 's')); o.append(line(90 + 5 * 70 + 50, 112, 90 + 5 * 70 + 50, 98, 'lt', 'at'))
    o.append(T(90, 170, 'right adds a char; on a repeat, left jumps past its previous position; best length 3 ("abc")', 's'))
    return ''.join(o)
R['WINDOW'] = _window()

def _bfsdfs():
    pos = {'A': (130, 40), 'B': (70, 120), 'C': (190, 120), 'D': (40, 200), 'E': (110, 200), 'F': (220, 200)}
    E = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'), ('C', 'F')]
    o = []
    for off, title, order in ((0, 'BFS: layers 0 | 1 | 2', ['A', 'B', 'C', 'D', 'E', 'F']), (450, 'DFS: deep first', ['A', 'B', 'D', 'E', 'C', 'F'])):
        o.append(T(off + 130, 18, title, 'bd', 'middle'))
        for a, b in E: o.append(line(off + pos[a][0], pos[a][1] + 16, off + pos[b][0], pos[b][1] - 16, 'l', None))
        for k, (x, y) in pos.items():
            o.append(f'<circle cx="{off + x}" cy="{y}" r="17" class="t"/>'); o.append(T(off + x, y + 5, k, 'bd', 'middle'))
            o.append(T(off + x + 20, y - 12, str(order.index(k) + 1), 's'))
        o.append(T(off + 260, 120, ' → '.join(order), 's'))
    return ''.join(o)
R['BFSDFS'] = _bfsdfs()

def _mst():
    pos = {0: (80, 60), 1: (250, 40), 2: (420, 70), 3: (100, 200), 4: (270, 180), 5: (440, 210)}
    edges = [(0, 1, 4, 1), (1, 2, 2, 1), (0, 3, 1, 1), (3, 4, 3, 1), (4, 5, 6, 1), (1, 4, 7, 0), (2, 5, 9, 0), (2, 4, 8, 0), (0, 4, 5, 0)]
    o = []
    for u, v, w, inmst in edges:
        (x1, y1), (x2, y2) = pos[u], pos[v]
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{"lt" if inmst else "ld"}" style="{"stroke-width:4" if inmst else ""}"/>')
        o.append(T((x1 + x2) / 2 + 6, (y1 + y2) / 2 - 4, str(w), 'bd'))
    for k, (x, y) in pos.items(): o.append(f'<circle cx="{x}" cy="{y}" r="16" class="tf"/>'); o.append(T(x, y + 5, str(k), 'wt bd', 'middle'))
    o.append(T(530, 60, 'Kruskal: sort edges 1,2,3,4,5,6,…', 's')); o.append(T(530, 85, 'take edge unless endpoints already connected', 's'))
    o.append(T(530, 110, '(union-find); skip 5 (0–4 would close a cycle)', 's')); o.append(T(530, 150, 'MST = 1 + 2 + 3 + 4 + 6 = 16', 'bd'))
    return ''.join(o)
R['MST'] = _mst()

def _intervals():
    o = []; x0, sc = 60, 55
    meetings = [(0, 3, 1), (1, 4, 0), (3, 6, 1), (2, 10, 0), (5, 8, 0), (6, 9, 1), (9, 12, 1)]
    for k, (s, e, pick) in enumerate(meetings):
        y = 20 + k * 26; o.append(box(x0 + s * sc, y, (e - s) * sc - 3, 20, 'tf' if pick else 'b', 4)); o.append(T(x0 + s * sc + 6, y + 15, f'{s}–{e}', tc('tf' if pick else 'b', 's')))
    for t in range(0, 13, 3): o.append(T(x0 + t * sc, 210, str(t), 's', 'middle'))
    o.append(T(x0 + 13 * sc - 40, 60, 'earliest end first:', 's')); o.append(T(x0 + 13 * sc - 40, 80, '4 meetings', 'bd'))
    return ''.join(o)
R['INTERVALS'] = _intervals()

def _kmp():
    o = []; text = 'XABABACX'; pat1 = 'ABABAB'; pat2 = 'ABABAB'
    for i, c in enumerate(text): x = 90 + i * 56; o.append(box(x, 20, 52, 34, 'b', 3)); o.append(T(x + 26, 42, c, 'bd', 'middle'))
    o.append(T(20, 42, 'text', 's'))
    for i, c in enumerate(pat1):
        x = 90 + (i + 1) * 56; cls = 'h' if i == 5 else 't'; o.append(box(x, 70, 52, 34, cls, 3)); o.append(T(x + 26, 92, c, 'bd', 'middle'))
    o.append(T(20, 92, 'try 1', 's')); o.append(T(90 + 7 * 56 + 6, 92, 'mismatch at C', 's'))
    for i, c in enumerate(pat2):
        x = 90 + (i + 3) * 56; cls = 'tf' if i < 3 else 't'; o.append(box(x, 125, 52, 34, cls, 3)); o.append(T(x + 26, 147, c, tc(cls, 'bd'), 'middle'))
    o.append(T(20, 147, 'shift', 's'))
    o.append(T(90, 195, 'border of ABABA is ABA (length 3): shift by 2, keep comparing at the same text position', 's'))
    return ''.join(o)
R['KMP'] = _kmp()

def _skip():
    o = []; keys = [3, 7, 12, 19, 25, 31, 40]; lv = {3: 0, 7: 1, 12: 0, 19: 2, 25: 0, 31: 1, 40: 0}
    for i, k in enumerate(keys):
        x = 150 + i * 95
        for l in range(lv[k] + 1):
            y = 170 - l * 55; o.append(box(x, y, 50, 30, 'tf' if k == 25 else 't', 3)); o.append(T(x + 25, y + 20, str(k), tc('tf' if k == 25 else 't', 'bd'), 'middle'))
    for l in range(3):
        y = 170 - l * 55; o.append(box(40, y, 60, 30, 'w', 3)); o.append(T(70, y + 20, f'L{l}', 's', 'middle'))
        prev = 100
        for i, k in enumerate(keys):
            if lv[k] >= l: x = 150 + i * 95; o.append(line(prev, y + 15, x - 2, y + 15, 'l')); prev = x + 50
    o.append(T(40, 215, 'search 25: L2 to 19, next (end) too far → down; L1: 31 too far → down; L0: 25 found', 's'))
    return ''.join(o)
R['SKIP'] = _skip()

def _pnp():
    o = []
    o.append(f'<ellipse cx="330" cy="115" rx="300" ry="100" class="b"/>'); o.append(T(80, 60, 'NP', 'bd'))
    o.append(f'<ellipse cx="230" cy="125" rx="140" ry="65" class="t"/>'); o.append(T(230, 105, 'P', 'bd', 'middle'))
    o.append(T(230, 128, 'sorting, shortest paths,', 's', 'middle')); o.append(T(230, 146, 'MST, matching', 's', 'middle'))
    o.append(f'<ellipse cx="560" cy="115" rx="80" ry="60" class="h"/>'); o.append(T(560, 105, 'NP-complete', 'bd', 'middle'))
    o.append(T(560, 125, 'SAT, TSP (decision),', 's', 'middle')); o.append(T(560, 142, 'colouring', 's', 'middle'))
    o.append(T(680, 50, 'NP-hard: NP-complete and', 's')); o.append(T(680, 68, 'harder (optimisation versions)', 's'))
    o.append(line(675, 72, 620, 95, 'l'))
    return ''.join(o)
R['PNP'] = _pnp()
