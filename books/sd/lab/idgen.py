"""Generating IDs for a URL shortener: random base62, hash prefixes, counters and Snowflake IDs."""
import random, hashlib, string, time, math
random.seed(18); B62 = string.digits + string.ascii_letters
def b62(n):
    s = ""
    while n: n, r = divmod(n, 62); s = B62[r] + s
    return s or "0"
print("Key space of base62 codes: " + ", ".join(f"{k} chars = {62**k:.2e}" for k in (6, 7, 8)))
for k in (6, 7):
    for n in (1e6, 1e8, 1e9):
        p = 1 - math.exp(-n * n / (2 * 62 ** k))
        print(f"   {k} random chars, {n:>13,.0f} URLs: P(any collision) {p:.3f}, expected {n*n/(2*62**k):>12,.1f}")
seen = set(); coll = 0
for i in range(2_000_000):
    c = "".join(random.choice(B62) for _ in range(5)); coll += c in seen; seen.add(c)
print(f"Measured: 2 M random 5-char codes (916 M space): {coll:,} collisions, predicted ~{2e6**2/(2*62**5):,.0f}")
urls = [f"https://example.com/page/{i}" for i in range(300_000)]
pref = [hashlib.sha256(u.encode()).hexdigest()[:6] for u in urls]
print(f"First 6 hex chars of SHA-256, 300,000 URLs: {len(pref)-len(set(pref)):,} collisions -> check and retry")
print("\nCounter + base62 (central or range-allocated counter): 1, 1e6, 3.5e12 ->",
      b62(1), b62(10**6), b62(int(3.5e12)))
EPOCH = 1_700_000_000_000
def snowflake(ms, machine, seq): return ((ms - EPOCH) << 22) | (machine << 12) | seq
now = int(time.time() * 1000); sid = snowflake(now, 37, 5)
print(f"Snowflake 41 time | 10 machine | 12 sequence bits: {sid} = '{b62(sid)}'")
print(f"   capacity: 4,096 ids per ms per machine, 1,024 machines, {2**41/1000/86400/365:.0f} years of timestamps")
print(f"   ids sort by creation time: decode time = {(sid >> 22) + EPOCH == now}, machine = {(sid >> 12) & 1023}")
