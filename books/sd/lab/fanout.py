"""News feed: cost of fan-out on write vs fan-out on read, with a few celebrity accounts."""
import random
random.seed(22)
users = 1_000_000
followers = [int(min(5e6, random.paretovariate(1.2) * 20)) for _ in range(users)]
celebs = sorted(range(users), key=lambda u: -followers[u])[:100]
posts_per_day = 0.5; reads_per_day = 20; follows_per_user = 200
total_followers = sum(followers)
w_push = posts_per_day * total_followers
w_push_hybrid = posts_per_day * (total_followers - sum(followers[u] for u in celebs))
r_pull = users * reads_per_day * follows_per_user
r_hybrid = users * reads_per_day * 1   # read precomputed feed + merge celebrity posts (few)
print(f"{users:,} users; followers per user: median {sorted(followers)[users//2]}, max {max(followers):,}")
print(f"Top 100 accounts hold {100*sum(followers[u] for u in celebs)/total_followers:.1f} % of all follow edges")
print("Daily work (timeline writes or post lookups):")
print(f"   fan-out on write (push): {w_push/1e6:8,.1f} M feed inserts/day")
print(f"      one post by the biggest account = {max(followers):,} inserts")
print(f"   fan-out on read (pull):  {r_pull/1e9:8,.1f} B post lookups/day ({follows_per_user} followees per read)")
print(f"   hybrid (push all but top 100, pull those at read time): {w_push_hybrid/1e6:,.1f} M inserts/day")
