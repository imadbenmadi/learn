import sys, math
sys.path.insert(0, '/home/claude/books')
from figlib import *
R = globals().setdefault("R", {})
exec(open('/home/claude/books/sd/figs.py').read().split('# ---------- helpers ----------')[1].split('# ---------- Ch2 ----------')[0])  # seq()

def _cost():
    o = []; x0, x1, y0, y1 = 80, 860, 30, 220
    o.append(line(x0, y1, x1, y1, 'l', None)); o.append(line(x0, y0, x0, y1, 'l', None))
    o.append(T(x0 + 8, y0 + 4, 'cost per change', 's')); o.append(T(x1, y1 + 20, 'time / features →', 's', 'end'))
    pa = [(x0 + t * (x1 - x0), y1 - (15 + 160 * t ** 2.2)) for t in [i / 40 for i in range(41)]]
    pb = [(x0 + t * (x1 - x0), y1 - (30 + 40 * t)) for t in [i / 40 for i in range(41)]]
    o.append(poly(pa, 'lh')); o.append(poly(pb, 'lt'))
    o.append(T(700, 70, 'no design, no tests', 's')); o.append(T(700, 160, 'continuous design + tests', 's'))
    o.append(T(250, 205, 'crossover after weeks to months', 's'))
    return ''.join(o)
R['COSTCHANGE'] = _cost()

def _deep():
    o = []
    o.append(T(220, 20, 'Deep module', 'bd', 'middle')); o.append(box(160, 35, 120, 18, 'tf', 3)); o.append(T(220, 48, 'interface', 'wt', 'middle'))
    o.append(box(120, 55, 200, 160, 't', 4)); o.append(T(220, 140, 'functionality', 's', 'middle'))
    o.append(T(220, 232, 'fs.readFile(path)', 's', 'middle'))
    o.append(T(640, 20, 'Shallow module', 'bd', 'middle')); o.append(box(500, 35, 280, 18, 'hf', 3)); o.append(T(640, 48, 'interface', 'wt', 'middle'))
    o.append(box(540, 55, 200, 50, 'h', 4)); o.append(T(640, 85, 'functionality', 's', 'middle'))
    o.append(T(640, 125, 'pass-through methods, getters/setters', 's', 'middle'))
    return ''.join(o)
R['DEEP'] = _deep()

def _dip():
    o = []
    o.append(T(200, 20, 'Without inversion', 'bd', 'middle'))
    o.append(card(110, 40, 180, 50, 'OrderService', ['business rules'], 't'))
    o.append(card(20, 160, 170, 50, 'PostgresOrderRepo', [], 'b')); o.append(card(210, 160, 170, 50, 'SmtpMailer', [], 'b'))
    o.append(line(170, 90, 110, 158)); o.append(line(230, 90, 290, 158))
    o.append(T(660, 20, 'With inversion', 'bd', 'middle'))
    o.append(box(480, 32, 400, 110, 'dash', 10)); o.append(T(490, 50, 'domain', 's'))
    o.append(card(570, 45, 180, 40, 'OrderService', [], 't'))
    o.append(card(500, 95, 170, 38, 'OrderRepository «port»', [], 'tf')); o.append(card(690, 95, 170, 38, 'Notifier «port»', [], 'tf'))
    o.append(line(620, 85, 590, 93)); o.append(line(700, 85, 760, 93))
    o.append(card(500, 170, 170, 46, 'PostgresOrderRepo', [], 'b')); o.append(card(690, 170, 170, 46, 'SmtpMailer', [], 'b'))
    o.append(line(585, 168, 585, 135, 'lt', 'at')); o.append(line(775, 168, 775, 135, 'lt', 'at'))
    o.append(T(490, 240, 'infrastructure implements domain interfaces: arrows point inward', 's'))
    return ''.join(o)
R['DIP'] = _dip()

def _coreshell():
    o = []
    o.append(box(40, 20, 820, 200, 'b', 20)); o.append(T(60, 45, 'Imperative shell: HTTP, DB, clock, email, queues', 'bd'))
    o.append(box(250, 70, 400, 110, 'tf', 14)); o.append(T(450, 105, 'Functional core', 'wt bd', 'middle'))
    o.append(T(450, 128, 'pure decisions: fees, reminders, schedules', 'wt', 'middle'))
    o.append(T(450, 148, 'data in → decisions out; hundreds of fast tests', 'wt', 'middle'))
    o.append(line(120, 125, 248, 125, 'lt', 'at')); o.append(T(70, 110, 'load inputs', 's'))
    o.append(line(652, 125, 780, 125, 'lt', 'at')); o.append(T(690, 110, 'execute effects', 's'))
    return ''.join(o)
R['CORESHELL'] = _coreshell()

def _states():
    o = []; pos = {'DRAFT': (20, 40), 'PLACED': (200, 40), 'PAID': (380, 40), 'SHIPPED': (560, 40), 'DELIVERED': (740, 40),
                   'CANCELLED': (110, 150), 'REFUNDED': (380, 150)}
    for k, (x, y) in pos.items(): o.append(card(x, y, 125, 44, k, [], 'tf' if k == 'DELIVERED' else ('h' if k in ('CANCELLED', 'REFUNDED') else 't')))
    for a, b, lab in (('DRAFT', 'PLACED', 'place'), ('PLACED', 'PAID', 'registerPayment'), ('PAID', 'SHIPPED', 'ship'), ('SHIPPED', 'DELIVERED', 'confirmDelivery')):
        o.append(line(pos[a][0] + 125, 62, pos[b][0] - 2, 62)); o.append(T((pos[a][0] + 125 + pos[b][0]) / 2, 30, lab, 's', 'middle'))
    o.append(line(90, 84, 160, 148, 'lh', 'ah')); o.append(line(270, 84, 200, 148, 'lh', 'ah')); o.append(T(60, 120, 'cancel', 's')); o.append(T(250, 120, 'cancel', 's'))
    o.append(line(450, 84, 450, 148, 'lh', 'ah')); o.append(T(458, 120, 'refund', 's'))
    return ''.join(o)
R['STATES'] = _states()

def _diwire():
    o = []
    for k, (title, deps, cls) in enumerate((('Production (container)', ['PostgresOrderRepo', 'EmailNotifier', 'system clock'], 'b'),
                                             ('Unit test', ['InMemoryRepo', 'RecordingNotifier', 'fixed clock'], 'h'))):
        x = 20 + k * 450; o.append(T(x + 200, 20, title, 'bd', 'middle'))
        o.append(card(x + 120, 35, 160, 46, 'PlaceOrder', ['same class'], 'tf'))
        for i, d in enumerate(deps):
            o.append(card(x + i * 140, 140, 132, 46, d, [], cls)); o.append(line(x + 65 + i * 140, 138, x + 200, 83, 'lt', 'at'))
    return ''.join(o)
R['DIWIRE'] = _diwire()

R['PROXY'] = seq(['Controller', 'OrderService proxy', 'OrderService (real)'], [
    (0, 1, 'placeOrder()', 'l'),
    ('note', 1, 'begin transaction'),
    (1, 2, 'placeOrder()', 'lt'),
    ('note', 2, 'self-call this.recalculate(): bypasses proxy'),
    (2, 1, '', 'l'),
    ('note', 1, 'commit'),
    (1, 0, 'result', 'l')], 230, x0=120, x1=760)

def _hex():
    o = []
    cx, cy = 450, 165
    def hexagon(r, cls):
        pts = [(cx + r * math.cos(math.radians(60 * k)), cy + r * 0.62 * math.sin(math.radians(60 * k))) for k in range(6)]
        return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" class="{cls}"/>'
    o.append(hexagon(250, 'b')); o.append(hexagon(170, 't')); o.append(hexagon(72, 'tf'))
    o.append(T(cx, cy - 4, 'Domain', 'wt bd', 'middle')); o.append(T(cx, cy + 14, 'entities, values', 'wt', 'middle'))
    o.append(T(cx, cy - 72, 'Application: use cases', 'bd', 'middle'))
    o.append(T(cx - 122, cy + 4, 'PlaceOrder', 's', 'middle')); o.append(T(cx + 122, cy - 18, 'OrderRepository', 's', 'middle'))
    o.append(T(cx + 122, cy + 4, 'PaymentGateway', 's', 'middle')); o.append(T(cx + 122, cy + 26, 'EventPublisher', 's', 'middle')); o.append(T(cx + 122, cy - 40, 'outbound ports', 'bd', 'middle')); o.append(T(cx - 122, cy - 18, 'inbound port', 'bd', 'middle'))
    for (x, y, t) in ((40, 70, 'REST controller'), (40, 200, 'Message consumer')):
        o.append(card(x, y, 140, 44, t, ['driving adapter'], 'w')); o.append(line(x + 140, y + 22, cx - 205, cy + (-20 if y < 100 else 20), 'lt', 'at'))
    for (x, y, t) in ((720, 40, 'JPA repository'), (720, 135, 'Stripe client'), (720, 230, 'Kafka publisher')):
        o.append(card(x, y, 150, 44, t, ['driven adapter'], 'w')); o.append(line(x - 2, y + 22, cx + 215, cy + (y - 135) / 5, 'lt', 'at'))
    return ''.join(o)
R['HEX'] = _hex()

def _contexts():
    o = []
    ctx = [('Sales', ['customer, order, quote'], 20, 40), ('Inventory', ['stock item, movement'], 330, 20), ('Invoicing', ['invoice, tax, numbering'], 330, 150),
           ('Accounting', ['ledger, posting, period'], 640, 150), ('Identity', ['users, roles'], 20, 170)]
    for n, l, x, y in ctx: o.append(card(x, y, 220, 70, n, l, 't' if n != 'Identity' else 'b'))
    o.append(line(240, 70, 328, 55, 'lh', 'ah')); o.append(T(250, 50, 'OrderConfirmed', 's'))
    o.append(line(240, 90, 328, 175, 'lh', 'ah'))
    o.append(line(550, 185, 638, 185, 'lh', 'ah')); o.append(T(560, 178, 'InvoiceIssued', 's'))
    o.append(card(640, 30, 220, 60, 'Tax authority API', ['external model'], 'w'))
    o.append(card(640, 245, 220, 0.01, '', [], 'w'))
    o.append(box(565, 95, 70, 40, 'hf', 4)); o.append(T(600, 119, 'ACL', 'wt bd', 'middle'))
    o.append(line(750, 90, 620, 97, 'l', None)); o.append(line(580, 135, 550, 160, 'l'))
    o.append(T(20, 262, 'ACL = anti-corruption layer translating the foreign model', 's'))
    return ''.join(o)
R['CONTEXTS'] = _contexts()

def _modmono():
    o = []
    o.append(box(15, 15, 870, 250, 'dash', 12)); o.append(T(30, 35, 'one deployable application', 's'))
    mods = ['Ordering', 'Invoicing', 'Inventory', 'Accounting']
    for i, m in enumerate(mods):
        x = 35 + i * 212
        o.append(card(x, 45, 190, 36, m + ' API', [], 'tf')); o.append(card(x, 88, 190, 56, 'internal', ['domain, use cases'], 't'))
        o.append(card(x, 195, 190, 44, m.lower() + ' schema', [], 'b')); o.append(line(x + 95, 144, x + 95, 193))
    o.append(path('M225,63 C300,30 380,30 459,50', 'l', 'a')); o.append(T(270, 30, 'reserve stock (public API)', 's'))
    o.append(card(300, 152, 300, 30, 'event bus + outbox: OrderConfirmed', [], 'h'))
    o.append(line(130, 144, 300, 167, 'lh', 'ah'))
    o.append(path('M330,195 L180,215', 'ld', None)); o.append(T(200, 190, '✗ no direct table access', 's'))
    return ''.join(o)
R['MODMONO'] = _modmono()

def _strangler():
    o = []
    for k, (title, legacy_share) in enumerate((('Stage 1', 1.0), ('Stage 2', 0.7), ('Stage 3', 0.15))):
        x = 20 + k * 300
        o.append(T(x + 130, 20, title, 'bd', 'middle'))
        o.append(card(x + 60, 35, 140, 40, 'Router / facade', [], 'tf'))
        o.append(box(x, 110, 260 * legacy_share, 60, 'h', 6))
        if legacy_share > 0.3: o.append(T(x + 130 * legacy_share, 145, 'legacy', 's', 'middle'))
        if legacy_share < 1:
            o.append(box(x + 260 * legacy_share + 4, 110, 260 * (1 - legacy_share) - 4, 60, 't', 6))
            o.append(T(x + 260 * legacy_share + 130 * (1 - legacy_share), 145, 'new', 's', 'middle'))
        o.append(line(x + 130, 75, x + 130 * legacy_share, 108, 'lh', 'ah'))
        if legacy_share < 1: o.append(line(x + 150, 75, x + 260 * legacy_share + 130 * (1 - legacy_share), 108, 'lt', 'at'))
    o.append(T(450, 220, 'features move one at a time; the legacy part shrinks until it can be removed', 's', 'middle'))
    return ''.join(o)
R['STRANGLER'] = _strangler()

def _pyramid():
    o = []
    o.append(T(220, 20, 'Test pyramid', 'bd', 'middle'))
    for k, (lab, w, cls) in enumerate((('E2E', 90, 'h'), ('Integration', 200, 't'), ('Unit', 330, 'tf'))):
        y = 40 + k * 65; o.append(box(220 - w / 2, y, w, 58, cls, 4)); o.append(T(220, y + 34, lab, tc(cls, 'bd'), 'middle'))
    o.append(T(660, 20, 'Testing trophy', 'bd', 'middle'))
    for k, (lab, w, h, cls) in enumerate((('E2E', 90, 34, 'h'), ('Integration', 300, 80, 't'), ('Unit', 180, 40, 'tf'), ('Static analysis', 260, 34, 'b'))):
        y = [40, 78, 162, 206][k]; o.append(box(660 - w / 2, y, w, h, cls, 4)); o.append(T(660, y + h / 2 + 5, lab, tc(cls, 'bd'), 'middle'))
    o.append(T(450, 262, 'both: few slow E2E tests, fast feedback, each bug caught at the lowest level', 's', 'middle'))
    return ''.join(o)
R['PYRAMID'] = _pyramid()

def _doubles():
    o = []
    o.append(card(340, 85, 220, 60, 'Class under test', [], 'tf'))
    o.append(card(20, 20, 230, 50, 'Repository reads, clock', ['incoming queries'], 'b'))
    o.append(card(20, 160, 230, 50, 'Fakes / stubs', ['not verified'], 'b'))
    o.append(line(250, 45, 338, 100, 'l')); o.append(line(250, 185, 338, 130, 'l'))
    o.append(card(650, 20, 230, 50, 'SMS, email, events', ['outgoing commands'], 'h'))
    o.append(card(650, 160, 230, 50, 'Mocks / spies', ['verify the call'], 'h'))
    o.append(line(560, 100, 648, 45, 'lh', 'ah')); o.append(line(560, 130, 648, 185, 'lh', 'ah'))
    o.append(card(340, 170, 220, 46, 'Value objects, pure services', ['use for real'], 't'))
    o.append(line(450, 145, 450, 168, 'l', None))
    return ''.join(o)
R['DOUBLES'] = _doubles()

def _tddcycle():
    o = []
    for k, (lab, sub, cls, x) in enumerate((('Red', 'write a failing test', 'hf', 80), ('Green', 'simplest code to pass', 'tf', 360), ('Refactor', 'improve, stay green', 't', 640))):
        o.append(card(x, 70, 190, 70, lab, [sub], cls))
    o.append(line(270, 105, 358, 105, 'l')); o.append(line(550, 105, 638, 105, 'l'))
    o.append(path('M735,140 C735,210 175,210 175,142', 'lt', 'at')); o.append(T(450, 200, 'next test (minutes per loop)', 's', 'middle'))
    return ''.join(o)
R['TDDCYCLE'] = _tddcycle()

def _contract():
    o = []
    o.append(card(20, 40, 180, 56, 'Consumer tests', ['Angular app'], 't'))
    o.append(card(230, 40, 160, 56, 'Mock provider', ['records interactions'], 'b'))
    o.append(card(370, 160, 160, 56, 'Contract broker', ['pacts + versions'], 'h'))
    o.append(card(700, 40, 180, 56, 'Provider verification', ['Spring service CI'], 't'))
    o.append(card(700, 160, 180, 56, 'can-i-deploy?', ['compatibility check'], 'tf'))
    o.append(line(200, 68, 228, 68)); o.append(line(310, 96, 400, 158, 'lh', 'ah')); o.append(T(270, 135, 'publish contract', 's'))
    o.append(line(530, 175, 698, 80, 'lh', 'ah')); o.append(T(560, 110, 'replay requests', 's'))
    o.append(line(530, 195, 698, 190)); o.append(T(20, 245, 'consumers state what they use; providers verify every consumer before deploying', 's'))
    return ''.join(o)
R['CONTRACT'] = _contract()

def _pipeline():
    s, xs, w = flow([('Every push', ['lint, unit, arch', '~5 min'], 't'), ('Pull request', ['integration, contracts', 'build image once'], 't'),
                     ('After merge', ['staging deploy', 'E2E smoke, API'], 'b'), ('Nightly', ['full E2E, mutation', 'load, scans'], 'h'),
                     ('Production', ['canary + rollback', 'synthetic checks'], 'tf')], 60, 90)
    return s + T(20, 200, 'cheap and likely-to-fail checks first; the same artefact is promoted through every stage', 's')
R['PIPELINE'] = _pipeline()

def _case():
    o = []
    o.append(T(20, 20, 'driving adapters', 's'))
    for k, n in enumerate(('Statement upload', 'Nightly dunning job', 'Manual matching API')):
        o.append(card(20, 35 + k * 62, 160, 46, n, [], 'w')); o.append(line(180, 58 + k * 62, 228, 120))
    o.append(box(230, 30, 330, 240, 'dash', 12)); o.append(T(395, 50, 'Receivables module', 'bd', 'middle'))
    o.append(card(250, 62, 290, 70, 'Use cases', ['ImportStatement, AutoMatch,', 'AllocateManually, RunDunning'], 't'))
    o.append(card(250, 148, 290, 100, 'Domain', ['OpenItem, Payment, Allocation', 'MatchingPolicy, DunningPolicy', '(pure)'], 'tf'))
    o.append(T(600, 20, 'ports → driven adapters', 's'))
    for k, n in enumerate(('CAMT.053 parser', 'PostgreSQL repository', 'Email notifier', 'Outbox publisher')):
        o.append(card(600, 35 + k * 58, 170, 44, n, [], 'b')); o.append(line(560, 100, 598, 57 + k * 58, 'lt', 'at'))
    o.append(card(790, 180, 95, 90, 'Events', ['Invoicing', 'Accounting', 'Sales'], 'h')); o.append(line(770, 237, 788, 225, 'lh', 'ah'))
    return ''.join(o)
R['CASE'] = _case()
