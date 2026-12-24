// Fibonacci three ways (calls/steps counted) and edit distance with its DP table.
let calls = 0;
const fibNaive = (n) => (calls++, n < 2 ? n : fibNaive(n - 1) + fibNaive(n - 2));
const memo = new Map(); let memoCalls = 0;
const fibMemo = (n) => { memoCalls++; if (n < 2) return n; if (memo.has(n)) return memo.get(n);
  const v = fibMemo(n - 1) + fibMemo(n - 2); memo.set(n, v); return v; };
const fibTab = (n) => { let a = 0, b = 1; for (let i = 0; i < n; i++) [a, b] = [b, a + b]; return a; };
console.log('  n   naive calls      naive ms   memo calls   loop steps   fib(n)');
for (const n of [10, 20, 30, 35]) {
  calls = 0; memo.clear(); memoCalls = 0;
  const t = process.hrtime.bigint(); const v = fibNaive(n); const ms = Number(process.hrtime.bigint() - t) / 1e6;
  fibMemo(n);
  console.log(`${String(n).padStart(3)} ${calls.toLocaleString('en').padStart(13)} ${ms.toFixed(1).padStart(12)} ${String(memoCalls).padStart(12)} ${String(n).padStart(12)}   ${v.toLocaleString('en')}`);
}
function editDistance(a, b) {
  const d = Array.from({ length: a.length + 1 }, (_, i) => Array(b.length + 1).fill(0).map((_, j) => (i === 0 ? j : j === 0 ? i : 0)));
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
  return d;
}
const [a, b] = ['KOVACS', 'KOVAX']; const d = editDistance(a, b);
console.log(`\nedit distance("${a}", "${b}") = ${d[a.length][b.length]}; DP table (rows: ${a}, cols: ${b}):`);
console.log('        ' + ['ε', ...b].map(c => c.padStart(3)).join(''));
d.forEach((row, i) => console.log('   ' + (i ? a[i - 1] : 'ε').padStart(3) + '  ' + row.map(x => String(x).padStart(3)).join('')));
