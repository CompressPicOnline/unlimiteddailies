// Masyu tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var S = require('../assets/masyu-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), cl = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g, 200000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s, sol.count); }
    cl += g.c.filter(function (x) { return x; }).length;
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg pearls', (cl / 50).toFixed(1));
});
if (JSON.stringify(S.generate('daily', 900001)) !== JSON.stringify(S.generate('daily', 900001))) { fail++; console.log('not deterministic'); }
// brute-force cross-check on tiny 3x3 boards: enumerate all edge sets (12 edges)
var seed = 11; function rnd() { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; }
for (var t = 0; t < 200; t++) {
  var n = 3, c = new Array(9).fill(0), k = Math.floor(rnd() * 4);
  for (var j = 0; j < k; j++) c[Math.floor(rnd() * 9)] = 1 + Math.floor(rnd() * 2);
  var B = { n: n, c: c }, G = S.geo(3), cnt = 0;
  for (var m = 0; m < (1 << G.E); m++) { var e = []; for (var q = 0; q < G.E; q++) e.push((m >> q) & 1); if (S.check(B, e)) cnt++; }
  var a = S.solve(B, 100000).count;
  if (a !== Math.min(cnt, 2)) { fail++; console.log('brute mismatch', JSON.stringify(c), a, cnt); }
}
if (S.solve({ n: 3, c: [0, 0, 0, 0, 2, 0, 0, 0, 0] }).count !== 0) { fail++; console.log('impossible board solved'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS masyu');
process.exit(fail ? 1 : 0);
