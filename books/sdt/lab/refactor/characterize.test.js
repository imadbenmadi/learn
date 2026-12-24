// Characterization tests: record what the legacy code does today, then refactor safely.
const test = require('node:test'); const assert = require('node:assert/strict');
const legacy = require('./invoice_legacy'); const modern = require('./invoice');
let rnd = 42; const r = () => (rnd = (rnd * 1103515245 + 12345) % 2 ** 31) / 2 ** 31;
const cases = Array.from({ length: 2000 }, () => ({
  o: { l: Array.from({ length: 1 + Math.floor(r() * 5) }, () => ({
         p: Math.floor(r() * 50000), q: 1 + Math.floor(r() * 4),
         d: r() < 0.3 ? Math.floor(r() * 30) : undefined, c: r() < 0.4 ? 'food' : 'tools' })) },
  t: r() < 0.5 ? 1 : 0, c: r() < 0.3 ? { vip: true } : undefined }));
test('refactored calc matches legacy on 2,000 recorded cases', () => {
  for (const k of cases) assert.equal(modern.calc(k.o, k.t, k.c), legacy.calc(k.o, k.t, k.c));
});
test('VAT for food is 5 %', () => {
  assert.equal(modern.invoiceTotal({ l: [{ p: 1000, q: 1, c: 'food' }] }, { vatApplies: true }), 1050);
});
test('large orders get a 2,000 rebate', () => {
  assert.equal(modern.invoiceTotal({ l: [{ p: 60000, q: 2, c: 'tools' }] }), 118000);
});
