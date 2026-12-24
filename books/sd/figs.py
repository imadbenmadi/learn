import sys, math
sys.path.insert(0, '/home/claude/books')
from figlib import *
R = globals().setdefault("R", {})

# ---------- Ch0 ----------
def _process():
    steps = [("1 Requirements", ["functional, quality"]), ("2 Estimate", ["req/s, bytes, peak"]),
             ("3 API", ["operations, errors"]), ("4 Data model", ["entities, queries"]),
             ("5 Architecture", ["boxes and paths"]), ("6 Deep-dive", ["hardest 2-3 parts"]),
             ("7 Review", ["failures, 10x, cost"])]
    o = []; w, h = 200, 64
    pos = [(30, 40), (250, 40), (470, 40), (690, 40), (690, 190), (470, 190), (250, 190)]
    for i, ((t, l), (x, y)) in enumerate(zip(steps, pos)):
        o.append(card(x, y, w - 20, h, t, l, 'tf' if i in (1, 5) else 't'))
    for i in range(3): o.append(line(pos[i][0] + 182, 72, pos[i + 1][0] - 2, 72, 'lt', 'at'))
    o.append(line(780, 106, 780, 188, 'lt', 'at'))
    for i in (4, 5): o.append(line(pos[i][0] - 2, 222, pos[i + 1][0] + 182, 222, 'lt', 'at'))
    o.append(path('M250,222 L120,222 L120,106', 'lh', 'ah'))
    o.append(T(130, 160, 'answers change assumptions: loop back', 's'))
    o.append(T(450, 288, 'Each step narrows the next; numbers decide architecture', 's', 'middle'))
    return ''.join(o)
R['PROCESS'] = _process()

def _photo():
    o = []
    o.append(card(20, 150, 120, 70, 'Clients', ['mobile, web'], 'w'))
    o.append(card(190, 60, 120, 56, 'Load balancer', [], 'b'))
    o.append(card(360, 60, 140, 56, 'API service', ['stateless, N copies'], 't'))
    o.append(card(560, 20, 150, 56, 'Photo metadata DB', ['partitioned by id'], 'b'))
    o.append(card(560, 100, 150, 56, 'Feed cache', ['list of ids per user'], 'b'))
    o.append(card(360, 170, 140, 56, 'Queue', ['photo.committed'], 'h'))
    o.append(card(560, 190, 150, 56, 'Workers', ['thumbnails, fan-out'], 't'))
    o.append(card(360, 290, 140, 60, 'Object storage', ['originals, thumbs'], 'tf'))
    o.append(card(190, 290, 120, 60, 'CDN', ['edge caches'], 'tf'))
    o.append(card(750, 190, 130, 56, 'Users + follows', ['relational DB'], 'b'))
    o.append(line(140, 170, 188, 100)); o.append(line(310, 88, 358, 88))
    o.append(line(500, 76, 558, 50)); o.append(line(500, 100, 558, 126))
    o.append(line(430, 116, 430, 168, 'lh', 'ah'))
    o.append(line(500, 198, 558, 214, 'lh', 'ah'))
    o.append(line(640, 188, 640, 158, 'lt', 'at'))
    o.append(line(600, 246, 502, 300, 'lt', 'at'))
    o.append(line(710, 218, 748, 218, 'l', 'a'))
    o.append(path('M80,220 L80,268 L420,268 L420,288', 'ld', 'a'))
    o.append(T(250, 262, 'direct upload, pre-signed URL', 's'))
    o.append(line(358, 320, 312, 320, 'l', 'a'))
    o.append(line(188, 320, 140, 210, 'l', 'a'))
    o.append(T(30, 250, 'images from the CDN', 's'))
    return ''.join(o)
R['PHOTO'] = _photo()

# ---------- Ch1 ----------
def _latency():
    rows = [("L1 cache reference", 1e-9), ("Main memory reference", 1e-7), ("Read 1 MB from memory", 2e-5),
            ("NVMe SSD random read", 1e-4), ("Data-centre round trip", 5e-4), ("Read 1 MB from SSD", 7e-4),
            ("Disk seek", 8e-3), ("Budapest - Frankfurt RTT", 2e-2), ("Europe - US west RTT", 1.5e-1)]
    o = []; x0, x1 = 260, 860
    lo, hi = math.log10(1e-9), math.log10(1)
    for k in range(-9, 1, 3):
        x = x0 + (k - lo) / (hi - lo) * (x1 - x0)
        o.append(line(x, 20, x, 320, 'ld', None))
        o.append(T(x, 340, {-9: '1 ns', -6: '1 µs', -3: '1 ms', 0: '1 s'}[k], 's', 'middle'))
    for i, (n, v) in enumerate(rows):
        y = 30 + i * 33; x = x0 + (math.log10(v) - lo) / (hi - lo) * (x1 - x0)
        o.append(T(250, y + 15, n, 's', 'end'))
        o.append(box(x0, y + 4, x - x0, 16, 'tf' if v >= 5e-4 else 't', 3))
    return ''.join(o)
R['LATENCY'] = _latency()

# ---------- helpers ----------
def seq(actors, msgs, H, x0=90, x1=810, top=20):
    """actors: names; msgs: (from, to, label, cls) or ('note', idx, text); rows 34 px apart."""
    n = len(actors); xs = [x0 + i * (x1 - x0) / (n - 1) for i in range(n)]; o = []
    for x, a in zip(xs, actors):
        o.append(card(x - 70, top, 140, 32, a, [], 'tf'))
        o.append(line(x, top + 32, x, H - 10, 'ld', None))
    y = top + 62
    for m in msgs:
        if m[0] == 'note':
            o.append(T(xs[m[1]] + 8, y + 4, m[2], 's')); y += 26; continue
        a, b, lab, cls = m; xa, xb = xs[a], xs[b]
        end = {'l': 'a', 'lt': 'at', 'lh': 'ah', 'ld': 'a'}[cls]
        o.append(line(xa, y, xb + (-4 if xb > xa else 4), y, cls, end))
        o.append(T((xa + xb) / 2, y - 6, lab, 's', 'middle')); y += 34
    return ''.join(o)

# ---------- Ch2 ----------
def _budget():
    o = []; x0, x1, y0, y1 = 80, 860, 30, 210
    o.append(line(x0, y1, x1, y1, 'l', None)); o.append(line(x0, y0, x0, y1, 'l', None))
    for v in (0, 50, 100):
        y = y1 - v / 100 * (y1 - y0); o.append(T(x0 - 8, y + 4, f'{v} %', 's', 'end'))
    for d in (0, 10, 20, 30): o.append(T(x0 + d / 30 * (x1 - x0), y1 + 18, f'day {d}', 's', 'middle'))
    pts = [(0, 100), (6, 100), (6.2, 75), (15, 75), (15.2, 60), (22, 60), (22.3, 20), (30, 20)]
    o.append(poly([(x0 + d / 30 * (x1 - x0), y1 - v / 100 * (y1 - y0)) for d, v in pts], 'lt'))
    ty = y1 - 25 / 100 * (y1 - y0); o.append(line(x0, ty, x1, ty, 'lh', None))
    o.append(T(x0 + 6, ty - 6, 'policy: freeze risky releases below 25 %', 's'))
    for d, v, t in ((6, 88, 'bad deploy −25 %'), (15, 68, 'failover −15 %'), (22, 42, 'dependency outage −40 %')):
        o.append(T(x0 + d / 30 * (x1 - x0) + 6, y1 - v / 100 * (y1 - y0), t, 's'))
    o.append(T(x0 + 4, y0 - 8, 'error budget remaining', 's'))
    return ''.join(o)
R['BUDGET'] = _budget()

def _chain():
    o = []
    names = [('LB', '99.99'), ('API', '99.9'), ('DB', '99.95'), ('Cache', '99.9'), ('Payment API', '99.8')]
    for i, (n, a) in enumerate(names):
        o.append(card(20 + i * 150, 30, 120, 50, n, [a + ' %'], 'h' if n == 'Payment API' else 'b'))
        if i: o.append(line(20 + i * 150 - 30, 55, 20 + i * 150 - 2, 55))
    o.append(T(780, 52, '= 99.54 %', 't1')); o.append(T(780, 72, '40 h/year down', 's'))
    y = 130
    o.append(card(20, y + 20, 120, 50, 'LB', ['99.99 %'], 'b'))
    for k, (x, n) in enumerate(((170, 'API'), (470, 'Cache'))):
        o.append(card(x, y, 120, 40, n, [], 't')); o.append(card(x, y + 50, 120, 40, n, [], 't'))
    o.append(card(320, y + 20, 120, 50, 'DB', ['99.95 %'], 'b'))
    o.append(line(140, y + 45, 168, y + 20)); o.append(line(140, y + 45, 168, y + 70))
    o.append(line(290, y + 20, 318, y + 40)); o.append(line(290, y + 70, 318, y + 50))
    o.append(line(440, y + 45, 468, y + 20)); o.append(line(440, y + 45, 468, y + 70))
    o.append(card(630, y + 20, 120, 50, 'Queue', ['payment async'], 'h'))
    o.append(line(590, y + 45, 628, y + 45, 'ld'))
    o.append(T(780, y + 42, '= 99.94 %', 't1')); o.append(T(780, y + 62, '5 h/year down', 's'))
    return ''.join(o)
R['CHAIN'] = _chain()

# ---------- Ch3 ----------
R['IDEMP'] = seq(['Client', 'API server', 'Idempotency table', 'Card network'], [
    (0, 1, 'POST /payments  Idempotency-Key: k1', 'l'),
    (1, 2, 'insert k1 (in progress), unique', 'lt'),
    (1, 3, 'charge 40.00', 'lt'),
    (1, 2, 'store k1 -> 201 {payment p9}', 'lt'),
    (1, 0, '201 response lost in network', 'lh'),
    (0, 1, 'retry: same key k1', 'l'),
    (1, 2, 'k1 found: completed', 'lt'),
    (1, 0, 'replay stored 201 {payment p9}, no second charge', 'lt')], 370)

def _syncasync():
    o = []
    o.append(T(20, 22, 'Synchronous calls', 'bd'))
    o.append(card(20, 80, 130, 50, 'Order service', ['waits for each'], 't'))
    for i, n in enumerate(('Email', 'Invoice', 'Analytics')):
        o.append(card(250, 20 + i * 70, 120, 50, n, [], 'b')); o.append(line(150, 105, 248, 45 + i * 70))
    o.append(T(20, 238, 'latency = sum of calls; any failure fails the order', 's'))
    o.append(T(480, 22, 'Events', 'bd'))
    o.append(card(470, 80, 130, 50, 'Order service', ['write + publish'], 't'))
    o.append(card(640, 80, 90, 50, 'Log', ['OrderPlaced'], 'h'))
    o.append(line(600, 105, 638, 105, 'lh', 'ah'))
    for i, n in enumerate(('Email', 'Invoice', 'Analytics')):
        o.append(card(770, 20 + i * 70, 110, 50, n, [], 'b')); o.append(line(730, 105, 768, 45 + i * 70))
    o.append(T(470, 238, 'consumers work independently; a slow one never blocks orders', 's'))
    return ''.join(o)
R['SYNCASYNC'] = _syncasync()

# ---------- Ch4 ----------
def _stores():
    o = []
    items = [('Relational', ['transactions, joins'], 't'), ('Key-value', ['get/put by key'], 'b'),
             ('Document', ['nested records'], 'b'), ('Wide-column', ['partition + sort key'], 'b'),
             ('Search', ['inverted index'], 'b'), ('Object storage', ['blobs, cheap'], 'tf'),
             ('Time-series', ['metrics by time'], 'b'), ('Analytical', ['columnar scans'], 'b'),
             ('Graph', ['traversals'], 'w')]
    for i, (n, l, c) in enumerate(items):
        x = 30 + (i % 3) * 285; y = 20 + (i // 3) * 105
        o.append(card(x, y, 255, 80, n, l, c))
    return ''.join(o)
R['STORES'] = _stores()

def _cdc():
    o = []
    o.append(card(20, 80, 120, 56, 'Application', [], 'w'))
    o.append(card(180, 80, 150, 56, 'Relational DB', ['source of truth'], 'tf'))
    o.append(card(370, 80, 120, 56, 'CDC reader', ['reads WAL/binlog'], 't'))
    o.append(card(530, 80, 120, 56, 'Change log', ['ordered events'], 'h'))
    for i, n in enumerate(('Search index', 'Cache', 'Warehouse')):
        o.append(card(720, 10 + i * 72, 160, 56, n, ['derived, rebuildable'], 'b'))
        o.append(line(650, 108, 718, 38 + i * 72))
    o.append(line(140, 108, 178, 108)); o.append(line(330, 108, 368, 108, 'lt', 'at')); o.append(line(490, 108, 528, 108, 'lh', 'ah'))
    return ''.join(o)
R['CDC'] = _cdc()

# ---------- Ch5 ----------
def _reqpath():
    s, xs, w = flow([('Browser', ['user'], 'w'), ('DNS', ['name -> IP'], 'b'), ('CDN edge', ['TLS, cache, WAF'], 't'),
                     ('L4 balancer', ['TCP flows'], 'b'), ('L7 / gateway', ['routes by path'], 't'),
                     ('App instances', ['stateless x N'], 'tf')], 40, 70)
    o = [s]
    o.append(card(xs[5], 150, w, 56, 'DB + cache', [], 'b')); o.append(line(xs[5] + w / 2, 110, xs[5] + w / 2, 148))
    o.append(T(xs[2], 150, 'cache hits end here', 's'))
    o.append(T(20, 210, 'Each hop can absorb failures of the layer behind it and adds latency to misses', 's'))
    return ''.join(o)
R['REQPATH'] = _reqpath()

# ---------- Ch6 ----------
def _cachepat():
    o = []
    titles = [('Cache-aside', 30), ('Read/write-through', 330), ('Write-behind', 630)]
    for t, x in titles:
        o.append(T(x + 120, 18, t, 'bd', 'middle'))
        o.append(card(x, 40, 240, 44, 'Application', [], 'w'))
        o.append(card(x + (0 if t == 'Cache-aside' else 50), 130, 110 if t == 'Cache-aside' else 140, 44, 'Cache', [], 't'))
        o.append(card(x + (130 if t == 'Cache-aside' else 50), 210 if t != 'Cache-aside' else 130, 110 if t == 'Cache-aside' else 140, 44, 'Database', [], 'tf'))
    o.append(line(80, 84, 80, 128, 'lt', 'at')); o.append(T(86, 112, '1 get', 's'))
    o.append(line(200, 84, 200, 128, 'l')); o.append(T(206, 112, '2 miss: read DB', 's'))
    o.append(T(30, 196, '3 set with TTL; writes: DB, then delete key', 's'))
    o.append(line(450, 84, 450, 128, 'lt', 'at')); o.append(line(450, 174, 450, 208, 'l'))
    o.append(T(458, 196, 'cache loads/writes DB', 's'))
    o.append(line(750, 84, 750, 128, 'lh', 'ah')); o.append(T(758, 112, 'ack at once', 's'))
    o.append(line(750, 174, 750, 208, 'ld')); o.append(T(758, 196, 'flush later, batched', 's'))
    return ''.join(o)
R['CACHEPAT'] = _cachepat()

def _stampede():
    o = []
    o.append(T(200, 18, 'Stampede', 'bd', 'middle')); o.append(T(680, 18, 'Single flight', 'bd', 'middle'))
    for i in range(6):
        o.append(box(30 + i * 30, 40, 22, 22, 'w', 4)); o.append(line(41 + i * 30, 62, 190 + (i - 2.5) * 12, 146, 'lh', 'ah'))
    o.append(T(250, 56, '1,000 requests', 's')); o.append(card(120, 150, 160, 44, 'Database', ['1,000 queries'], 'h'))
    for i in range(6):
        o.append(box(510 + i * 30, 40, 22, 22, 'w', 4))
        o.append(line(521 + i * 30, 62, 600, 96, 'l' if i else 'lt', 'a' if i else 'at'))
    o.append(card(560, 98, 120, 34, 'one loader', [], 't')); o.append(line(620, 132, 620, 148, 'lt', 'at'))
    o.append(card(540, 150, 160, 44, 'Database', ['1 query'], 'tf'))
    o.append(T(720, 80, 'others wait or get stale value', 's'))
    return ''.join(o)
R['STAMPEDE'] = _stampede()

# ---------- Ch7 ----------
def _leader():
    o = []
    o.append(card(20, 90, 120, 56, 'Writers', [], 'w'))
    o.append(card(220, 80, 170, 76, 'Leader', ['log: ... 41 42 43'], 'tf'))
    o.append(card(500, 20, 170, 60, 'Follower 1', ['applied to 43 (sync)'], 't'))
    o.append(card(500, 160, 170, 60, 'Follower 2', ['applied to 40 (async lag)'], 'b'))
    o.append(card(740, 160, 140, 60, 'Readers', ['may see older data'], 'w'))
    o.append(line(140, 118, 218, 118)); o.append(line(390, 100, 498, 52, 'lt', 'at')); o.append(line(390, 136, 498, 186, 'ld'))
    o.append(line(738, 190, 672, 190)); o.append(path('M500,40 C450,30 420,70 392,92', 'lt', 'at'))
    o.append(T(410, 20, 'sync: ack after follower confirms', 's'))
    o.append(T(250, 200, 'async: ack immediately', 's'))
    return ''.join(o)
R['LEADER'] = _leader()

def _ring():
    o = []
    def ring(cx, cy, r, pts, title):
        o.append(T(cx, 20, title, 'bd', 'middle'))
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" class="l"/>')
        for ang, lab, cls in pts:
            a = math.radians(ang - 90); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" class="{cls}"/>')
            o.append(T(x, y + 4, lab, tc(cls, 'bd') if cls in ('tf', 'hf') else 'bd', 'middle'))
    ring(220, 170, 110, [(10, 'A', 'tf'), (60, 'B', 't'), (300, 'C', 'b')], 'One point per node: uneven arcs')
    pts = []
    for k in range(12): pts.append((k * 30 + 5, 'ABC'[k % 3], ['tf', 't', 'b'][k % 3]))
    pts += [(95, 'D', 'hf'), (215, 'D', 'hf'), (335, 'D', 'hf')]
    ring(660, 170, 110, pts, 'Virtual nodes; new node D')
    o.append(T(660, 310, 'D takes only the arcs just before its points', 's', 'middle'))
    return ''.join(o)
R['RING'] = _ring()
