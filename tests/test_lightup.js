// Light Up tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var S = require('../assets/lightup-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), nums = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g, 5000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s, sol.count); }
    nums += g.cells.filter(function (x) { return x >= 0; }).length;
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg numbers', (nums / 50).toFixed(1));
});
// user boards: empty 5x5 has many answers; impossible board has none; 12x12 random board solves in time
var W = S.W, e = { n: 5, cells: new Array(25).fill(W) };
if (S.solve(e).count !== 2) { fail++; console.log('empty board should have many'); }
var bad = { n: 3, cells: [W, W, W, W, 4, W, W, W, W] }; bad.cells[1] = -1; // 4 with only 3 white neighbours
if (S.solve(bad).count !== 0) { fail++; console.log('impossible board solved'); }
var big = S.generate('expert', 7); var b12 = { n: 12, cells: new Array(144).fill(W) };
for (var i = 0; i < 100; i++) { var r = Math.floor(i / 10), c = i % 10; b12.cells[r * 12 + c] = big.cells[i]; }
var t = Date.now(), st = S.solve(b12, 8000, 1); console.log('12x12 user board', st.count, Date.now() - t, 'ms timedOut', st.timedOut);
if (!st.count || !S.check(b12, st.sol)) { fail++; console.log('12x12 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS lightup');
process.exit(fail ? 1 : 0);
