// Slitherlink tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var S = require('../assets/slitherlink-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), clues = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g, 5000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s, sol.count); }
    clues += g.cells.filter(function (x) { return x >= 0; }).length;
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg clues', (clues / 50).toFixed(1));
});
// user boards: empty 4x4 has many answers; impossible board has none; 12x12 board from an expert grid solves in time
if (S.solve({ n: 4, cells: new Array(16).fill(-1) }).count !== 2) { fail++; console.log('empty board should have many'); }
var bad = { n: 3, cells: [-1, -1, -1, -1, 0, -1, -1, -1, -1] }; bad.cells = [3, 3, 3, 3, 3, 3, 3, 3, 3];
if (S.solve(bad).count !== 0) { fail++; console.log('impossible board solved'); }
var big = S.generate('expert', 7), b12 = { n: 12, cells: new Array(144).fill(-1) };
for (var i = 0; i < 100; i++) b12.cells[(Math.floor(i / 10) + 1) * 12 + i % 10 + 1] = big.cells[i];
var t = Date.now(), st = S.solve(b12, 8000, 1); console.log('12x12 user board', st.count, Date.now() - t, 'ms timedOut', st.timedOut);
if (!st.count || !S.check(b12, st.sol)) { fail++; console.log('12x12 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS slitherlink');
process.exit(fail ? 1 : 0);
