"""Load-balancing algorithms compared by tail latency (simulation of 10 servers, one slow)."""
import random, heapq, statistics
random.seed(5)
def run(policy, n_req=60000, servers=10, rate=900.0):
    speed = [1.0] * servers; speed[0] = 0.25          # server 0 is degraded (GC pauses, noisy neighbour)
    free_at = [0.0] * servers; active = [[] for _ in range(servers)]; t = 0.0; lat = []; rr = 0
    for i in range(n_req):
        t += random.expovariate(rate)
        for s in range(servers):
            active[s] = [e for e in active[s] if e > t]
        if policy == "round robin": s = rr % servers; rr += 1
        elif policy == "random": s = random.randrange(servers)
        elif policy == "least connections": s = min(range(servers), key=lambda k: len(active[k]))
        else:                                          # power of two random choices
            a, b = random.sample(range(servers), 2); s = a if len(active[a]) <= len(active[b]) else b
        service = random.expovariate(1 / 0.008) / speed[s]
        start = max(t, free_at[s]); free_at[s] = start + service; active[s].append(free_at[s]); lat.append(free_at[s] - t)
    lat.sort(); return statistics.median(lat), lat[int(.99 * len(lat))], lat[int(.999 * len(lat))]
print("10 servers, one 4x slower; 900 req/s, 8 ms mean service time (single-threaded servers)")
print("   policy               p50 (ms)   p99 (ms)   p99.9 (ms)")
for p in ("round robin", "random", "least connections", "power of two choices"):
    m, p99, p999 = run(p)
    print(f"   {p:20s} {m*1000:8.1f} {p99*1000:10.1f} {p999*1000:11.1f}")
