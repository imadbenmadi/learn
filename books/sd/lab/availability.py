"""Availability arithmetic: serial chains, redundancy, and what the 'nines' mean."""
def down(a, unit=365 * 24 * 60): return (1 - a) * unit
print("Allowed downtime per year / per 30-day month")
for a in (0.99, 0.999, 0.9995, 0.9999, 0.99999):
    print(f"   {a*100:8.3f} %: {down(a)/60:7.2f} h/year   {down(a, 30*24*60):6.1f} min/month")
chain = [("load balancer", 0.9999), ("API service", 0.999), ("database", 0.9995), ("cache", 0.999), ("payment API", 0.998)]
a = 1.0
for _, x in chain: a *= x
print("\nSerial chain (every component needed):")
print("   " + " x ".join(f"{x}" for _, x in chain) + f" = {a:.5f} ({down(a)/60:.1f} h/year down)")
print("\nRedundancy: n independent copies, any one is enough: 1 - (1 - a)^n")
for n in (1, 2, 3):
    print(f"   API service at 99.9 % x{n}: {1-(1-0.999)**n:.9f}")
print("   (assumes independent failures; a shared bad deploy or region outage breaks this)")
a2 = 0.9999 * (1 - (1 - 0.999) ** 2) * 0.9995 * (1 - (1 - 0.999) ** 2) * 0.998
print(f"\nChain with 2 API replicas and 2 caches: {a2:.5f}; the external payment API dominates")
print(f"Payments made asynchronous (queue + retry), out of the chain: {a2/0.998:.5f}")
