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
