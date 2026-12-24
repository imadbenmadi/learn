"""Geohash: encoding locations, prefix = area, and finding nearby drivers with the 9-cell search."""
import random, math
B32 = "0123456789bcdefghjkmnpqrstuvwxyz"
def encode(lat, lon, prec):
    lat_r, lon_r, bits, even, out, ch = [-90, 90], [-180, 180], 0, True, "", 0
    while len(out) < prec:
        r, v = (lon_r, lon) if even else (lat_r, lat)
        mid = (r[0] + r[1]) / 2
        if v >= mid: ch = ch * 2 + 1; r[0] = mid
        else: ch = ch * 2; r[1] = mid
        even = not even; bits += 1
        if bits == 5: out += B32[ch]; bits = 0; ch = 0
    return out
def dist(a, b):
    R = 6371; p1, p2 = math.radians(a[0]), math.radians(b[0]); dp = p2 - p1; dl = math.radians(b[1] - a[1])
    return 2 * R * math.asin(math.sqrt(math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
keleti = (47.5003, 19.0839)
print("Keleti station, Budapest at different precisions:")
for p in (4, 5, 6, 7, 8):
    w = {4: "39 x 19.5 km", 5: "4.9 x 4.9 km", 6: "1.2 x 0.6 km", 7: "153 x 153 m", 8: "38 x 19 m"}[p]
    print(f"   {p} chars: {encode(*keleti, p):8s} (cell ~{w})")
random.seed(26)
drivers = [(47.5003 + random.gauss(0, 0.03), 19.0839 + random.gauss(0, 0.045)) for _ in range(20000)]
cells = {}
for d in drivers: cells.setdefault(encode(*d, 6), []).append(d)
rider = (47.4979, 19.0402)                           # Deak ter
c = encode(*rider, 6)
same = cells.get(c, [])
# neighbours: sample points around the rider to collect the 8 adjacent cells
nb = {encode(rider[0] + dy * 0.0055, rider[1] + dx * 0.011, 6) for dy in (-1, 0, 1) for dx in (-1, 0, 1)}
cand = [d for cc in nb for d in cells.get(cc, [])]
best = min(drivers, key=lambda d: dist(rider, d))
print(f"\n20,000 drivers around the city; rider at Deak ter, cell {c}")
print(f"   drivers in the rider's cell: {len(same)}; in the 3 x 3 block: {len(cand)} of 20,000 examined")
print(f"   nearest found in block: {min(dist(rider, d) for d in cand)*1000:.0f} m; true nearest: {dist(rider, best)*1000:.0f} m")
