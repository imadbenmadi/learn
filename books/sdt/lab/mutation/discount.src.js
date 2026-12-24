function discountPct(c) {
  if (c.blocked) return 0;
  let pct = 0;
  if (c.yearsAsCustomer >= 3) pct += 5;
  if (c.ordersLastYear > 20 && c.unpaidInvoices === 0) pct += 5;
  if (c.segment === 'wholesale') pct += 10;
  return Math.min(pct, 15);
}
module.exports = { discountPct };
