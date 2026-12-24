// 100 % line coverage, few meaningful checks
module.exports = (discountPct, eq) => {
  eq(discountPct({ blocked: true }), 0);
  eq(discountPct({ yearsAsCustomer: 5, ordersLastYear: 30, unpaidInvoices: 0, segment: 'wholesale' }), 15);
  eq(discountPct({ yearsAsCustomer: 0, ordersLastYear: 0, unpaidInvoices: 0, segment: 'retail' }), 0);
};
