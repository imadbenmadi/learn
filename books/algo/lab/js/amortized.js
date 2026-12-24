// A dynamic array that doubles its capacity: count element copies per append.
class DynArray {
  constructor() { this.cap = 1; this.len = 0; this.data = new Array(1); this.copies = 0; this.resizes = 0; }
  push(x) {
    if (this.len === this.cap) {                       // full: allocate 2x and copy everything
      const bigger = new Array(this.cap * 2);
      for (let i = 0; i < this.len; i++) bigger[i] = this.data[i];
      this.copies += this.len; this.resizes++; this.cap *= 2; this.data = bigger;
    }
    this.data[this.len++] = x;
  }
}
console.log('       n   resizes      copies   copies per push   worst single push');
for (const n of [1_000, 1_000_000, 10_000_000]) {
  const a = new DynArray(); let worst = 0;
  for (let i = 0; i < n; i++) { const before = a.copies; a.push(i); worst = Math.max(worst, a.copies - before); }
  console.log(`${n.toLocaleString('en').padStart(10)} ${String(a.resizes).padStart(8)} ${a.copies.toLocaleString('en').padStart(12)}` +
              `   ${(a.copies / n).toFixed(3).padStart(14)}   ${worst.toLocaleString('en').padStart(16)} copies`);
}
const grow = (factor) => { let cap = 1, len = 0, copies = 0; for (let i = 0; i < 1e6; i++) { if (len === cap) { copies += len; cap = Math.ceil(cap * factor); } len++; } return copies / 1e6; };
console.log(`growth factor 1.5: ${grow(1.5).toFixed(2)} copies per push; factor 2: ${grow(2).toFixed(2)}; ` +
            `+1000 fixed: ${(() => { let cap = 1000, copies = 0; for (let len = 0; len < 1e6; len++) if (len === cap) { copies += len; cap += 1000; } return copies / 1e6; })().toFixed(1)}`);
