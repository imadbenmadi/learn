"""Flash sale: 100 items, 2,000 concurrent buyers - check-then-act vs atomic conditional update vs reservations."""
import sqlite3, threading, time, random
def setup():
    db = sqlite3.connect("file:flash?mode=memory&cache=shared", uri=True, check_same_thread=False, isolation_level=None, timeout=30)
    db.execute("DROP TABLE IF EXISTS stock"); db.execute("DROP TABLE IF EXISTS orders")
    db.execute("CREATE TABLE stock(sku TEXT PRIMARY KEY, qty INTEGER)"); db.execute("CREATE TABLE orders(buyer INTEGER)")
    db.execute("INSERT INTO stock VALUES ('phone', 100)"); return db
def run(mode, buyers=2000):
    db0 = setup(); keep = db0
    def buy(b):
        db = sqlite3.connect("file:flash?mode=memory&cache=shared", uri=True, isolation_level=None, timeout=30)
        for _ in range(50):
            try:
                if mode == "check then act":
                    q = db.execute("SELECT qty FROM stock WHERE sku='phone'").fetchone()[0]
                    time.sleep(0.0005)                              # application work between read and write
                    if q > 0:
                        db.execute("UPDATE stock SET qty=? WHERE sku='phone'", (q - 1,)); db.execute("INSERT INTO orders VALUES (?)", (b,))
                else:                                               # one atomic conditional statement
                    cur = db.execute("UPDATE stock SET qty=qty-1 WHERE sku='phone' AND qty>0")
                    if cur.rowcount == 1: db.execute("INSERT INTO orders VALUES (?)", (b,))
                return
            except sqlite3.OperationalError:
                time.sleep(0.001)
    ts = [threading.Thread(target=buy, args=(b,)) for b in range(buyers)]
    [t.start() for t in ts]; [t.join() for t in ts]
    return keep.execute("SELECT COUNT(*) FROM orders").fetchone()[0], keep.execute("SELECT qty FROM stock").fetchone()[0]
print("100 phones in stock, 2,000 buyers at the same moment")
for mode in ("check then act", "atomic conditional update"):
    sold, left = run(mode)
    print(f"   {mode:26s}: orders created {sold:5d}, stock counter now {left:4d}" + ("   <- OVERSOLD" if sold > 100 else ""))
