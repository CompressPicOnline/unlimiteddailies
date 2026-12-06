// Calcudoku tests: every generated board is uniquely solvable and its stored solution meets every cage; solver handles user boards.
var K = require('../assets/calcudoku-core.js'), fail = 0, maxMs = 0;
Object.keys(K.LEVELS).forEach(function (lv) {
  var t0 = Date.now();
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = K.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== K.LEVELS[lv].n || !K.check(g.n, g.cages, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var own = K.owner(g.n, g.cages); if (own.indexOf(-1) >= 0) { fail++; console.log('cell without cage', lv, s); }
    var sol = K.solve(g.n, g.cages, 5000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s); }
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms');
});
// 2×2 board with two answers, and an impossible one
var two = K.solve(2, [{ cells: [0, 1], op: '+', t: 3 }, { cells: [2, 3], op: '+', t: 3 }]); if (two.count !== 2) { fail++; console.log('two answers not found'); }
var none = K.solve(2, [{ cells: [0, 1], op: '+', t: 5 }, { cells: [2, 3], op: '+', t: 3 }]); if (none.count !== 0) { fail++; console.log('impossible board solved'); }
// 9×9 user board built from a generated-style grid with a fixed layout (solver page allows up to 9×9)
var n = 9, grid = [], cages = [];
for (var i = 0; i < n; i++) for (var j = 0; j < n; j++) grid.push((i * 3 + Math.floor(i / 3) + j) % n + 1);
for (i = 0; i < n; i++) for (j = 0; j < n; j += 2) {
  var cells = j + 1 < n ? [i * n + j, i * n + j + 1] : [i * n + j], v = cells.map(function (c) { return grid[c]; });
  cages.push(cells.length === 1 ? { cells: cells, op: '=', t: v[0] } : { cells: cells, op: (i + j) % 2 ? '×' : '+', t: (i + j) % 2 ? v[0] * v[1] : v[0] + v[1] });
}
var t = Date.now(), st = K.solve(n, cages, 8000, 1); console.log('9x9 stress count', st.count, 'ms', Date.now() - t, 'timedOut', st.timedOut);
if (!st.count || !K.check(n, cages, st.sol)) { fail++; console.log('9x9 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS calcudoku');
process.exit(fail ? 1 : 0);
