// Top 10 of n numbers: full sort O(n log n) vs size-k min-heap O(n log k).
class MinHeap {
  constructor() { this.a = []; }
  get size() { return this.a.length; } peek() { return this.a[0]; }
  push(x) { const a = this.a; a.push(x); let i = a.length - 1;
    while (i > 0) { const p = (i - 1) >> 1; if (a[p] <= a[i]) break; [a[p], a[i]] = [a[i], a[p]]; i = p; } }
  pop() { const a = this.a, top = a[0], last = a.pop();
    if (a.length) { a[0] = last; let i = 0;
      for (;;) { const l = 2 * i + 1, r = l + 1; let m = i;
        if (l < a.length && a[l] < a[m]) m = l; if (r < a.length && a[r] < a[m]) m = r;
        if (m === i) break; [a[m], a[i]] = [a[i], a[m]]; i = m; } }
    return top; }
}
function topKHeap(xs, k) { const h = new MinHeap();
  for (const x of xs) { if (h.size < k) h.push(x); else if (x > h.peek()) { h.pop(); h.push(x); } }
  return h.a.sort((p, q) => q - p); }
const topKSort = (xs, k) => Float64Array.from(xs).sort().reverse().slice(0, k);
let seed = 9; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
console.log('          n   sort all (ms)   heap of 10 (ms)   same result');
for (const n of [100_000, 1_000_000, 10_000_000]) {
  const xs = Float64Array.from({ length: n }, rnd);
  for (let w = 0; w < 2; w++) { topKHeap(xs, 10); topKSort(xs.subarray(0, 1000), 10); }
  let t = process.hrtime.bigint(); const a = topKSort(xs, 10); const ts = Number(process.hrtime.bigint() - t) / 1e6;
  t = process.hrtime.bigint(); const b = topKHeap(xs, 10); const th = Number(process.hrtime.bigint() - t) / 1e6;
  console.log(`${n.toLocaleString('en').padStart(11)} ${ts.toFixed(1).padStart(15)} ${th.toFixed(1).padStart(17)}   ${a.every((v, i) => v === b[i])}`);
}
