const test = require('node:test'); const assert = require('node:assert/strict');
const { TicketDispenser } = require(process.env.IMPL);
test('first ticket of a queue is A-001', () => {
  assert.equal(new TicketDispenser().take('A'), 'A-001');
});
test('numbers increase per queue independently', () => {
  const d = new TicketDispenser(); d.take('A'); d.take('B');
  assert.equal(d.take('A'), 'A-002'); assert.equal(d.take('B'), 'B-002');
});
test('numbering restarts each day', () => {
  let day = '2027-01-12'; const d = new TicketDispenser(() => day);
  d.take('A'); d.take('A'); day = '2027-01-13';
  assert.equal(d.take('A'), 'A-001');
});
