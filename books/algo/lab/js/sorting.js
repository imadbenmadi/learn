// Sorting algorithms on 3 input shapes; comparisons counted and time measured.
let cmp = 0; const less = (a, b) => (cmp++, a < b);
function insertion(a) { for (let i = 1; i < a.length; i++) { const x = a[i]; let j = i - 1; while (j >= 0 && less(x, a[j])) { a[j + 1] = a[j]; j--; } a[j + 1] = x; } }
function mergeSort(a, tmp = new Array(a.length), lo = 0, hi = a.length) {
  if (hi - lo < 2) return; const mid = (lo + hi) >> 1;
  mergeSort(a, tmp, lo, mid); mergeSort(a, tmp, mid, hi);
  let i = lo, j = mid, k = lo;
  while (i < mid && j < hi) tmp[k++] = less(a[j], a[i]) ? a[j++] : a[i++];
  while (i < mid) tmp[k++] = a[i++]; while (j < hi) tmp[k++] = a[j++];
  for (k = lo; k < hi; k++) a[k] = tmp[k];
}
function quickFirst(a, lo = 0, hi = a.length - 1) {          // naive pivot: first element
  while (lo < hi) { const p = a[lo]; let i = lo + 1;
    for (let j = lo + 1; j <= hi; j++) if (less(a[j], p)) { [a[i], a[j]] = [a[j], a[i]]; i++; }
    [a[lo], a[i - 1]] = [a[i - 1], a[lo]];
    if (i - 1 - lo < hi - i + 1) { quickFirst(a, lo, i - 2); lo = i; } else { quickFirst(a, i, hi); hi = i - 2; } }
}
function quickRandom(a, lo = 0, hi = a.length - 1) {         // random pivot
  while (lo < hi) { const r = lo + Math.floor(rnd() * (hi - lo + 1)); [a[lo], a[r]] = [a[r], a[lo]];
    const p = a[lo]; let i = lo + 1;
    for (let j = lo + 1; j <= hi; j++) if (less(a[j], p)) { [a[i], a[j]] = [a[j], a[i]]; i++; }
    [a[lo], a[i - 1]] = [a[i - 1], a[lo]];
    if (i - 1 - lo < hi - i + 1) { quickRandom(a, lo, i - 2); lo = i; } else { quickRandom(a, i, hi); hi = i - 2; } }
}
const builtin = (a) => a.sort((x, y) => (cmp++, x - y));     // V8: TimSort
let seed = 3; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const n = 20000;
const inputs = { random: Array.from({ length: n }, () => Math.floor(rnd() * 1e9)),
                 sorted: Array.from({ length: n }, (_, i) => i), reversed: Array.from({ length: n }, (_, i) => n - i) };
console.log(`n = ${n.toLocaleString('en')}: comparisons (millions) and time`);
console.log('   algorithm               random            sorted            reversed');
for (const [name, f] of [['insertion sort', insertion], ['merge sort', mergeSort], ['quicksort, first pivot', quickFirst],
                         ['quicksort, random pivot', quickRandom], ['Array.prototype.sort', builtin]]) {
  let row = `   ${name.padEnd(24)}`;
  for (const k of ['random', 'sorted', 'reversed']) {
    const a = inputs[k].slice(); cmp = 0; const t = process.hrtime.bigint(); f(a);
    const ms = Number(process.hrtime.bigint() - t) / 1e6;
    for (let i = 1; i < a.length; i++) if (a[i - 1] > a[i]) throw new Error(name + ' failed');
    row += `${(cmp / 1e6).toFixed(2).padStart(7)} ${ms.toFixed(0).padStart(5)} ms`;
  }
  console.log(row);
}
