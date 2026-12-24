const test = require('node:test'); const assert = require('node:assert/strict');
const order = { id: 'o-81', status: 'SHIPPED', lines: [{ sku: 'A1', qty: 2 }, { sku: 'B7', qty: 1 }] };
test('bad: boolean assertion hides the difference', () => {
  assert.ok(order.status === 'DELIVERED');
});
test('good: compares values and shows a diff', () => {
  assert.deepEqual(order, { id: 'o-81', status: 'DELIVERED', lines: [{ sku: 'A1', qty: 2 }, { sku: 'B7', qty: 1 }] });
});
