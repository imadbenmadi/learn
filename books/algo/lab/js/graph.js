// Shortest paths on a 300 x 300 grid "city": BFS (unweighted) vs Dijkstra (travel times) vs A*.
const N = 300; let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const blocked = new Uint8Array(N * N), cost = new Float64Array(N * N);
for (let i = 0; i < N * N; i++) { blocked[i] = rnd() < 0.2 ? 1 : 0; cost[i] = 1 + Math.floor(rnd() * 9); } // minutes to enter
blocked[0] = blocked[N * N - 1] = 0;
const nbrs = (v) => { const r = Math.floor(v / N), c = v % N, out = [];
  if (r > 0) out.push(v - N); if (r < N - 1) out.push(v + N); if (c > 0) out.push(v - 1); if (c < N - 1) out.push(v + 1);
  return out.filter(u => !blocked[u]); };
class Heap { constructor() { this.a = []; } get size() { return this.a.length; }
  push(p, v) { const a = this.a; a.push([p, v]); let i = a.length - 1;
    while (i) { const q = (i - 1) >> 1; if (a[q][0] <= a[i][0]) break; [a[q], a[i]] = [a[i], a[q]]; i = q; } }
  pop() { const a = this.a, t = a[0], l = a.pop(); if (a.length) { a[0] = l; let i = 0;
    for (;;) { const x = 2 * i + 1, y = x + 1; let m = i; if (x < a.length && a[x][0] < a[m][0]) m = x;
      if (y < a.length && a[y][0] < a[m][0]) m = y; if (m === i) break; [a[m], a[i]] = [a[i], a[m]]; i = m; } } return t; } }
function bfs(s, t) { const d = new Int32Array(N * N).fill(-1); d[s] = 0; const q = [s]; let head = 0, visited = 0;
  while (head < q.length) { const v = q[head++]; visited++; if (v === t) break;
    for (const u of nbrs(v)) if (d[u] < 0) { d[u] = d[v] + 1; q.push(u); } }
  return { steps: d[t], visited }; }
function dijkstra(s, t, h = () => 0) { const d = new Float64Array(N * N).fill(Infinity); d[s] = 0;
  const pq = new Heap(); pq.push(h(s), s); let visited = 0; const done = new Uint8Array(N * N);
  while (pq.size) { const [, v] = pq.pop(); if (done[v]) continue; done[v] = 1; visited++; if (v === t) break;
    for (const u of nbrs(v)) { const nd = d[v] + cost[u]; if (nd < d[u]) { d[u] = nd; pq.push(nd + h(u), u); } } }
  return { minutes: d[t], visited }; }
const s = 0, t = N * N - 1;
const manhattan = (v) => (Math.abs(Math.floor(v / N) - (N - 1)) + Math.abs((v % N) - (N - 1))) * 1;  // admissible: min cost 1
let t0 = process.hrtime.bigint(); const b = bfs(s, t); const tb = Number(process.hrtime.bigint() - t0) / 1e6;
t0 = process.hrtime.bigint(); const dj = dijkstra(s, t); const td = Number(process.hrtime.bigint() - t0) / 1e6;
t0 = process.hrtime.bigint(); const as = dijkstra(s, t, manhattan); const ta = Number(process.hrtime.bigint() - t0) / 1e6;
console.log(`grid ${N} x ${N}, 20 % blocked, entry cost 1-9 minutes, corner to corner`);
console.log(`   BFS (fewest steps):       ${b.steps} steps, visited ${b.visited.toLocaleString('en')} cells, ${tb.toFixed(1)} ms`);
console.log(`   Dijkstra (least minutes): ${dj.minutes} min, visited ${dj.visited.toLocaleString('en')} cells, ${td.toFixed(1)} ms`);
console.log(`   A* (Manhattan heuristic): ${as.minutes} min, visited ${as.visited.toLocaleString('en')} cells, ${ta.toFixed(1)} ms`);
t0 = process.hrtime.bigint(); const g = dijkstra(s, t, (v) => 5 * manhattan(v)); const tg = Number(process.hrtime.bigint() - t0) / 1e6;
console.log(`   A*, heuristic x 5 (inadmissible): ${g.minutes} min, visited ${g.visited.toLocaleString('en')} cells, ${tg.toFixed(1)} ms`);
