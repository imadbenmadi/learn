// N+1 queries vs one join vs batched IN, on SQLite (node:sqlite), counting statements and time.
const { DatabaseSync } = require('node:sqlite');
const db = new DatabaseSync(':memory:');
db.exec(`CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT);
         CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INT, total INT);
         CREATE INDEX ix_orders_customer ON orders(customer_id);`);
const ins = db.prepare('INSERT INTO customers VALUES (?, ?)'), ino = db.prepare('INSERT INTO orders VALUES (?, ?, ?)');
db.exec('BEGIN'); for (let c = 1; c <= 2000; c++) { ins.run(c, 'C' + c); for (let k = 0; k < 10; k++) ino.run(c * 10 + k, c, (c * 7 + k) % 900); } db.exec('COMMIT');
let queries = 0, rtt = 0; const sab = new Int32Array(new SharedArrayBuffer(4));
const wire = () => { queries++; if (rtt) Atomics.wait(sab, 0, 0, rtt); };   // simulated network round trip
const q = (sql) => { const st = db.prepare(sql); return { all: (...a) => (wire(), st.all(...a)), get: (...a) => (wire(), st.get(...a)) }; };
function time(label, fn) {
  queries = 0; const t = process.hrtime.bigint(); const r = fn(); const ms = Number(process.hrtime.bigint() - t) / 1e6;
  console.log(`   ${label.padEnd(30)} ${String(queries).padStart(5)} queries ${ms.toFixed(1).padStart(8)} ms  rows ${r}`);
}
const PAGE = 'SELECT id, name FROM customers ORDER BY id LIMIT 500';
for (const r of [0, 0.5]) { rtt = r; console.log(r ? 'with a simulated 0.5 ms network round trip per query:' : 'in-process SQLite, no network:');
time('N+1 (one query per customer)', () => {
  const cs = q(PAGE).all(); const s = q('SELECT SUM(total) t FROM orders WHERE customer_id = ?');
  let n = 0; for (const c of cs) { c.total = s.get(c.id).t; n++; } return n; });
time('single JOIN + GROUP BY', () => q(`SELECT c.id, c.name, SUM(o.total) t FROM customers c
   JOIN orders o ON o.customer_id = c.id WHERE c.id IN (SELECT id FROM customers ORDER BY id LIMIT 500)
   GROUP BY c.id`).all().length);
time('batched IN (2 queries)', () => {
  const cs = q(PAGE).all(); const ids = cs.map(c => c.id).join(',');
  const sums = q(`SELECT customer_id, SUM(total) t FROM orders WHERE customer_id IN (${ids}) GROUP BY customer_id`).all();
  return sums.length; });
}
