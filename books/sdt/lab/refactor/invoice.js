// Refactored: named concepts, pure functions, rules as data. Same behaviour.
const VAT_RATE = { food: 0.05, default: 0.27 };     // Hungarian reduced and standard VAT
const VIP_DISCOUNT = 0.03;
const LARGE_ORDER = { threshold: 100_000, rebate: 2_000 };

const lineNet = ({ p: unitPrice, q: qty, d: discountPct = 0 }) =>
  unitPrice * qty * (1 - discountPct / 100);

const withVat = (amount, category, vatApplies) =>
  vatApplies ? amount * (1 + (VAT_RATE[category] ?? VAT_RATE.default)) : amount;

function invoiceTotal(order, { vatApplies = false, customer = {} } = {}) {
  let total = order.l.reduce((sum, line) => sum + withVat(lineNet(line), line.c, vatApplies), 0);
  if (customer.vip) total *= 1 - VIP_DISCOUNT;
  if (total > LARGE_ORDER.threshold) total -= LARGE_ORDER.rebate;
  return Math.round(total);
}
// Adapter keeps the old signature for existing callers during migration.
const calc = (o, t, c) => invoiceTotal(o, { vatApplies: t == 1, customer: c || {} });
module.exports = { invoiceTotal, calc };
