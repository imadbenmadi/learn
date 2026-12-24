let depth = 0; const down = () => { depth++; down(); };
try { down(); } catch (e) { console.log(`Node.js 22 (V8), default stack: ${e.constructor.name} at depth ${depth.toLocaleString('en')}`); }
const sumRec = (n) => (n === 0 ? 0 : n + sumRec(n - 1));
try { sumRec(1_000_000); } catch (e) { console.log(`   sumRec(1,000,000): ${e.constructor.name}: ${e.message}`); }
let s = 0; for (let i = 1; i <= 1_000_000; i++) s += i; console.log(`   loop sum(1,000,000) = ${s.toLocaleString('en')}`);
