// Sumplete-style tests: every generated board is uniquely solvable and its stored answer matches the targets; solver handles user boards.
var S = require('../assets/sumplete-core.js'), fail = 0, maxMs = 0;
function inv(keep) { return keep.map(function (r) { return r.map(function (k) { return !k; }); }); }
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now();
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.grid.length !== S.LEVELS[lv].n || !S.check(g.grid, g.rows, g.cols, inv(g.keep))) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g.grid, g.rows, g.cols, 3000);
    if (sol.count !== 1 || JSON.stringify(sol.keep) !== JSON.stringify(g.keep)) { fail++; console.log('not unique', lv, s); }
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms');
});
// known board with two answers, and an impossible one
var two = S.solve([[1, 1], [1, 1]], [1, 1], [1, 1], 1000); if (two.count !== 2) { fail++; console.log('two answers not found'); }
var none = S.solve([[2, 3], [4, 5]], [1, 9], [6, 8], 1000); if (none.count !== 0) { fail++; console.log('impossible board solved'); }
// 8×8 stress (solver page allows 8×8)
var big = S.generate('expert', 7), t = Date.now(), g8 = [], r8 = [], c8 = [];
for (var i = 0; i < 8; i++) { g8.push([]); for (var j = 0; j < 8; j++) g8[i].push(1 + ((i * 7 + j * 5) % 9)); }
for (i = 0; i < 8; i++) { r8.push(0); c8.push(0); }
for (i = 0; i < 8; i++) for (j = 0; j < 8; j++) if ((i + j) % 3) { r8[i] += g8[i][j]; c8[j] += g8[i][j]; }
var st = S.solve(g8, r8, c8, 5000); console.log('8x8 stress count', st.count, 'ms', Date.now() - t, 'timedOut', st.timedOut);
if (!st.count || !S.check(g8, r8, c8, inv(st.keep))) { fail++; console.log('8x8 failed'); }
console.log('max generate ms', maxMs, big ? '' : 'expert gen failed');
console.log(fail ? 'FAIL ' + fail : 'ALL PASS sumplete');
process.exit(fail ? 1 : 0);
