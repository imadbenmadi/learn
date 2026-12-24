"""Quorum reads and writes: how often a read misses the latest write (N = 3 replicas, lagging replication)."""
import random
random.seed(7)
def trial(R, W, N=3, lag_ms=30, gap_ms=10):
    # a write is acknowledged once W replicas have it; others receive it after a random lag
    arrive = sorted(random.expovariate(1 / 5) for _ in range(N))            # ms until each replica applies it
    acked = arrive[W - 1]
    late = [a if i < W else a + random.expovariate(1 / lag_ms) for i, a in enumerate(arrive)]
    read_t = acked + random.expovariate(1 / gap_ms)                         # client reads soon after the ack
    asked = random.sample(range(N), R)
    return any(late[i] <= read_t for i in asked)
print("N = 3 replicas; reads shortly after an acknowledged write")
print("   R  W   R+W>N   reads that saw the new value")
for R, W in ((1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)):
    ok = sum(trial(R, W) for _ in range(20000)) / 20000
    print(f"   {R}  {W}   {'yes' if R+W>3 else 'no ':5s}  {100*ok:6.2f} %")
