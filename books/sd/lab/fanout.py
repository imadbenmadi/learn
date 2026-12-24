"""News feed: cost of fan-out on write vs fan-out on read, with a few celebrity accounts."""
import random
random.seed(22)
users = 1_000_000
followers = [int(min(users - 1, random.paretovariate(1.2) * 20)) for _ in range(users)]
celebs = sorted(range(users), key=lambda u: -followers[u])[:100]
total = sum(followers); following = total / users        # every follow edge has two ends
posts_per_day = 0.5; reads_per_day = 20
w_push = posts_per_day * total
celeb_edges = sum(followers[u] for u in celebs)
w_hybrid = posts_per_day * (total - celeb_edges)
r_pull = users * reads_per_day * following
celeb_followed = following * celeb_edges / total          # celebrities followed by an average user
print(f"{users:,} users; followers per user: median {sorted(followers)[users//2]}, "
      f"mean {following:.0f}, max {max(followers):,}")
print(f"Top 100 accounts hold {100*celeb_edges/total:.1f} % of all follow edges")
print("Daily work, 0.5 posts and 20 feed reads per user per day:")
print(f"   fan-out on write (push): {w_push/1e6:8,.1f} M feed inserts/day")
print(f"      one post by the biggest account = {max(followers):,} inserts")
print(f"   fan-out on read (pull):  {r_pull/1e9:8,.1f} B timeline lookups/day ({following:.0f} per read)")
print(f"   hybrid: push for all but top 100: {w_hybrid/1e6:,.1f} M inserts/day;")
print(f"      each read also merges ~{celeb_followed:.0f} celebrity timelines")
