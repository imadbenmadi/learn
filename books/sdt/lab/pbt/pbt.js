// A tiny property-based tester with shrinking, enough to show the idea.
const { splitBuggy, splitFixed } = require('./split');
let seed = 7; const rnd = (lo, hi) => lo + Math.floor(((seed = (seed * 48271) % 2147483647) / 2147483647) * (hi - lo + 1));
const properties = {
  'parts sum to the total': (f, t, n) => f(t, n).reduce((a, b) => a + b, 0) === t,
  'parts differ by at most 1': (f, t, n) => { const p = f(t, n); return Math.max(...p) - Math.min(...p) <= 1; },
};
function shrink(prop, f, t, n) {                                   // try smaller inputs that still fail
  let changed = true;
  while (changed) { changed = false;
    for (const [t2, n2] of [[Math.floor(t / 2), n], [t - 1, n], [t, n - 1], [t, Math.floor(n / 2)]])
      if (t2 >= 0 && n2 >= 1 && !prop(f, t2, n2)) { t = t2; n = n2; changed = true; break; } }
  return [t, n];
}
for (const [name, f] of [['splitBuggy', splitBuggy], ['splitFixed', splitFixed]]) {
  for (const [pname, prop] of Object.entries(properties)) {
    let result = 'passed 1,000 random cases';
    for (let i = 1; i <= 1000; i++) {
      const t = rnd(0, 1_000_000), n = rnd(1, 24);
      if (!prop(f, t, n)) { const [st, sn] = shrink(prop, f, t, n);
        result = `FAILED at case ${i}: (${t}, ${n}) -> shrunk to (${st}, ${sn}) = [${f(st, sn)}]`; break; }
    }
    console.log(`${name.padEnd(11)} ${pname.padEnd(26)}\n   ${result}`);
  }
}
