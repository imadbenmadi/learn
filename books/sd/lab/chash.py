"""Consistent hashing vs modulo hashing: how many keys move when a node joins."""
import hashlib, bisect, statistics
def h(s): return int(hashlib.md5(s.encode()).hexdigest()[:12], 16)
keys = [f"user:{i}" for i in range(200_000)]
def modulo(n): return {k: h(k) % n for k in keys}
class Ring:
    def __init__(self, nodes, vnodes):
        self.pts = sorted((h(f"{n}#{v}"), n) for n in nodes for v in range(vnodes)); self.hs = [p for p, _ in self.pts]
    def get(self, k): i = bisect.bisect(self.hs, h(k)) % len(self.pts); return self.pts[i][1]
a, b = modulo(10), modulo(11)
print(f"Modulo hashing, 10 -> 11 nodes: {100*sum(a[k] != b[k] for k in keys)/len(keys):.1f} % of keys move")
for v in (1, 10, 100, 500):
    r1 = Ring(range(10), v); r2 = Ring(range(11), v)
    m1 = {k: r1.get(k) for k in keys}; moved = sum(m1[k] != r2.get(k) for k in keys)
    load = [0] * 10
    for k in keys: load[m1[k]] += 1
    cv = statistics.pstdev(load) / statistics.mean(load)
    print(f"Consistent hashing, {v:3d} vnodes/node: {100*moved/len(keys):5.1f} % move;"
          f" load spread (std/mean) {100*cv:5.1f} %")
print("Ideal: 1/11 = 9.1 % of keys move")
