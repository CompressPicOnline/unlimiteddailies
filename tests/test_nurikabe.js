// Nurikabe tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var S = require('../assets/nurikabe-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), cl = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g, 5000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s, sol.count); }
    cl += g.c.filter(function (x) { return x; }).length;
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg islands', (cl / 50).toFixed(1));
});
if (JSON.stringify(S.generate('daily', 900001)) !== JSON.stringify(S.generate('daily', 900001))) { fail++; console.log('not deterministic'); }
// brute-force cross-check of the solver on small random boards (4x4: 65536 shadings)
function brute(B) { var n = B.n, N = n * n, cnt = 0; for (var m = 0; m < (1 << N); m++) { var sh = []; for (var i = 0; i < N; i++) sh.push(B.c[i] ? 0 : (m >> i) & 1); if (B.c.some(function (x, i) { return x && (m >> i) & 1; })) continue; if (S.check(B, sh)) cnt++; } return Math.min(cnt, 2); }
var seed = 7; function rnd() { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; }
for (var t = 0; t < 120; t++) {
  var n = 4, c = new Array(16).fill(0), k = 1 + Math.floor(rnd() * 4);
  for (var j = 0; j < k; j++) c[Math.floor(rnd() * 16)] = 1 + Math.floor(rnd() * 5);
  var B = { n: n, c: c }, a = S.solve(B, 3000).count, b = brute(B);
  if (a !== b) { fail++; console.log('brute mismatch', JSON.stringify(c), a, b); }
}
// user boards: impossible -> 0; ambiguous -> 2
if (S.solve({ n: 2, c: [4, 0, 0, 1] }).count !== 0) { fail++; console.log('impossible board solved'); }
if (S.solve({ n: 3, c: [0, 0, 0, 0, 2, 0, 0, 0, 0] }).count !== 2) { fail++; console.log('ambiguous board should have 2'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS nurikabe');
process.exit(fail ? 1 : 0);
