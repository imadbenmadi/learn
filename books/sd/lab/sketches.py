"""Probabilistic data structures: Bloom filter, HyperLogLog and Count-Min sketch, measured."""
import hashlib, math, random, collections
random.seed(37)
def hs(x, seed): return int.from_bytes(hashlib.blake2b(f"{seed}:{x}".encode(), digest_size=8).digest(), "big")
class Bloom:
    def __init__(self, n, p):
        self.m = int(-n * math.log(p) / math.log(2) ** 2); self.k = max(1, round(self.m / n * math.log(2))); self.bits = bytearray(self.m // 8 + 1)
    def add(self, x):
        for i in range(self.k): b = hs(x, i) % self.m; self.bits[b // 8] |= 1 << (b % 8)
    def __contains__(self, x): return all(self.bits[(b := hs(x, i) % self.m) // 8] >> (b % 8) & 1 for i in range(self.k))
bf = Bloom(100_000, 0.01)
for i in range(100_000): bf.add(f"url-{i}")
fp = sum(f"other-{i}" in bf for i in range(100_000)) / 100_000
print(f"Bloom filter for 100,000 URLs, target 1 % false positives: {bf.m/8/1024:.0f} KiB, k = {bf.k}")
print(f"   false positives on 100,000 unseen URLs: {100*fp:.2f} %; false negatives: impossible")
print(f"   storing the URLs themselves (~60 B each): {100_000*60/1024/1024:.1f} MiB")
class HLL:
    def __init__(self, b=12): self.b = b; self.m = 1 << b; self.r = [0] * self.m
    def add(self, x):
        h = hs(x, 99); j = h & (self.m - 1); w = h >> self.b
        self.r[j] = max(self.r[j], (64 - self.b) - w.bit_length() + 1)
    def count(self):
        a = 0.7213 / (1 + 1.079 / self.m); e = a * self.m * self.m / sum(2.0 ** -v for v in self.r)
        z = self.r.count(0)
        return self.m * math.log(self.m / z) if e <= 2.5 * self.m and z else e
for n in (1_000, 100_000, 1_000_000):
    h = HLL()
    for i in range(n): h.add(f"user-{i}")
    print(f"HyperLogLog, 4,096 registers: unique {n:>9,}, estimate {h.count():>11,.0f} ({100*(h.count()/n-1):+.1f} %)")
w, d = 64, 4; cm = [[0] * w for _ in range(d)]
stream = [int(random.paretovariate(1.1)) for _ in range(500_000)]; true = collections.Counter(stream)
for x in stream:
    for i in range(d): cm[i][hs(x, i) % w] += 1
est = lambda x: min(cm[i][hs(x, i) % w] for i in range(d))
top = true.most_common(3); rare = [k for k, v in true.items() if v == 1][:3]
print(f"Count-Min sketch {d} x {w} counters, 500,000 events, {len(true):,} distinct keys:")
for k, v in top + [(r, true[r]) for r in rare]:
    print(f"   key {k:>8}: true {v:7,}, estimate {est(k):7,}")
print("   never undercounts; tiny error for heavy hitters, large relative error for rare keys")
