NUM = 12
TITLE = "System Design Under the Hood"
LEAD = ("How large software systems are designed: how requirements become numbers, numbers become architecture, and "
        "architecture survives traffic, failures and growth. The book builds every component from the mechanism up "
        "(load balancers, caches, replication, partitioning, queues, rate limiters, consistency) with real simulations, "
        "then applies them to more than twenty complete designs of real systems, from a URL shortener to payments, "
        "chat, video, ride-hailing, collaborative editing, a multi-tenant ERP and an LLM platform.")
NAV = [("#contents", "Contents"), ("#ch0", "0 Method"), ("#ch1", "I Foundations"), ("#ch5", "II Building blocks"),
       ("#ch14", "III Operating"), ("#ch18", "IV Designs"), ("#ch38", "V Practice"), ("#appx", "Appendices")]
CONTENTS = [
    ("#ch0", "Chapter 0 · How to design a system", "The design process, the vocabulary, and one worked example end to end"),
    ("#ch1", "Part I · Foundations", "1. Numbers and estimation · 2. Requirements, SLOs and availability · 3. APIs and protocols · 4. Data models and choosing storage"),
    ("#ch5", "Part II · Building blocks", "5. Load balancing · 6. Caching · 7. Replication · 8. Partitioning · 9. Consistency and transactions across services · 10. Queues and streams · 11. Rate limiting and overload · 12. Search · 13. Files, blobs and media"),
    ("#ch14", "Part III · Operating real systems", "14. Reliability patterns · 15. Observability · 16. Security and multi-tenancy · 17. Deployment, multi-region and disaster recovery"),
    ("#ch18", "Part IV · Designs worked end to end", "18. URL shortener · 19. Distributed rate limiter · 20. Notifications · 21. Chat · 22. News feed · 23. Typeahead · 24. File sync · 25. Video streaming · 26. Ride-hailing · 27. Payments and ledger · 28. Flash sale and inventory · 29. Ticket booking · 30. Virtual queue · 31. Multi-tenant ERP · 32. Job scheduler · 33. Metrics and logs platform · 34. Web crawler · 35. Collaborative editing · 36. LLM assistant platform · 37. Leaderboards and counters"),
    ("#ch38", "Part V · Practice", "38. From one server to ten million users · 39. Design documents, reviews and interviews"),
    ("#appx", "Appendices", "A. Numbers and formulas · B. Building blocks at a glance · C. Exercise bank · D. Glossary"),
]
NOTE = ("Blocks marked <em>Real output</em> are results of simulations and small programs run while this book was written "
        "(Python 3 on a 2-core Linux machine, using SQLite where a database was needed). They model mechanisms, not "
        "specific products, and every assumption is stated in the code or text. Every chapter opens with a \"Read first\" line "
        "and ends with real-life exercises and their answers. Books 3, 4 and 5 explain servers, databases and distributed "
        "systems in depth; this book uses them as building blocks and refers to them instead of repeating them.")
FOOTER = "System Design Under the Hood · Book 12 of the Under the Hood series · December 2026."
LABELS = {
    "estimate": "Real output · Python arithmetic, estimates for a photo-sharing service",
    "availability": "Real output · Python arithmetic of availability",
    "lbsim": "Real output · discrete-event simulation of load-balancing policies",
    "chash": "Real output · consistent hashing implemented in Python, 200,000 keys",
    "cachesim": "Real output · cache eviction policies simulated on 400,000 Zipf-distributed requests",
    "quorum": "Real output · Monte Carlo simulation of quorum reads, 20,000 trials per setting",
    "backlog": "Real output · minute-by-minute queue simulation over one day",
    "ratelimit": "Real output · four rate-limiting algorithms implemented and run on the same traffic",
    "retrystorm": "Real output · second-by-second simulation of retries during and after an outage",
    "idgen": "Real output · collision arithmetic, a measured collision count and Snowflake IDs in Python",
    "fanout": "Real output · 1,000,000 simulated users with heavy-tailed follower counts",
    "geohash": "Real output · geohash encoding in Python, 20,000 simulated drivers",
    "ledger": "Real output · double-entry ledger in SQLite with 8 concurrent threads",
    "oversell": "Real output · 2,000 concurrent buyers against SQLite",
    "crdt": "Real output · CRDTs in Python merged in all 6 orders",
    "sketches": "Real output · Bloom filter, HyperLogLog and Count-Min sketch implemented in Python",
}
