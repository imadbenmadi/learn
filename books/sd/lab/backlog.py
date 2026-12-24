"""Queue backlog: consumers vs arrival rate, a daily peak, and autoscaling on lag."""
import math
def day(consumers_fn, per_consumer=50):
    backlog = 0; worst = 0; worst_lat = 0; out = []
    for minute in range(24 * 60):
        rate = 2000 + 1800 * math.sin((minute - 360) / 1440 * 2 * math.pi)   # msgs/s, peak 3,800 at 12:00
        cap = consumers_fn(minute, backlog) * per_consumer
        backlog = max(0, backlog + (rate - cap) * 60)
        worst = max(worst, backlog); worst_lat = max(worst_lat, backlog / max(cap, 1))
        out.append(backlog)
    return worst, worst_lat
print("Arrivals 200-3,800 msg/s over a day (peak at noon); each consumer handles 50 msg/s")
print("   policy                                 max backlog     max delay")
for name, fn in (("fixed 60 consumers (average load)", lambda m, b: 60),
                 ("fixed 80 consumers (peak + 5 %)", lambda m, b: 80),
                 ("autoscale on lag (2-min delay): 10..100", None)):
    if fn is None:
        state = {"c": 10, "hist": []}
        def fn(m, b, state=state):                     # reacts to what it saw 2 minutes ago (metrics + scaling delay)
            state["hist"].append(b); seen = state["hist"][-3] if len(state["hist"]) >= 3 else 0
            if seen > 50 * state["c"] * 60: state["c"] = min(100, math.ceil(state["c"] * 1.3))
            elif seen == 0 and m % 10 == 0: state["c"] = max(10, state["c"] - 2)
            return state["c"]
    w, lat = day(fn)
    print(f"   {name:38s} {w:12,.0f} msgs {lat/60:9.1f} min")
print("   (a partition can be read by one consumer per group: partitions >= max consumers)")
