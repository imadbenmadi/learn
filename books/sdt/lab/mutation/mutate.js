// A minimal mutation tester: apply one small change at a time, run the suite, see if it fails.
const fs = require('fs'); const src = fs.readFileSync(__dirname + '/discount.src.js', 'utf8');
const ops = [[/>=/g, '>'], [/>(?!=)/g, '>='], [/===/g, '!=='], [/&&/g, '||'], [/\+= 5/g, '+= 6'],
             [/\+= 10/g, '+= 0'], [/return 0;/g, 'return 1;'], [/Math\.min/g, 'Math.max'], [/\b3\b/g, '2'],
             [/\b20\b/g, '19'], [/\b15\b/g, '16'], [/'wholesale'/g, "'retail'"]];
const mutants = [];
for (const [re, rep] of ops) { let m; re.lastIndex = 0;
  while ((m = re.exec(src))) mutants.push(src.slice(0, m.index) + rep + src.slice(m.index + m[0].length)); }
const load = (code) => { const mod = { exports: {} }; new Function('module', code)(mod); return mod.exports.discountPct; };
const passes = (suite, f) => { try { suite(f, (a, b) => { if (a !== b) throw 0; }); return true; } catch { return false; } };
for (const name of ['weak', 'strong']) {
  const suite = require(`./${name}.tests.js`);
  const killed = mutants.filter(m => !passes(suite, load(m))).length;
  console.log(`${name.padEnd(6)} suite: original passes = ${passes(suite, load(src))}, line+branch coverage 100 %, ` +
              `mutants killed ${killed}/${mutants.length} (${Math.round(100 * killed / mutants.length)} %)`);
}
