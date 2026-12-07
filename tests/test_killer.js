// Killer Sudoku tests: every generated board is uniquely solvable and its stored solution meets every cage; solver handles user boards.
var K = require('../assets/killer-core.js'), fail = 0, maxMs = 0;
Object.keys(K.LEVELS).forEach(function (lv) {
  var t0 = Date.now();
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = K.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== K.LEVELS[lv].n || !K.check(g.n, g.cages, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var own = K.owner(g.n, g.cages); if (own.indexOf(-1) >= 0) { fail++; console.log('cell without cage', lv, s); }
    var sol = K.solve(g.n, g.cages, 8000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s); }
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms');
});
// 4×4 with two answers (two 8-cages over rows) and an impossible board
var rows = [0, 1, 2, 3].map(function (r) { return { cells: [r * 4, r * 4 + 1, r * 4 + 2, r * 4 + 3], t: 10 }; });
var two = K.solve(4, rows); if (two.count !== 2) { fail++; console.log('two answers not found', two.count); }
var none = K.solve(4, [{ cells: [0, 1], t: 9 }].concat(rows.slice(1))); if (none.count !== 0) { fail++; console.log('impossible board solved'); }
// only the user's cages, no stored answer: solver must find a valid grid quickly
var g = K.generate('expert', 999), t = Date.now(), st = K.solve(9, g.cages, 8000, 2);
console.log('expert solve count', st.count, 'ms', Date.now() - t);
if (st.count !== 1 || !K.check(9, g.cages, st.sol)) { fail++; console.log('expert solve failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS killer');
process.exit(fail ? 1 : 0);
