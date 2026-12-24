// Legacy invoice total: one function, magic numbers, flags, mixed concerns.
function calc(o, t, c) {
  let s = 0;
  for (let i = 0; i < o.l.length; i++) {
    let x = o.l[i];
    let p = x.p * x.q;
    if (x.d) p = p - p * x.d / 100;
    if (t == 1 && x.c == 'food') p = p * 1.05; else if (t == 1) p = p * 1.27;
    s += p;
  }
  if (c && c.vip) s = s * 0.97;
  if (s > 100000) s = s - 2000;
  return Math.round(s);
}
module.exports = { calc };
