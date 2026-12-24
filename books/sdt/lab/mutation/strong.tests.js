// boundaries and each rule in isolation
module.exports = (d, eq) => {
  const base = { yearsAsCustomer: 0, ordersLastYear: 0, unpaidInvoices: 0, segment: 'retail' };
  eq(d({ ...base, blocked: true, segment: 'wholesale' }), 0);
  eq(d({ ...base, yearsAsCustomer: 2 }), 0); eq(d({ ...base, yearsAsCustomer: 3 }), 5);
  eq(d({ ...base, ordersLastYear: 20 }), 0); eq(d({ ...base, ordersLastYear: 21 }), 5);
  eq(d({ ...base, ordersLastYear: 21, unpaidInvoices: 1 }), 0);
  eq(d({ ...base, segment: 'wholesale' }), 10);
  eq(d({ ...base, yearsAsCustomer: 3, segment: 'wholesale' }), 15);
  eq(d({ ...base, yearsAsCustomer: 3, ordersLastYear: 21, segment: 'wholesale' }), 15);
  eq(d({ ...base, yearsAsCustomer: 3, ordersLastYear: 21 }), 10);
};
