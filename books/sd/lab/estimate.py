"""Back-of-the-envelope estimation for a photo-sharing service, step by step."""
DAU = 50_000_000; uploads_per_user_day = 0.2; views_per_user_day = 40
photo_mb = 2.0; thumb_kb = 3 * 40; meta_bytes = 500; peak = 3
sec_day = 86_400
up_rps = DAU * uploads_per_user_day / sec_day; view_rps = DAU * views_per_user_day / sec_day
print(f"Daily active users: {DAU:,}")
print(f"Uploads:  {DAU*uploads_per_user_day:,.0f}/day = {up_rps:,.0f}/s average, {up_rps*peak:,.0f}/s at peak (x{peak})")
print(f"Views:    {DAU*views_per_user_day:,.0f}/day = {view_rps:,.0f}/s average, {view_rps*peak:,.0f}/s at peak")
print(f"Read:write ratio = {views_per_user_day/uploads_per_user_day:.0f}:1")
day_bytes = DAU * uploads_per_user_day * (photo_mb * 1e6 + thumb_kb * 1e3 + meta_bytes)
print(f"New storage: {day_bytes/1e12:.1f} TB/day, {day_bytes*365/1e15:.2f} PB/year (before replication)")
print(f"With 3 replicas or 1.5x erasure coding: {day_bytes*365*3/1e15:.1f} PB or {day_bytes*365*1.5/1e15:.1f} PB/year")
egress = view_rps * peak * 300e3 * 8
print(f"Peak egress if each view loads a 300 KB image: {egress/1e9:,.0f} Gbit/s -> CDN required")
meta_rows = DAU * uploads_per_user_day * 365
print(f"Metadata rows per year: {meta_rows/1e9:.2f} billion x {meta_bytes} B = {meta_rows*meta_bytes/1e12:.1f} TB")
hot = 0.2 * DAU * uploads_per_user_day * 7 * thumb_kb * 1e3
print(f"Cache for thumbnails of the last 7 days (20 % hot): {hot/1e9:,.0f} GB")
servers = view_rps * peak / 5000
print(f"API servers at 5,000 req/s each for peak views: {servers:,.0f} (+ headroom -> ~{int(servers*1.5)+1})")
