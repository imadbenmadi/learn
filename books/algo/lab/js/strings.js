// Naive substring search vs KMP: character comparisons on normal and adversarial text.
function naive(text, pat) { let c = 0, found = -1;
  for (let i = 0; i + pat.length <= text.length && found < 0; i++) { let j = 0;
    while (j < pat.length && (c++, text[i + j] === pat[j])) j++; if (j === pat.length) found = i; }
  return { found, c }; }
function kmp(text, pat) {
  const lps = new Int32Array(pat.length); let c = 0;                    // longest proper prefix that is also a suffix
  for (let i = 1, len = 0; i < pat.length;) { if (pat[i] === pat[len]) lps[i++] = ++len; else if (len) len = lps[len - 1]; else lps[i++] = 0; }
  for (let i = 0, j = 0; i < text.length;) {
    c++; if (text[i] === pat[j]) { i++; j++; if (j === pat.length) return { found: i - j, c }; }
    else if (j) j = lps[j - 1]; else i++; }
  return { found: -1, c }; }
const words = 'invoice order customer payment stock delivery warehouse tax'.split(' ');
let seed = 2; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const normal = Array.from({ length: 200000 }, () => words[Math.floor(rnd() * words.length)]).join(' ') + ' overdue';
const adversarial = 'a'.repeat(1_000_000) + 'b', patA = 'a'.repeat(999) + 'b';
console.log('                         text length   naive comparisons    KMP comparisons');
for (const [name, text, pat] of [['English-like words', normal, 'overdue'], ['aaaa...ab / a{999}b', adversarial, patA]]) {
  const n = naive(text, pat), k = kmp(text, pat); if (n.found !== k.found) throw new Error('mismatch');
  console.log(`   ${name.padEnd(20)} ${text.length.toLocaleString('en').padStart(12)} ${n.c.toLocaleString('en').padStart(19)} ${k.c.toLocaleString('en').padStart(18)}`);
}
