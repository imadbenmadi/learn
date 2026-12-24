// Linear vs binary search: comparisons to find 1,000 random targets in sorted arrays.
let seed = 5; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
function linear(a, x) { let c = 0; for (let i = 0; i < a.length; i++) { c++; if (a[i] === x) return c; } return c; }
function binary(a, x) { let lo = 0, hi = a.length - 1, c = 0;
  while (lo <= hi) { const mid = (lo + hi) >>> 1; c++; if (a[mid] === x) return c; if (a[mid] < x) lo = mid + 1; else hi = mid - 1; }
  return c; }
console.log('          n   linear: avg comparisons   binary: avg   max   log2(n)');
for (const n of [1_000, 1_000_000, 100_000_000]) {
  const a = n <= 1e6 ? Int32Array.from({ length: n }, (_, i) => 2 * i) : null;
  let L = 0, B = 0, Bmax = 0;
  for (let k = 0; k < 1000; k++) { const x = 2 * Math.floor(rnd() * n);
    if (a) { L += linear(a, x); const b = binary(a, x); B += b; Bmax = Math.max(Bmax, b); }
    else { const view = { length: n }; let lo = 0, hi = n - 1, c = 0;           // virtual array a[i] = 2i
      while (lo <= hi) { const mid = Math.floor((lo + hi) / 2); c++; if (2 * mid === x) break; if (2 * mid < x) lo = mid + 1; else hi = mid - 1; }
      B += c; Bmax = Math.max(Bmax, c); L += (x / 2) + 1; } }
  console.log(`${n.toLocaleString('en').padStart(11)} ${(L / 1000).toLocaleString('en', { maximumFractionDigits: 0 }).padStart(24)}` +
              `   ${(B / 1000).toFixed(1).padStart(11)} ${String(Bmax).padStart(5)} ${Math.log2(n).toFixed(1).padStart(9)}`);
}
