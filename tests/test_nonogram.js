// Nonogram tests: every generated board's stored picture matches its clues and is the only answer; solver handles user boards.
var N = require('../assets/nonogram-core.js'), fail = 0, maxMs = 0;
Object.keys(N.LEVELS).forEach(function (lv) {
  var t0 = Date.now();
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = N.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.sol.length !== N.LEVELS[lv].n || !N.check(g.rows, g.cols, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var r = N.solve(g.rows, g.cols, 5000);
    if (r.count !== 1 || !r.logicOnly || JSON.stringify(r.grid) !== JSON.stringify(g.sol)) { fail++; console.log('not unique', lv, s); }
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms');
});
// daily ids used by the page
for (var d = 1; d <= 30; d++) if (!N.generate('daily', 700000 + d)) { fail++; console.log('daily gen failed', d); }
// two answers (diagonal 2×2), impossible, and a guessing-needed board
var two = N.solve([[1], [1]], [[1], [1]], 1000); if (two.count !== 2 || two.logicOnly) { fail++; console.log('two answers not found'); }
var none = N.solve([[2], [0]], [[1], [0]].map(function (c) { return c[0] ? c : []; }), 1000); if (none.count !== 0) { fail++; console.log('impossible solved'); }
// non-square user board 4 wide × 3 tall
var g = [[1, 1, 0, 1], [0, 1, 1, 1], [1, 0, 0, 1]], cl = N.clues(g), r = N.solve(cl.rows, cl.cols, 2000);
if (!r.count || !N.check(cl.rows, cl.cols, r.grid)) { fail++; console.log('non-square failed'); }
// 25×25 random stress (solver page max)
var big = [], seed = 5;
for (var i = 0; i < 25; i++) { big.push([]); for (var j = 0; j < 25; j++) { seed = (seed * 1103515245 + 12345) & 0x7fffffff; big[i].push(seed % 100 < 55 ? 1 : 0); } }
var bc = N.clues(big), t = Date.now(), br = N.solve(bc.rows, bc.cols, 4000);
console.log('25x25 stress count', br.count, 'ms', Date.now() - t, 'timedOut', br.timedOut);
if (Date.now() - t > 4500 || (!br.timedOut && !br.count)) { fail++; console.log('25x25 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS nonogram');
process.exit(fail ? 1 : 0);
