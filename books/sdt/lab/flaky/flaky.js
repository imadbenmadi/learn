// A cache with TTL, and two ways to test expiry: real time (flaky) vs injected clock (deterministic).
class TtlCache {
  constructor(ttlMs, now = Date.now) { Object.assign(this, { ttlMs, now, m: new Map() }); }
  set(k, v) { this.m.set(k, { v, at: this.now() }); }
  get(k) { const e = this.m.get(k); return e && this.now() - e.at < this.ttlMs ? e.v : undefined; }
}
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
async function realTimeTest() {                          // waits "a bit less than TTL" and expects a hit
  const c = new TtlCache(30); c.set('k', 1); await sleep(27);
  for (let i = 0; i < 3e5; i++) Math.sqrt(i);            // ordinary work between steps
  return c.get('k') === 1;
}
function fakeClockTest() {
  let t = 0; const c = new TtlCache(30, () => t); c.set('k', 1);
  t = 29; const hit = c.get('k') === 1; t = 30; const miss = c.get('k') === undefined;
  return hit && miss;
}
(async () => {
  let ok = 0; for (let i = 0; i < 200; i++) ok += await realTimeTest();
  console.log(`real timers, sleep(27) vs TTL 30 ms, ${process.env.LOAD || 'idle machine'}:`);
  console.log(`   passed ${ok}/200 runs (${200 - ok} failures)`);
  let ok2 = 0; for (let i = 0; i < 200; i++) ok2 += fakeClockTest();
  if (process.env.LOAD) console.log(`injected fake clock: passed ${ok2}/200 runs, and tests the exact boundary`);
})();
