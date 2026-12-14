// Tents tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var S = require('../assets/tents-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), tents = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g, 5000);
    if (sol.count !== 1 || sol.sol.map(function (x) { return x === 1 ? 1 : 0; }).join() !== g.sol.join()) { fail++; console.log('not unique', lv, s, sol.count); }
    tents += g.sol.reduce(function (a, b) { return a + b; }, 0);
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg tents', (tents / 50).toFixed(1));
});
// same seed gives the same board (daily must match on every device)
if (JSON.stringify(S.generate('daily', 900001)) !== JSON.stringify(S.generate('daily', 900001))) { fail++; console.log('not deterministic'); }
// user boards: wrong totals -> 0; ambiguous board -> 2; a 14x14 board solves in time
var e = { n: 4, trees: [0,0,0,0, 0,1,0,0, 0,0,0,0, 0,0,0,0], rows: [1,0,0,0], cols: [0,1,0,0] };
if (S.solve(e).count !== 1) { fail++; console.log('tiny board should be unique'); }
e.rows = [2,0,0,0]; if (S.solve(e).count !== 0) { fail++; console.log('wrong totals solved'); }
var amb = { n: 4, trees: [0,0,0,0, 1,0,0,1, 0,0,0,0, 0,0,0,0], rows: [1,0,1,0], cols: [1,0,0,1] };
if (S.solve(amb).count !== 2) { fail++; console.log('ambiguous board should have 2'); }
var g = S.generate('expert', 3), n = 14, b = { n: n, trees: new Array(n * n).fill(0), rows: new Array(n).fill(0), cols: new Array(n).fill(0) };
for (var i = 0; i < 144; i++) { var r = Math.floor(i / 12), c = i % 12; b.trees[r * n + c] = g.trees[i]; }
for (i = 0; i < 12; i++) { b.rows[i] = g.rows[i]; b.cols[i] = g.cols[i]; }
var t = Date.now(), st = S.solve(b, 8000, 1); console.log('14x14 user board', st.count, Date.now() - t, 'ms');
if (!st.count || !S.check(b, st.sol)) { fail++; console.log('14x14 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS tents');
process.exit(fail ? 1 : 0);
