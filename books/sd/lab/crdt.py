"""Collaborative editing without a central lock: a G-counter and an observed-remove set, merged in any order."""
import itertools, random
class GCounter:
    def __init__(self, me): self.me = me; self.c = {}
    def inc(self, n=1): self.c[self.me] = self.c.get(self.me, 0) + n
    def merge(self, o): self.c = {k: max(self.c.get(k, 0), o.c.get(k, 0)) for k in self.c.keys() | o.c.keys()}
    def value(self): return sum(self.c.values())
class ORSet:
    def __init__(self, me): self.me = me; self.adds = set(); self.removes = set(); self.n = 0
    def add(self, x): self.n += 1; self.adds.add((x, f"{self.me}{self.n}"))
    def remove(self, x): self.removes |= {t for t in self.adds if t[0] == x}
    def merge(self, o): self.adds |= o.adds; self.removes |= o.removes
    def value(self): return sorted({x for x, t in self.adds - self.removes})
print("Phone, laptop and server edit offline, then sync in every possible order")
results = set()
for order in itertools.permutations(range(3)):
    reps = [GCounter(n) for n in "PLS"]; sets = [ORSet(n) for n in "PLS"]
    reps[0].inc(3); reps[1].inc(2); reps[2].inc(5)
    sets[0].add("milk"); sets[0].add("eggs"); sets[1].add("bread"); sets[1].merge(sets[0]); sets[1].remove("eggs"); sets[2].add("eggs")
    for i in order:
        for j in range(3):
            reps[j].merge(reps[i]); sets[j].merge(sets[i])
    results.add((tuple(r.value() for r in reps), tuple(tuple(s.value()) for s in sets)))
for r in results:
    print(f"   counter on each replica: {r[0]}; list on each replica: {list(r[1][0])}")
print(f"   distinct final states over {len(list(itertools.permutations(range(3))))} merge orders: {len(results)}")
print("   'eggs' survives: the laptop's remove never saw the server's concurrent add (add wins)")
