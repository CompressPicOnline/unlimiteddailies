// Kakuro tests: every generated board is uniquely solvable and its stored solution meets every run; solver handles user boards.
var K = require('../assets/kakuro-core.js'), fail = 0, maxMs = 0;
Object.keys(K.LEVELS).forEach(function (lv) {
  var t0 = Date.now();
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = K.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== K.LEVELS[lv].n || !K.check(g.runs, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    if (g.runs.some(function (rn) { return rn.cells.length < 2 || rn.cells.length > 9 || rn.clue < 0 || g.w[rn.clue]; })) { fail++; console.log('bad run', lv, s); }
    for (var i = 0; i < g.n * g.n; i++) if (g.w[i] && !g.sol[i]) { fail++; console.log('empty white', lv, s); break; }
    var sol = K.solve(g.n * g.n, g.runs, 8000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s); }
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms');
});
// 2×2 open block, rows 6/6 and columns 5/7, has two answers (1,5/4,2 and 4,2/1,5) – check count >1 and impossible board
var two = K.solve(9, [{ cells: [4, 5], t: 6 }, { cells: [7, 8], t: 6 }, { cells: [4, 7], t: 5 }, { cells: [5, 8], t: 7 }]);
if (two.count !== 2) { fail++; console.log('two answers not found', two.count); }
var none = K.solve(9, [{ cells: [4, 5], t: 2 }, { cells: [7, 8], t: 6 }, { cells: [4, 7], t: 4 }, { cells: [5, 8], t: 6 }]);
if (none.count !== 0) { fail++; console.log('impossible board solved'); }
// user board from runsOf (no stored answer)
var g = K.generate('expert', 999), runs = K.runsOf(g.n, g.w), cl = {};
g.runs.forEach(function (rn) { cl[rn.clue + rn.dir] = rn.t; });
runs.forEach(function (rn) { rn.t = cl[rn.clue + rn.dir]; });
var t = Date.now(), st = K.solve(g.n * g.n, runs, 8000);
console.log('expert user solve count', st.count, 'ms', Date.now() - t);
if (st.count !== 1 || !K.check(runs, st.sol)) { fail++; console.log('user solve failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS kakuro');
process.exit(fail ? 1 : 0);
