"""A double-entry ledger with idempotency keys: retries, concurrent transfers and a reconciliation check."""
import sqlite3, threading, random, uuid
db = sqlite3.connect(":memory:", check_same_thread=False, isolation_level=None); lock = threading.Lock()
db.executescript("""
CREATE TABLE account(id TEXT PRIMARY KEY, balance INTEGER NOT NULL CHECK (balance >= 0));
CREATE TABLE entry(txn TEXT, account TEXT, amount INTEGER);          -- amount in cents; +credit / -debit
CREATE TABLE txn(id TEXT PRIMARY KEY, idem_key TEXT UNIQUE, status TEXT);
""")
for a, b in (("alice", 100_00), ("bob", 50_00), ("shop", 0)): db.execute("INSERT INTO account VALUES (?,?)", (a, b))
def transfer(src, dst, cents, idem):
    with lock:                                       # SQLite: one writer; a real DB uses row locks / SERIALIZABLE
        db.execute("BEGIN IMMEDIATE")
        try:
            row = db.execute("SELECT id, status FROM txn WHERE idem_key=?", (idem,)).fetchone()
            if row: db.execute("COMMIT"); return "duplicate: returned original result " + row[1]
            bal = db.execute("SELECT balance FROM account WHERE id=?", (src,)).fetchone()[0]
            tid = str(uuid.uuid4())
            if bal < cents:
                db.execute("INSERT INTO txn VALUES (?,?,?)", (tid, idem, "rejected")); db.execute("COMMIT"); return "rejected"
            db.execute("UPDATE account SET balance=balance-? WHERE id=?", (cents, src))
            db.execute("UPDATE account SET balance=balance+? WHERE id=?", (cents, dst))
            db.executemany("INSERT INTO entry VALUES (?,?,?)", [(tid, src, -cents), (tid, dst, cents)])
            db.execute("INSERT INTO txn VALUES (?,?,?)", (tid, idem, "ok")); db.execute("COMMIT"); return "ok"
        except Exception:
            db.execute("ROLLBACK"); raise
print("1. Client retries the same payment 3 times (network timeout):")
for i in range(3): print(f"   attempt {i+1}: {transfer('alice', 'shop', 30_00, 'order-123')}")
print("2. 200 concurrent transfers from bob (50.00) of 1.00 each, from 8 threads:")
res = []
def worker(k):
    for j in range(25): res.append(transfer("bob", "shop", 1_00, f"bob-{k}-{j}"))
ts = [threading.Thread(target=worker, args=(k,)) for k in range(8)]; [t.start() for t in ts]; [t.join() for t in ts]
print(f"   ok {res.count('ok')}, rejected {res.count('rejected')}; bob's balance "
      f"{db.execute('SELECT balance FROM account WHERE id=\"bob\"').fetchone()[0]/100:.2f}")
print("3. Reconciliation:")
s_entries = db.execute("SELECT SUM(amount) FROM entry").fetchone()[0]
per = db.execute("SELECT txn, SUM(amount) FROM entry GROUP BY txn HAVING SUM(amount) != 0").fetchall()
bal = dict(db.execute("SELECT id, balance FROM account"))
calc = {a: {"alice": 100_00, "bob": 50_00, "shop": 0}[a] + (db.execute("SELECT COALESCE(SUM(amount),0) FROM entry WHERE account=?", (a,)).fetchone()[0]) for a in bal}
print(f"   sum of all entries = {s_entries} (must be 0); unbalanced transactions: {len(per)}")
print(f"   balances match opening + entries for every account: {all(bal[a] == calc[a] for a in bal)}")
print("   balances:", {a: f"{v/100:.2f}" for a, v in bal.items()})
