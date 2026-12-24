"""Rate-limiting algorithms on the same bursty traffic: fixed window, sliding log, sliding counter, token bucket."""
import random, collections
random.seed(10)
LIMIT, WIN = 100, 60.0                                   # 100 requests per 60 s
events = sorted([random.uniform(0, 600) for _ in range(600)] + [59.5 + random.random() * 0.4 for _ in range(100)]
                + [60.0 + random.random() * 0.4 for _ in range(100)])
def fixed():
    c = collections.Counter(); ok = []
    for t in events:
        w = int(t // WIN)
        if c[w] < LIMIT: c[w] += 1; ok.append(t)
    return ok
def sliding_log():
    q = collections.deque(); ok = []
    for t in events:
        while q and q[0] <= t - WIN: q.popleft()
        if len(q) < LIMIT: q.append(t); ok.append(t)
    return ok
def sliding_counter():
    c = collections.Counter(); ok = []
    for t in events:
        w = int(t // WIN); frac = (t % WIN) / WIN
        est = c[w - 1] * (1 - frac) + c[w]
        if est < LIMIT: c[w] += 1; ok.append(t)
    return ok
def bucket(rate=LIMIT / WIN, cap=20):
    tokens, last, ok = cap, 0.0, []
    for t in events:
        tokens = min(cap, tokens + (t - last) * rate); last = t
        if tokens >= 1: tokens -= 1; ok.append(t)
    return ok
def worst(ok):
    ok = sorted(ok); j = 0; best = 0
    for i, t in enumerate(ok):
        while ok[j] <= t - WIN: j += 1
        best = max(best, i - j + 1)
    return best
print(f"{len(events)} requests in 10 minutes incl. a burst of 200 around t = 60 s; limit {LIMIT} per {WIN:.0f} s")
print("   algorithm                 allowed   max in any 60 s window   memory per client")
for name, f, mem in (("fixed window", fixed, "1 counter"), ("sliding log", sliding_log, "1 timestamp per request"),
                     ("sliding window counter", sliding_counter, "2 counters"), ("token bucket (burst 20)", bucket, "2 numbers")):
    ok = f(); print(f"   {name:25s} {len(ok):7d} {worst(ok):14d}            {mem}")
