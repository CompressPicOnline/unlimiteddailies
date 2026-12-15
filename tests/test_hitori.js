// Hitori tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var S = require('../assets/hitori-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), sh = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g, 5000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s, sol.count); }
    sh += g.sol.reduce(function (a, b) { return a + b; }, 0);
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg shaded', (sh / 50).toFixed(1));
});
if (JSON.stringify(S.generate('daily', 900001)) !== JSON.stringify(S.generate('daily', 900001))) { fail++; console.log('not deterministic'); }
// user boards: impossible -> 0; ambiguous -> 2; 12x12 in time
if (S.solve({ n: 2, g: [1, 1, 1, 1] }).count !== 0) { fail++; console.log('impossible board solved'); }
if (S.solve({ n: 3, g: [1, 2, 1, 2, 3, 2, 3, 1, 3] }).count !== 2) { fail++; console.log('ambiguous board should have 2'); }
var r = 0, n = 12, b = { n: n, g: [] }; for (var i = 0; i < n * n; i++) b.g.push(((Math.floor(i / n) * 5 + i % n) % n) + 1);
var t = Date.now(), st = S.solve(b, 8000, 1); console.log('12x12 latin board', st.count, Date.now() - t, 'ms');
if (st.count !== 1 || !S.check(b, st.sol)) { fail++; console.log('12x12 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS hitori');
process.exit(fail ? 1 : 0);
