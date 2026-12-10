// Futoshiki tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var F = require('../assets/futoshiki-core.js'), fail = 0, maxMs = 0;
Object.keys(F.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), giv = 0, sg = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = F.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== F.LEVELS[lv].n || !F.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = F.solve(g, 5000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s); }
    giv += g.giv.filter(Boolean).length; sg += F.pairs(g).length;
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg givens', (giv / 50).toFixed(1), 'avg signs', (sg / 50).toFixed(1));
});
// empty 4x4 has many answers; contradictory board has none
var e = { n: 4, giv: new Array(16).fill(0), h: new Array(12).fill(0), v: new Array(12).fill(0) };
if (F.solve(e).count !== 2) { fail++; console.log('empty board should have many'); }
var bad = JSON.parse(JSON.stringify(e)); bad.giv[0] = 4; bad.h[0] = 1; // 4 < x impossible
if (F.solve(bad).count !== 0) { fail++; console.log('impossible board solved'); }
// 9x9 user board: a few givens + many signs from a Latin square
var n = 9, g = [], b = { n: n, giv: [], h: [], v: [] }, r, c;
for (r = 0; r < n; r++) for (c = 0; c < n; c++) g.push((r * 3 + Math.floor(r / 3) + c) % n + 1);
for (r = 0; r < n * n; r++) b.giv.push(r % 7 === 0 ? g[r] : 0);
for (r = 0; r < n; r++) for (c = 0; c < n - 1; c++) b.h.push((r + c) % 2 ? (g[r * n + c] < g[r * n + c + 1] ? 1 : 2) : 0);
for (r = 0; r < n - 1; r++) for (c = 0; c < n; c++) b.v.push((r + c) % 3 ? (g[r * n + c] < g[(r + 1) * n + c] ? 1 : 2) : 0);
var t = Date.now(), st = F.solve(b, 8000, 1); console.log('9x9 stress', st.count, Date.now() - t, 'ms timedOut', st.timedOut);
if (!st.count || !F.check(b, st.sol)) { fail++; console.log('9x9 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS futoshiki');
process.exit(fail ? 1 : 0);
