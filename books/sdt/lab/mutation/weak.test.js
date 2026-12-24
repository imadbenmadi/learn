const test = require('node:test'); const assert = require('node:assert/strict');
const { discountPct } = require('./discount');
test('weak suite', () => require('./weak.tests.js')(discountPct, assert.equal));
