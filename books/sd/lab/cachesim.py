"""Cache hit ratio under a Zipf-like popularity distribution: LRU vs LFU vs FIFO, and cache size."""
import random, collections, bisect, itertools
random.seed(6); N = 100_000; s = 1.0
w = [1 / (i + 1) ** s for i in range(N)]; cum = list(itertools.accumulate(w)); tot = cum[-1]
reqs = [bisect.bisect(cum, random.random() * tot) for _ in range(400_000)]
def sim(kind, cap):
    hits = 0
    if kind == "LRU":
        c = collections.OrderedDict()
        for k in reqs:
            if k in c: hits += 1; c.move_to_end(k)
            else:
                c[k] = 1
                if len(c) > cap: c.popitem(last=False)
    elif kind == "FIFO":
        c = set(); q = collections.deque()
        for k in reqs:
            if k in c: hits += 1
            else:
                c.add(k); q.append(k)
                if len(q) > cap: c.discard(q.popleft())
    else:  # LFU with a frequency count kept for cached items only (simplified)
        cnt = {}; heap = []
        import heapq
        for k in reqs:
            if k in cnt:
                hits += 1; cnt[k] += 1; heapq.heappush(heap, (cnt[k], k))
            else:
                if len(cnt) >= cap:
                    while True:
                        f, v = heapq.heappop(heap)
                        if v in cnt and cnt[v] == f: del cnt[v]; break
                cnt[k] = 1; heapq.heappush(heap, (1, k))
    return hits / len(reqs)
print(f"{len(reqs):,} requests over {N:,} keys, Zipf popularity (s = {s})")
print("   cache size   % of keys    LRU     LFU     FIFO")
for cap in (100, 1000, 5000, 20000):
    print(f"   {cap:9,} {100*cap/N:9.1f} %  " + "  ".join(f"{100*sim(k, cap):5.1f}%" for k in ("LRU", "LFU", "FIFO")))
