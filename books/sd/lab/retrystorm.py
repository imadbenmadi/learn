"""Retry storms: a brief outage, then recovery - with naive retries, backoff with jitter, and a retry budget."""
import random
random.seed(13)
def sim(policy, seconds=120, base_rps=800, capacity=1000):
    pending = []  # (time_due, attempt)
    load_trace = []; done = 0; failed = 0
    for sec in range(seconds):
        new = [(sec, 0)] * base_rps
        due = [p for p in pending if p[0] <= sec]; pending = [p for p in pending if p[0] > sec]
        work = new + due
        down = 30 <= sec < 40                                   # 10-second outage of the dependency
        cap = 0 if down else capacity
        if len(work) > capacity and not down:              # overload: time wasted on timeouts and queueing
            cap = max(int(0.3 * capacity), int(capacity * capacity / len(work)))
        random.shuffle(work); served, rejected = work[:cap], work[cap:]
        done += len(served); load_trace.append(len(work))
        retries_allowed = int(0.1 * base_rps) if policy == "budget" else 10**9
        for _, att in rejected:
            if att >= 5 or retries_allowed <= 0: failed += 1; continue
            retries_allowed -= 1
            if policy == "immediate": delay = 1
            else: delay = min(30, 2 ** att) * (random.random() if policy != "fixed" else 1)
            pending.append((sec + max(1, int(round(delay))), att + 1))
    rec = next((s for s in range(40, seconds) if load_trace[s] <= capacity), None)
    return max(load_trace), rec, done, failed
print("800 req/s; capacity 1,000 req/s, lower under overload; outage t=30-40 s; <= 5 retries")
print("   policy                         peak offered load   back to normal at   failed")
for p, name in (("immediate", "retry after 1 s"), ("backoff", "exponential backoff + jitter"), ("budget", "backoff + 10 % retry budget")):
    peak, rec, done, failed = sim(p)
    print(f"   {name:30s} {peak:10,d} req/s {('t = %d s' % rec) if rec else 'never':>16s} {failed:10,d}")
