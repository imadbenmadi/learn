// Travelling salesman: exact brute force (n-1)! tours vs nearest-neighbour + 2-opt heuristic.
let seed = 13; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const pts = Array.from({ length: 13 }, () => [rnd() * 100, rnd() * 100]);
const dist = (a, b) => Math.hypot(pts[a][0] - pts[b][0], pts[a][1] - pts[b][1]);
const tourLen = (t) => t.reduce((s, v, i) => s + dist(v, t[(i + 1) % t.length]), 0);
function brute(n) { const rest = Array.from({ length: n - 1 }, (_, i) => i + 1); let best = Infinity, count = 0;
  const permute = (k) => { if (k === rest.length) { count++; best = Math.min(best, tourLen([0, ...rest])); return; }
    for (let i = k; i < rest.length; i++) { [rest[k], rest[i]] = [rest[i], rest[k]]; permute(k + 1); [rest[k], rest[i]] = [rest[i], rest[k]]; } };
  permute(0); return { best, count }; }
function heuristic(n) { const left = new Set(Array.from({ length: n - 1 }, (_, i) => i + 1)), t = [0];
  while (left.size) { const last = t[t.length - 1]; let nb = -1;
    for (const v of left) if (nb < 0 || dist(last, v) < dist(last, nb)) nb = v; t.push(nb); left.delete(nb); }
  for (let improved = true; improved;) { improved = false;                          // 2-opt: uncross edges
    for (let i = 1; i < n - 1; i++) for (let j = i + 1; j < n; j++) {
      const c = [...t.slice(0, i), ...t.slice(i, j + 1).reverse(), ...t.slice(j + 1)];
      if (tourLen(c) < tourLen(t) - 1e-9) { t.splice(0, n, ...c); improved = true; } } }
  return tourLen(t); }
let lastRate = 0;
console.log('  n   tours checked    exact length   time      heuristic length   gap    time');
for (const n of [8, 10, 11, 12]) {
  let t0 = process.hrtime.bigint(); const b = brute(n); const tb = Number(process.hrtime.bigint() - t0) / 1e6;
  lastRate = b.count / (tb / 1000);
  t0 = process.hrtime.bigint(); const h = heuristic(n); const th = Number(process.hrtime.bigint() - t0) / 1e6;
  console.log(`${String(n).padStart(3)} ${b.count.toLocaleString('en').padStart(15)} ${b.best.toFixed(1).padStart(14)} ${(tb / 1000).toFixed(2).padStart(6)} s` +
    ` ${h.toFixed(1).padStart(18)} ${(100 * (h / b.best - 1)).toFixed(1).padStart(5)} % ${th.toFixed(1).padStart(5)} ms`);
}
const rate = lastRate;                    // tours per second measured at n = 12
console.log('extrapolated brute force at the same speed:');
for (const n of [15, 20, 25]) { let f = 1; for (let i = 2; i < n; i++) f *= i;
  const s = f / rate; const txt = s < 86400 ? `${(s / 3600).toFixed(1)} hours` : s < 3.15e7 * 1e3 ? `${(s / 3.15e7).toFixed(0)} years` : `${(s / 3.15e7).toExponential(1)} years`;
  console.log(`${String(n).padStart(5)} cities: ${f.toExponential(2)} tours, about ${txt}`); }
