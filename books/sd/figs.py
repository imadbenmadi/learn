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
            last = m[1] == n - 1
            o.append(T(xs[m[1]] + (-8 if last else 8), y + 4, m[2], 's', 'end' if last else None)); y += 26; continue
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

# ---------- Ch9 ----------
def _saga():
    o = []
    steps = ['Create order (PENDING)', 'Reserve stock', 'Charge payment', 'Confirm order']
    for i, s_ in enumerate(steps):
        x = 20 + i * 220
        o.append(card(x, 50, 190, 54, s_, [], 'h' if i == 2 else 't'))
        if i: o.append(line(x - 28, 77, x - 2, 77, 'lt', 'at'))
    o.append(T(20, 30, 'forward steps', 's'))
    o.append(T(480, 128, 'payment fails', 's'))
    comps = [(20, 'Mark order CANCELLED'), (240, 'Release reservation')]
    for x, s_ in comps: o.append(card(x, 160, 190, 54, s_, ['compensation'], 'b'))
    o.append(path('M555,104 L555,187 L432,187', 'lh', 'ah')); o.append(line(240, 187, 212, 187, 'lh', 'ah'))
    o.append(card(660, 160, 220, 54, 'Orchestrator', ['saga state saved per step'], 'tf'))
    o.append(T(20, 246, 'compensations run in reverse order; the irreversible step (shipping) comes after payment', 's'))
    return ''.join(o)
R['SAGA'] = _saga()

def _outbox():
    o = []
    o.append(card(20, 70, 140, 60, 'Service', ['one transaction'], 't'))
    o.append(box(200, 30, 260, 140, 'dash', 10)); o.append(T(330, 22, 'database', 's', 'middle'))
    o.append(card(220, 45, 220, 46, 'orders', ['INSERT order'], 'b'))
    o.append(card(220, 105, 220, 46, 'outbox', ['INSERT OrderPlaced'], 'h'))
    o.append(line(160, 100, 218, 68)); o.append(line(160, 100, 218, 128))
    o.append(card(510, 100, 140, 56, 'Relay', ['poll or CDC'], 't'))
    o.append(card(700, 100, 180, 56, 'Broker', ['at-least-once'], 'tf'))
    o.append(line(440, 128, 508, 128, 'lh', 'ah')); o.append(line(650, 128, 698, 128, 'lt', 'at'))
    o.append(T(510, 190, 'consumers dedupe with an inbox table', 's'))
    return ''.join(o)
R['OUTBOX'] = _outbox()

# ---------- Ch10 ----------
def _queuelog():
    o = []
    o.append(T(20, 20, 'Work queue', 'bd'))
    o.append(card(20, 40, 100, 50, 'Producer', [], 'w'))
    for i in range(5): o.append(box(150 + i * 26, 52, 22, 26, 'h', 3))
    for i in range(3):
        o.append(card(320, 20 + i * 52, 110, 40, f'Consumer {i + 1}', [], 't')); o.append(line(282, 65, 318, 40 + i * 52))
    o.append(line(120, 65, 148, 65)); o.append(T(20, 190, 'each message to one consumer, deleted on ack', 's'))
    o.append(T(480, 20, 'Log (partitioned, retained)', 'bd'))
    for p in range(3):
        y = 40 + p * 40; o.append(T(480, y + 18, f'P{p}', 's'))
        for i in range(9): o.append(box(505 + i * 26, y, 22, 26, 'b' if i < 6 else 't', 3))
    groups = [('billing', 650), ('search', 700), ('analytics', 560)]
    o.append(line(660, 165, 660, 140, 'lt', 'at')); o.append(T(620, 180, 'billing offset', 's'))
    o.append(line(560, 165, 560, 140, 'lh', 'ah')); o.append(T(510, 200, 'analytics (behind, can replay)', 's'))
    o.append(card(770, 60, 110, 50, 'Groups', ['own offsets'], 'tf'))
    o.append(T(480, 240, 'many groups read the same events independently', 's'))
    return ''.join(o)
R['QUEUELOG'] = _queuelog()

# ---------- Ch11 ----------
def _storm():
    o = []
    pts = [(450, 40, 'Failures'), (720, 125, 'Retries'), (450, 210, 'More load'), (180, 125, 'Less capacity')]
    for x, y, t in pts: o.append(card(x - 90, y - 22, 180, 44, t, [], 'h'))
    o.append(path('M540,40 C640,40 720,70 720,101', 'lh', 'ah'))
    o.append(path('M720,147 C720,190 640,210 542,210', 'lh', 'ah'))
    o.append(path('M358,210 C260,210 180,180 180,149', 'lh', 'ah'))
    o.append(path('M180,101 C180,70 260,40 358,40', 'lh', 'ah'))
    o.append(card(370, 105, 160, 44, 'Retry budget', ['+ load shedding'], 'tf'))
    o.append(T(450, 245, 'bounding extra load breaks the loop', 's', 'middle'))
    return ''.join(o)
R['STORM'] = _storm()

# ---------- Ch12 ----------
def _inverted():
    o = []
    docs = ['1: Blue cotton shirt', '2: Blue jeans', '3: Shirt with long sleeves']
    for i, d in enumerate(docs): o.append(card(20, 20 + i * 60, 220, 46, d, [], 'w'))
    o.append(card(290, 70, 150, 56, 'Analyser', ['tokens, lowercase, stem'], 't'))
    for i in range(3): o.append(line(240, 43 + i * 60, 288, 98))
    terms = [('blue', '1, 2'), ('cotton', '1'), ('jean', '2'), ('shirt', '1, 3'), ('sleev', '3')]
    o.append(T(500, 20, 'term → postings', 'bd'))
    for i, (t, p) in enumerate(terms):
        o.append(box(500, 30 + i * 36, 110, 28, 't', 4)); o.append(T(555, 49 + i * 36, t, 'bd', 'middle'))
        o.append(box(620, 30 + i * 36, 90, 28, 'b', 4)); o.append(T(665, 49 + i * 36, p, 's', 'middle'))
    o.append(line(440, 98, 498, 98))
    o.append(card(740, 80, 140, 70, 'Query', ['blue ∩ shirt', '= doc 1'], 'tf'))
    return ''.join(o)
R['INVERTED'] = _inverted()

def _indexpipe():
    s, xs, w = flow([('Database', ['source of truth'], 'tf'), ('CDC / outbox', ['change events'], 'b'),
                     ('Log', ['ordered by id'], 'h'), ('Indexer', ['join, build doc'], 't'),
                     ('Search cluster', ['alias → index v7'], 'tf')], 40, 70)
    o = [s, card(xs[3], 150, w, 50, 'Reindex job', ['new index v8, swap alias'], 'b'),
         path(f'M{xs[0] + w / 2},110 L{xs[0] + w / 2},175 L{xs[3] - 2},175', 'ld'),
         line(xs[3] + w + 2, 175, xs[4] + w / 2, 112, 'ld')]
    return ''.join(o)
R['INDEXPIPE'] = _indexpipe()

# ---------- Ch13 ----------
R['UPLOAD'] = seq(['Client', 'API', 'Object storage', 'Worker'], [
    (0, 1, 'POST /uploads {name, size, type}', 'l'),
    ('note', 1, 'auth, limits, row PENDING'),
    (1, 0, 'pre-signed URL (10 min), upload id', 'lt'),
    (0, 2, 'PUT parts (parallel, retried)', 'lt'),
    (2, 3, 'object-created event', 'lh'),
    ('note', 3, 'check type, size, malware; thumbnails'),
    (3, 1, 'mark AVAILABLE', 'lt'),
    ('note', 2, 'lifecycle: abort uploads > 7 days')], 340)

# ---------- Ch14 ----------
def _cascade():
    s, xs, w = flow([('Clients', ['all routes'], 'w'), ('API gateway', ['shared pool full'], 'h'),
                     ('Orders service', ['threads waiting'], 'h'), ('Database', ['2 s queries'], 'hf')], 50, 70, x0=40, gap=60, total=820)
    o = [s]
    o.append(card(xs[2], 150, w, 50, 'Catalogue service', ['healthy but unreachable'], 'b'))
    o.append(line(xs[1] + w / 2, 120, xs[2] - 2, 175, 'ld'))
    o.append(T(40, 30, 'slowness propagates upstream ←', 'bd'))
    o.append(T(40, 220, 'fix: timeouts and bulkheads at each boundary, breaker on the slow dependency', 's'))
    return ''.join(o)
R['CASCADE'] = _cascade()

def _breaker():
    o = []
    o.append(card(60, 70, 200, 70, 'Closed', ['calls pass, count failures'], 't'))
    o.append(card(620, 70, 200, 70, 'Open', ['fail fast, no calls'], 'hf'))
    o.append(card(340, 160, 200, 50, 'Half-open', ['few trial calls'], 'b'))
    o.append(path('M260,90 C380,40 500,40 618,90', 'lh', 'ah')); o.append(T(440, 40, 'failure rate > threshold', 's', 'middle'))
    o.append(path('M720,140 C720,185 640,185 542,185', 'l')); o.append(T(700, 200, 'after cool-down', 's'))
    o.append(path('M340,185 C200,185 160,175 160,142', 'lt', 'at')); o.append(T(170, 200, 'trials succeed', 's'))
    o.append(path('M540,170 C600,150 620,140 640,142', 'lh', 'ah')); o.append(T(560, 150, 'fail', 's'))
    return ''.join(o)
R['BREAKER'] = _breaker()

# ---------- Ch15 ----------
def _trace():
    o = []; x0, sc = 200, 1.55
    spans = [('gateway', 0, 420, 0), ('checkout', 5, 410, 1), ('cart', 10, 20, 2), ('pricing', 32, 35, 2),
             ('inventory', 70, 40, 2), ('fraud', 70, 180, 2), ('payment', 255, 150, 2)]
    for i, (n, st, d, lvl) in enumerate(spans):
        y = 20 + i * 28
        o.append(T(30 + lvl * 14, y + 15, n, 's'))
        o.append(box(x0 + st * sc, y + 3, d * sc, 18, 'hf' if n in ('fraud', 'payment') else ('tf' if lvl < 2 else 't'), 3))
        o.append(T(x0 + (st + d) * sc + 6, y + 16, f'{d} ms', 's'))
    for ms in (0, 100, 200, 300, 400):
        o.append(T(x0 + ms * sc, 222, f'{ms} ms', 's', 'middle'))
    return ''.join(o)
R['TRACE'] = _trace()

# ---------- Ch16 ----------
def _trust():
    o = []
    zones = [(10, 'Internet', 'w'), (190, 'Edge', 'b'), (390, 'Application zone', 'b'), (650, 'Data zone', 'b')]
    widths = [160, 180, 240, 240]
    for (x, n, c), w in zip(zones, widths):
        o.append(box(x, 10, w, 200, 'dash', 10)); o.append(T(x + w / 2, 30, n, 'bd', 'middle'))
    o.append(card(25, 60, 130, 44, 'Users', [], 'w')); o.append(card(25, 130, 130, 44, 'Attackers', [], 'h'))
    o.append(card(205, 60, 150, 110, 'CDN / WAF', ['TLS, DDoS, rate limits'], 't'))
    o.append(card(405, 50, 210, 50, 'Gateway', ['verify tokens'], 't'))
    o.append(card(405, 120, 210, 50, 'Services', ['check permissions, mTLS'], 't'))
    o.append(card(665, 45, 210, 40, 'Databases', [], 'tf')); o.append(card(665, 95, 210, 40, 'Object storage', [], 'tf'))
    o.append(card(665, 145, 210, 40, 'Secrets manager / KMS', [], 'tf'))
    o.append(line(155, 82, 203, 100)); o.append(line(155, 152, 203, 130, 'lh', 'ah'))
    o.append(line(355, 100, 403, 75)); o.append(line(510, 100, 510, 118)); o.append(line(615, 145, 663, 65)); o.append(line(615, 145, 663, 115)); o.append(line(615, 150, 663, 165))
    o.append(card(405, 220, 210, 34, 'Third parties via egress control', [], 'w')); o.append(line(510, 170, 510, 218, 'ld'))
    return ''.join(o)
R['TRUST'] = _trust()

# ---------- Ch17 ----------
def _topo():
    o = []
    cols = [('Single zone', 1, 1, 'instances only'), ('Multi-zone', 1, 3, 'zone failure'),
            ('Active-passive', 2, 3, 'region, minutes'), ('Active-active', 2, 3, 'region, ~no impact')]
    for i, (n, regions, zones, surv) in enumerate(cols):
        x = 15 + i * 222
        o.append(T(x + 100, 22, n, 'bd', 'middle'))
        for r in range(regions):
            y = 40 + r * 110
            o.append(box(x, y, 200, 96, 'dash', 8)); o.append(T(x + 8, y + 14, f'region {r + 1}', 's'))
            for z in range(zones):
                cls = 't' if (r == 0 or i == 3) else 'b'
                o.append(box(x + 10 + z * 62, y + 24, 54, 60, cls, 5)); o.append(T(x + 37 + z * 62, y + 58, f'AZ{z + 1}', 's', 'middle'))
        if regions == 2: o.append(line(x + 100, 136, x + 100, 148, 'ld' if i == 2 else 'lt', 'a' if i == 2 else 'at'))
        o.append(T(x + 100, 268, 'survives: ' + surv, 's', 'middle'))
    o.append(T(450, 298, 'cost and complexity increase to the right', 's', 'middle'))
    return ''.join(o)
R['TOPO'] = _topo()

# ---------- Ch18 ----------
def _snow():
    o = []; x = 20; scale = 860 / 64
    for bits, name, cls in ((1, 'sign', 'w'), (41, '41 bits: milliseconds since epoch (70 years)', 't'),
                            (10, '10: machine', 'tf'), (12, '12: sequence', 'h')):
        w = bits * scale; o.append(box(x, 30, w, 50, cls, 4))
        if bits > 1: o.append(T(x + w / 2, 60, name, tc(cls, 'bd'), 'middle'))
        x += w
    o.append(T(20, 110, 'time first → ids sort by creation; 4,096 ids per ms per machine; no runtime coordination', 's'))
    return ''.join(o)
R['SNOWFLAKE'] = _snow()

def _shortener():
    o = []
    o.append(card(20, 120, 110, 56, 'Visitors', [], 'w'))
    o.append(card(170, 120, 120, 56, 'CDN / edge', ['302 cached 60 s'], 't'))
    o.append(card(330, 120, 150, 56, 'Redirect service', ['in-memory LRU'], 'tf'))
    o.append(card(530, 60, 140, 50, 'Distributed cache', [], 'b'))
    o.append(card(530, 140, 140, 50, 'Key-value store', ['code → URL'], 'tf'))
    o.append(card(330, 230, 150, 50, 'Click log', ['async events'], 'h'))
    o.append(card(530, 230, 140, 50, 'Stream aggregation', [], 't'))
    o.append(card(720, 230, 160, 50, 'Analytics store', ['stats API reads'], 'b'))
    o.append(card(330, 20, 150, 50, 'Create API', ['code generation'], 't'))
    o.append(card(720, 20, 160, 50, 'Owners', ['create links'], 'w'))
    for a in ((130, 148, 168, 148), (290, 148, 328, 148), (480, 140, 528, 88), (480, 156, 528, 164)):
        o.append(line(*a))
    o.append(line(405, 176, 405, 228, 'lh', 'ah')); o.append(line(480, 255, 528, 255, 'lh', 'ah')); o.append(line(670, 255, 718, 255))
    o.append(line(718, 45, 482, 45)); o.append(path('M480,60 L600,60 L600,138', 'l'))
    return ''.join(o)
R['SHORTENER'] = _shortener()

# ---------- Ch19 ----------
def _rldesigns():
    o = []
    for i, (t, note) in enumerate((('Central', 'exact, +1 RTT/request'), ('Local only', 'fast, uneven = wrong'), ('Hybrid', 'local decisions, sync every 200 ms'))):
        x = 20 + i * 295
        o.append(T(x + 130, 20, t, 'bd', 'middle'))
        for g in range(3): o.append(card(x + g * 90, 40, 80, 44, f'GW {g + 1}', [], 'b' if i != 1 else 't'))
        if i != 1:
            o.append(card(x + 60, 160, 140, 50, 'Redis', ['token buckets'], 'tf'))
            for g in range(3): o.append(line(x + 40 + g * 90, 84, x + 130, 158, 'l' if i == 0 else 'ld'))
        else:
            for g in range(3): o.append(T(x + 40 + g * 90, 104, 'limit/N', 's', 'middle'))
        if i == 2:
            for g in range(3): o.append(box(x + 10 + g * 90, 88, 60, 14, 't', 3))
        o.append(T(x + 130, 245, note, 's', 'middle'))
    return ''.join(o)
R['RLDESIGNS'] = _rldesigns()

# ---------- Ch20 ----------
def _notify():
    o = []
    o.append(card(20, 130, 110, 56, 'Producers', ['services, events'], 'w'))
    o.append(card(160, 130, 130, 56, 'Intake API', ['idempotency'], 't'))
    o.append(card(320, 130, 140, 56, 'Router', ['prefs, caps, render'], 'tf'))
    o.append(card(490, 130, 0.01, 0.01, '', [], 'w'))
    chans = ['Email', 'SMS', 'Push', 'In-app']
    for i, c in enumerate(chans):
        y = 20 + i * 72
        o.append(box(500, y, 46, 28, 'h', 3)); o.append(T(523, y + 19, 'high', 's', 'middle'))
        o.append(box(500, y + 32, 46, 24, 'b', 3)); o.append(T(523, y + 49, 'low', 's', 'middle'))
        o.append(card(580, y + 4, 130, 50, c + ' workers', ['rate-limited'], 't'))
        o.append(line(460, 158, 498, y + 28)); o.append(line(546, y + 28, 578, y + 28))
        o.append(line(710, y + 28, 748, y + 28))
    o.append(card(750, 60, 130, 180, 'Providers', ['SES, Twilio,', 'APNs, FCM'], 'w'))
    o.append(line(130, 158, 158, 158)); o.append(line(290, 158, 318, 158))
    o.append(T(560, 315, 'callbacks: delivered, bounced, unsubscribed → status, suppression list', 's', 'middle'))
    return ''.join(o)
R['NOTIFY'] = _notify()

# ---------- Ch21 ----------
def _chat():
    o = []
    o.append(card(20, 40, 110, 50, 'Phone A', [], 'w')); o.append(card(20, 230, 110, 50, 'Laptop B', [], 'w'))
    o.append(card(180, 40, 140, 50, 'Gateway 1', ['WebSockets'], 't')); o.append(card(180, 230, 140, 50, 'Gateway 7', ['WebSockets'], 't'))
    o.append(card(400, 130, 150, 64, 'Chat service', ['dedupe, seq per conv'], 'tf'))
    o.append(card(620, 40, 160, 50, 'Message store', ['by conversation, seq'], 'tf'))
    o.append(card(620, 130, 160, 50, 'Session registry', ['user/device → gateway'], 'b'))
    o.append(card(620, 230, 160, 50, 'Notification service', ['push if offline'], 'h'))
    o.append(line(130, 65, 178, 65)); o.append(line(320, 75, 398, 145, 'lt', 'at')); o.append(T(330, 115, '1 send', 's'))
    o.append(line(550, 145, 618, 70)); o.append(T(560, 95, '2 store', 's'))
    o.append(line(550, 162, 618, 158)); o.append(T(560, 175, '3 lookup', 's'))
    o.append(line(400, 180, 322, 245, 'lt', 'at')); o.append(T(330, 225, '4 deliver', 's'))
    o.append(line(178, 255, 132, 255)); o.append(line(550, 185, 618, 248, 'lh', 'ah'))
    o.append(path('M250,90 L250,105 L398,150', 'ld', 'a')); o.append(T(190, 115, 'ack seq', 's'))
    return ''.join(o)
R['CHAT'] = _chat()

# ---------- Ch22 ----------
def _feeds():
    o = []
    for i, t in enumerate(('Push (on write)', 'Pull (on read)', 'Hybrid')):
        x = 20 + i * 295; o.append(T(x + 130, 20, t, 'bd', 'middle'))
        if i == 0:
            o.append(card(x, 40, 100, 44, 'Ana posts', [], 'h'))
            for k in range(3):
                o.append(card(x + 160, 34 + k * 56, 100, 44, f'feed F{k + 1}', [], 't')); o.append(line(x + 100, 62, x + 158, 56 + k * 56, 'lh', 'ah'))
            o.append(T(x, 230, 'read = 1 lookup; post = N inserts', 's'))
        if i == 1:
            for k in range(3):
                o.append(card(x, 34 + k * 56, 110, 44, f'timeline A{k + 1}', [], 'b')); o.append(line(x + 110, 56 + k * 56, x + 168, 112, 'lt', 'at'))
            o.append(card(x + 170, 90, 100, 44, 'reader', ['merge'], 'tf'))
            o.append(T(x, 230, 'post = 1 write; read = N lookups', 's'))
        if i == 2:
            o.append(card(x, 40, 120, 44, 'feed (pushed)', [], 't')); o.append(card(x, 120, 120, 44, 'celebrity timelines', [], 'b'))
            o.append(card(x + 170, 80, 100, 44, 'reader', ['merge'], 'tf'))
            o.append(line(x + 120, 62, x + 168, 98, 'lt', 'at')); o.append(line(x + 120, 142, x + 168, 112, 'lt', 'at'))
            o.append(T(x, 230, 'push ordinary authors, pull the top ones', 's'))
    return ''.join(o)
R['FEEDS'] = _feeds()

# ---------- Ch23 ----------
def _trie():
    o = []
    nodes = {'': (450, 30, 'root'), 'c': (450, 85, 'c'), 'ca': (450, 140, 'ca'), 'car': (330, 195, 'car'), 'cat': (640, 195, 'cat'),
             'card': (180, 255, 'card'), 'care': (330, 255, 'care'), 'cart': (480, 255, 'cart')}
    edges = [('', 'c'), ('c', 'ca'), ('ca', 'car'), ('ca', 'cat'), ('car', 'card'), ('car', 'care'), ('car', 'cart')]
    for a, b in edges: o.append(line(nodes[a][0], nodes[a][1] + 14, nodes[b][0], nodes[b][1] - 14, 'l', None))
    for k, (x, y, lab) in nodes.items():
        o.append(box(x - 32, y - 14, 64, 28, 'tf' if k in ('ca', 'car') else 't', 6)); o.append(T(x, y + 4, lab, tc('tf' if k in ('ca', 'car') else 't', 'bd'), 'middle'))
    o.append(card(560, 110, 200, 56, 'top-3 at "ca"', ['car 940 · card 610 · cat 590'], 'b'))
    o.append(card(40, 150, 200, 56, 'top-3 at "car"', ['car 940 · card 610 · cart 300'], 'b'))
    return ''.join(o)
R['TRIE'] = _trie()

def _typeahead():
    s, xs, w = flow([('Browser', ['debounce, cache'], 'w'), ('CDN', ['short prefixes'], 't'),
                     ('Suggest servers', ['index in memory'], 'tf'), ('Snapshot store', ['versioned index'], 'b'),
                     ('Build pipeline', ['logs + names'], 't')], 40, 70)
    o = [s, T(xs[3], 150, 'servers load snapshots; builds publish new versions', 's')]
    return ''.join(o)
R['TYPEAHEAD'] = _typeahead()

# ---------- Ch24 ----------
R['SYNC'] = seq(['Laptop', 'Metadata service', 'Block storage', 'Phone'], [
    ('note', 0, 'edit → chunk + hash'),
    (0, 1, 'which of h1..h9 are missing?', 'l'),
    (1, 0, 'missing: h4, h7', 'lt'),
    (0, 2, 'upload h4, h7', 'lt'),
    (0, 1, 'commit v8 (parent v7)', 'l'),
    ('note', 1, 'journal seq 5121'),
    (1, 3, 'notify: namespace changed', 'lh'),
    (3, 1, 'entries after cursor 5120', 'l'),
    (3, 2, 'download h4, h7 only', 'lt')], 380)

# ---------- Ch25 ----------
def _video():
    s, xs, w = flow([('Upload', ['resumable'], 'w'), ('Inspect', ['validate'], 'b'), ('Split', ['segments'], 'b'),
                     ('Transcode', ['ladder, parallel'], 'tf'), ('Package', ['HLS / DASH'], 't'), ('CDN', ['edge → shield'], 'tf')], 40, 64)
    o = [s]
    for k, r in enumerate(('240p', '480p', '720p', '1080p')):
        o.append(box(xs[3] + 6, 130 + k * 30, w - 12, 24, 'h', 4)); o.append(T(xs[3] + w / 2, 147 + k * 30, r, 's', 'middle'))
    o.append(card(xs[1], 150, w * 2 + 26, 50, 'Thumbnails, subtitles, moderation', [], 'b'))
    o.append(T(20, 280, 'each segment × rendition is an idempotent job; a 1-hour video ≈ 5,400 jobs', 's'))
    return ''.join(o)
R['VIDEO'] = _video()

# ---------- Ch26 ----------
def _geogrid():
    o = []; x0, y0, cs = 250, 20, 80
    for r in range(3):
        for c in range(5):
            cls = 't' if (1 <= c <= 3) else 'w'
            if r == 1 and c == 2: cls = 'tf'
            o.append(box(x0 + c * cs, y0 + r * cs, cs, cs, cls, 0))
    random_pts = [(270, 40, 0), (340, 70, 1), (370, 130, 1), (395, 175, 1), (430, 105, 1), (455, 140, 1), (520, 60, 1), (560, 190, 1), (600, 120, 0), (640, 50, 0), (300, 200, 0), (470, 225, 1)]
    for x, y, inside in random_pts:
        o.append(f'<circle cx="{x}" cy="{y}" r="6" class="{"h" if inside else "b"}"/>')
    o.append(f'<circle cx="450" cy="120" r="8" class="hf"/>'); o.append(T(462, 124, 'rider', 'wt bd'))
    o.append(T(250, 270, 'shaded: rider cell + 8 neighbours = search block', 's'))
    o.append(T(700, 70, 'orange: candidates', 's')); o.append(T(700, 90, 'grey: ignored', 's'))
    o.append(T(700, 110, 'then exact distance', 's'))
    return ''.join(o)
R['GEOGRID'] = _geogrid()

R['DISPATCH'] = seq(['Rider app', 'Trip service', 'Dispatcher', 'Location svc', 'Driver app'], [
    (0, 1, 'request trip', 'l'),
    (1, 2, 'trip REQUESTED', 'lt'),
    (2, 3, 'available near cell', 'l'),
    (3, 2, '12 candidates', 'lt'),
    ('note', 2, 'rank by ETA'),
    (2, 4, 'offer (15 s)', 'lh'),
    (4, 2, 'accept', 'lt'),
    ('note', 2, 'driver AVAILABLE→ASSIGNED (conditional)'),
    (2, 1, 'trip ACCEPTED', 'lt'),
    (1, 0, 'driver on the way', 'lt')], 420, x0=80, x1=820)

# ---------- Ch27 ----------
R['PAYFLOW'] = seq(['Client', 'Payment service', 'Provider', 'Ledger'], [
    (0, 1, 'create intent (Idempotency-Key)', 'l'),
    (1, 2, 'authorise 40.00 (same key)', 'lt'),
    (2, 0, '3-D Secure challenge', 'lh'),
    (2, 1, 'AUTHORISED', 'lt'),
    (1, 2, 'capture', 'lt'),
    (1, 3, 'post balanced entries', 'lt'),
    (2, 1, 'webhooks (repeated, unordered)', 'ld'),
    ('note', 3, 'daily: reconcile vs settlement file')], 360)

# ---------- Ch28 ----------
def _flash():
    s, xs, w = flow([('200k users', ['static page'], 'w'), ('CDN', ['countdown'], 't'), ('Admission', ['rate limit'], 'h'),
                     ('Stock buckets', ['Redis, atomic'], 'tf'), ('Queue', ['reservations'], 'h'), ('Order workers', ['DB + payment'], 't')], 40, 70)
    o = [s]
    o.append(card(xs[2], 150, w, 54, 'Waiting room', ['position in line'], 'b')); o.append(line(xs[2] + w / 2, 110, xs[2] + w / 2, 148, 'ld'))
    for k in range(4): o.append(box(xs[3] + 8 + k * (w - 16) / 4, 150, (w - 16) / 4 - 4, 30, 't', 3))
    o.append(T(xs[3] + w / 2, 200, '10 × 100 units', 's', 'middle'))
    o.append(card(xs[5], 150, w, 54, 'Database', ['source of truth'], 'tf')); o.append(line(xs[5] + w / 2, 110, xs[5] + w / 2, 148))
    o.append(T(20, 260, 'most users are answered at the edge; only sellable units reach the transactional core', 's'))
    return ''.join(o)
R['FLASH'] = _flash()

# ---------- Ch29 ----------
def _onsale():
    s, xs, w = flow([('500k fans', [], 'w'), ('Virtual queue', ['admit in batches'], 'h'), ('Seat map', ['cached / pushed'], 't'),
                     ('Hold service', ['conditional update'], 'tf'), ('Payment', ['8 min hold'], 't')], 40, 70)
    o = [s]
    for k, sec in enumerate(('A', 'B', 'C', 'D')):
        o.append(card(xs[3] - 60 + k * 70, 160, 62, 44, f'sect {sec}', [], 'b'))
        o.append(line(xs[3] + w / 2, 110, xs[3] - 29 + k * 70, 158, 'l', None))
    o.append(T(xs[3] - 60, 230, 'seat rows partitioned by event + section', 's'))
    return ''.join(o)
R['ONSALE'] = _onsale()

# ---------- Ch30 ----------
def _waitroom():
    o = []
    o.append(card(20, 100, 110, 56, 'Visitor', [], 'w'))
    o.append(card(170, 100, 140, 56, 'Edge', ['token valid?'], 't'))
    o.append(card(360, 20, 160, 56, 'Queue page', ['static, CDN'], 'b'))
    o.append(card(360, 110, 160, 56, 'Queue service', ['INCR ticket, position'], 'tf'))
    o.append(card(580, 110, 150, 56, 'Counter store', ['next, admitted-up-to'], 'b'))
    o.append(card(580, 200, 150, 56, 'Admission ctl', ['+30 per second'], 'h'))
    o.append(card(360, 200, 160, 56, 'Signed token', ['15 min, session-bound'], 't'))
    o.append(card(760, 100, 120, 56, 'Protected site', [], 'tf'))
    o.append(line(130, 128, 168, 128)); o.append(line(310, 115, 358, 50, 'ld')); o.append(T(300, 80, 'no token', 's'))
    o.append(line(520, 138, 578, 138)); o.append(line(655, 198, 655, 168, 'lh', 'ah'))
    o.append(line(440, 166, 440, 198, 'lt', 'at')); o.append(path('M360,228 L240,228 L240,158', 'lt', 'at'))
    o.append(path('M310,128 C500,90 650,80 758,120', 'lt', 'at')); o.append(T(560, 85, 'valid token', 's'))
    return ''.join(o)
R['WAITROOM'] = _waitroom()

def _qapp():
    o = []
    for i, (n, l) in enumerate((('Customer page', 'QR, no install'), ('Mobile app', 'push'), ('Staff tablet', 'call next'), ('Display screen', 'kiosk'))):
        o.append(card(20, 15 + i * 70, 150, 54, n, [l], 'w')); o.append(line(170, 42 + i * 70, 238, 150))
    o.append(card(240, 120, 150, 60, 'Queue API', ['+ realtime channel'], 't'))
    o.append(card(450, 50, 170, 56, 'Queue service', ['SKIP LOCKED call'], 'tf'))
    o.append(card(450, 140, 170, 56, 'PostgreSQL', ['tenant-partitioned'], 'tf'))
    o.append(card(450, 230, 170, 56, 'Notification svc', ['push, SMS fallback'], 'h'))
    o.append(card(690, 50, 190, 56, 'Local edge box', ['offline mode, syncs'], 'b'))
    o.append(card(690, 230, 190, 56, 'Providers', ['FCM/APNs, SMS'], 'w'))
    o.append(line(390, 150, 448, 78)); o.append(line(535, 106, 535, 138)); o.append(line(390, 160, 448, 255, 'lh', 'ah'))
    o.append(line(620, 258, 688, 258)); o.append(line(620, 78, 688, 78, 'ld', None))
    return ''.join(o)
R['QAPP'] = _qapp()

# ---------- Ch31 ----------
def _erp():
    o = []
    o.append(card(20, 120, 110, 56, 'Users', ['web, mobile'], 'w'))
    o.append(card(160, 120, 130, 56, 'Gateway', ['auth, tenant'], 't'))
    o.append(box(320, 20, 230, 250, 'dash', 10)); o.append(T(435, 40, 'Modular monolith', 'bd', 'middle'))
    for k, m in enumerate(('Sales', 'Inventory', 'Accounting', 'Documents', 'Workflow')):
        o.append(card(335 + (k % 2) * 108, 52 + (k // 2) * 52, 98, 40, m, [], 't'))
    o.append(card(335, 210, 200, 44, 'Data access + tenant ctx', [], 'tf'))
    o.append(card(590, 20, 140, 50, 'Tenant directory', [], 'b'))
    o.append(card(590, 90, 140, 50, 'Pool DB 1..n', ['small tenants'], 'tf'))
    o.append(card(590, 160, 140, 50, 'Dedicated DBs', ['large tenants'], 'tf'))
    o.append(card(760, 90, 120, 50, 'CDC', [], 'b'))
    o.append(card(760, 160, 120, 50, 'Warehouse', ['+ search'], 'b'))
    o.append(card(590, 235, 140, 44, 'Fair job queues', [], 'h'))
    o.append(card(760, 235, 120, 44, 'Integrations', [], 'w'))
    o.append(line(130, 148, 158, 148)); o.append(line(290, 148, 318, 148))
    o.append(line(535, 225, 588, 45)); o.append(line(535, 230, 588, 115)); o.append(line(535, 235, 588, 185))
    o.append(line(730, 115, 758, 115)); o.append(line(820, 140, 820, 158)); o.append(line(730, 257, 758, 257))
    return ''.join(o)
R['ERP'] = _erp()

# ---------- Ch32 ----------
def _sched():
    o = []
    o.append(card(20, 40, 140, 50, 'Producers', ['insert jobs'], 'w'))
    o.append(card(20, 140, 140, 50, 'Cron planner', ['next occurrence'], 't'))
    o.append(card(230, 80, 200, 80, 'jobs table', ['run_at, status, lease', 'partial index: SCHEDULED'], 'tf'))
    for k in range(3):
        o.append(card(510, 20 + k * 70, 150, 52, f'Worker {k + 1}', ['SKIP LOCKED, lease'], 't')); o.append(line(430, 120, 508, 46 + k * 70))
    o.append(card(510, 230, 150, 44, 'Reaper', ['expired leases'], 'h'))
    o.append(card(730, 60, 150, 50, 'Handlers', ['idempotent'], 'b'))
    o.append(card(730, 150, 150, 50, 'Dead jobs + admin UI', [], 'hf'))
    o.append(line(160, 65, 228, 100)); o.append(line(160, 165, 228, 140)); o.append(line(510, 252, 430, 150, 'lh', 'ah'))
    o.append(line(660, 85, 728, 85))
    o.append(T(230, 200, 'fair claim: round-robin by tenant', 's'))
    return ''.join(o)
R['SCHED'] = _sched()

# ---------- Ch33 ----------
def _obs():
    o = []
    o.append(card(20, 110, 120, 60, 'Apps + agents', [], 'w'))
    o.append(card(170, 110, 140, 60, 'OTel collectors', ['batch, sample, mask'], 't'))
    o.append(card(340, 110, 110, 60, 'Kafka', ['buffer'], 'h'))
    for k, (n, l) in enumerate((('Metrics TSDB', 'compressed blocks'), ('Log store', 'labels + chunks'), ('Trace store', 'sampled spans'))):
        o.append(card(490, 20 + k * 90, 160, 60, n, [l], 'tf')); o.append(line(450, 140, 488, 50 + k * 90))
    o.append(card(700, 60, 180, 56, 'Query layer', ['dashboards'], 't'))
    o.append(card(700, 150, 180, 56, 'Alert evaluator', ['routing, silences'], 'h'))
    o.append(card(490, 290 - 20, 160, 0.1, '', [], 'w'))
    o.append(T(490, 285, 'old blocks and chunks → object storage', 's'))
    o.append(line(140, 140, 168, 140)); o.append(line(310, 140, 338, 140))
    for k in range(3): o.append(line(650, 50 + k * 90, 698, 90 if k < 2 else 178))
    return ''.join(o)
R['OBS'] = _obs()

# ---------- Ch34 ----------
def _crawler():
    o = []
    o.append(card(20, 100, 170, 90, 'URL frontier', ['priority queues', 'per-host queues + timers'], 'tf'))
    o.append(card(240, 30, 150, 56, 'Fetchers', ['DNS cache, robots'], 't'))
    o.append(card(440, 30, 150, 56, 'Raw store', ['object storage'], 'b'))
    o.append(card(440, 120, 150, 56, 'Parsers', ['text + links'], 't'))
    o.append(card(640, 120, 150, 56, 'Content dedup', ['hash, SimHash'], 'b'))
    o.append(card(240, 200, 150, 56, 'Seen-URL filter', ['Bloom filter'], 'h'))
    o.append(card(440, 210, 150, 56, 'Normalise + filter', [], 'b'))
    o.append(line(190, 120, 238, 60)); o.append(line(390, 58, 438, 58)); o.append(line(515, 86, 515, 118))
    o.append(line(590, 148, 638, 148)); o.append(line(515, 176, 515, 208)); o.append(line(438, 232, 392, 228))
    o.append(line(240, 228, 192, 175, 'lt', 'at'))
    o.append(T(20, 285, 'frontier partitioned by host: politeness enforced locally', 's'))
    return ''.join(o)
R['CRAWLER'] = _crawler()

# ---------- Ch35 ----------
def _crdtfig():
    o = []
    reps = [('Phone', ['+milk +eggs']), ('Laptop', ['sync phone; −eggs +bread']), ('Server', ['+eggs (concurrent)'])]
    for k, (n, l) in enumerate(reps):
        o.append(card(20, 20 + k * 80, 240, 60, n, l, 't'))
        o.append(line(260, 50 + k * 80, 418, 130, 'ld'))
    o.append(card(420, 95, 170, 70, 'merge', ['any order, repeated'], 'h'))
    o.append(line(590, 130, 648, 130, 'lt', 'at'))
    o.append(card(650, 95, 230, 70, 'All replicas', ['bread, eggs, milk; counter 10'], 'tf'))
    return ''.join(o)
R['CRDTFIG'] = _crdtfig()

# ---------- Ch36 ----------
def _llmplat():
    o = []
    o.append(card(20, 130, 110, 56, 'Client', ['streaming'], 'w'))
    o.append(card(160, 130, 140, 56, 'Assistant API', ['auth, token budget'], 't'))
    o.append(card(340, 120, 160, 76, 'Orchestrator', ['context, tool loop', 'step + cost caps'], 'tf'))
    o.append(card(560, 20, 160, 56, 'Retrieval', ['hybrid, tenant filter'], 'b'))
    o.append(card(560, 130, 160, 56, 'Model gateway', ['route, cache, fallback'], 'h'))
    o.append(card(560, 240, 160, 56, 'Tool executor', ['user permissions'], 't'))
    o.append(card(760, 130, 120, 56, 'Models', ['providers, own'], 'w'))
    o.append(card(760, 20, 120, 56, 'Ingestion', ['chunk, embed'], 'b'))
    o.append(card(340, 250, 160, 50, 'Traces + evals', [], 'b'))
    o.append(line(130, 158, 158, 158)); o.append(line(300, 158, 338, 158)); o.append(line(500, 140, 558, 48))
    o.append(line(500, 158, 558, 158)); o.append(line(500, 180, 558, 268)); o.append(line(720, 158, 758, 158)); o.append(line(758, 48, 722, 48))
    o.append(line(420, 196, 420, 248, 'ld'))
    return ''.join(o)
R['LLMPLAT'] = _llmplat()

# ---------- Ch37 ----------
def _sketch():
    o = []
    o.append(T(140, 20, 'Bloom filter', 'bd', 'middle'))
    bits = [0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0]
    for i, b in enumerate(bits): o.append(box(20 + i * 20, 90, 18, 26, 'tf' if b else 'w', 2))
    for x in (40, 80, 160): o.append(line(110, 50, x + 9, 88, 'l'))
    o.append(T(110, 45, 'item → k hashes', 's', 'middle'))
    o.append(T(20, 150, 'all k bits set → maybe; any 0 → no', 's'))
    o.append(T(450, 20, 'HyperLogLog', 'bd', 'middle'))
    for i, h in enumerate((3, 5, 2, 7, 4, 3, 6, 2, 5, 4, 3, 5)):
        o.append(box(330 + i * 20, 130 - h * 12, 16, h * 12, 't', 2))
    o.append(T(330, 150, 'registers: max leading zeros', 's')); o.append(T(330, 168, 'estimate from harmonic mean', 's'))
    o.append(T(760, 20, 'Count-Min sketch', 'bd', 'middle'))
    for r in range(4):
        for c in range(8): o.append(box(650 + c * 28, 40 + r * 28, 26, 26, 'h' if (r * 3 + c * 5) % 8 == 1 else 'w', 2))
    o.append(T(650, 170, 'one counter per row; estimate = min', 's'))
    o.append(T(450, 235, 'fixed memory · known error · mergeable', 's', 'middle'))
    return ''.join(o)
R['SKETCH'] = _sketch()

# ---------- Ch38 ----------
def _growth():
    o = []
    stages = [('Stage 0', ['app + DB on 1 VM', 'object storage', 'nightly backups']),
              ('Stage 1', ['LB + 2 app instances', 'DB primary + standby', 'CI/CD, metrics']),
              ('Stage 2', ['Redis cache', 'queue + workers', 'CDN, read replica']),
              ('Stage 3', ['search via CDC', 'warehouse', 'few extracted services']),
              ('Stage 4', ['tenant DB pools', 'cells', 'second region'])]
    for i, (n, items) in enumerate(stages):
        x = 20 + i * 176; h = 90 + i * 45; y = 300 - h
        o.append(box(x, y, 160, h, 'tf' if i == 4 else 't', 8)); o.append(T(x + 80, y + 22, n, tc('tf' if i == 4 else 't', 'bd'), 'middle'))
        for k, it in enumerate(items): o.append(T(x + 80, y + 46 + k * 17, it, tc('tf' if i == 4 else 't', 's'), 'middle'))
    o.append(T(20, 20, 'users: hundreds → thousands → tens of thousands → hundreds of thousands → millions', 's'))
    return ''.join(o)
R['GROWTH'] = _growth()
