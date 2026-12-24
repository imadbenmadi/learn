// Split an amount in minor units into n parts for instalments. Buggy version and fixed version.
function splitBuggy(total, n) { const part = Math.round(total / n); return Array(n).fill(part); }
function splitFixed(total, n) {
  const base = Math.floor(total / n), rest = total - base * n;           // first `rest` parts get +1
  return Array.from({ length: n }, (_, i) => base + (i < rest ? 1 : 0));
}
module.exports = { splitBuggy, splitFixed };
