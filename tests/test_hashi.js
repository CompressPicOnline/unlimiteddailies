// Hashi tests: every generated board has exactly one answer, equal to its stored solution; solver handles user boards.
var H = require('../assets/hashi-core.js'), fail = 0, maxMs = 0;
Object.keys(H.LEVELS).forEach(function (lv) {
  var t0 = Date.now();
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = H.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== H.LEVELS[lv].n || g.islands.length !== H.LEVELS[lv].k || !H.check(g.n, g.islands, g.edges, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    if (g.islands.some(function (x) { return x.v < 1 || x.v > 8; })) { fail++; console.log('bad number', lv, s); }
    var r = H.solve(g.n, g.islands, 8000);
    if (r.count !== 1 || r.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s); }
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms');
});
// two islands of 2 in a row: one answer (double bridge); square of four 2s: one answer (ring); four 3s: two answers; two separate 1-1 pairs: no answer
function t(isl, n, want, name) { var r = H.solve(n, isl, 3000); if (r.count !== want) { fail++; console.log(name, 'count', r.count); } }
t([{ r: 0, c: 0, v: 2 }, { r: 0, c: 3, v: 2 }], 5, 1, 'pair');
t([{ r: 0, c: 0, v: 2 }, { r: 0, c: 3, v: 2 }, { r: 3, c: 0, v: 2 }, { r: 3, c: 3, v: 2 }], 5, 1, 'ring');
t([{ r: 0, c: 0, v: 3 }, { r: 0, c: 3, v: 3 }, { r: 3, c: 0, v: 3 }, { r: 3, c: 3, v: 3 }], 5, 2, 'ring3');
t([{ r: 0, c: 0, v: 1 }, { r: 0, c: 3, v: 1 }, { r: 3, c: 0, v: 1 }, { r: 3, c: 3, v: 1 }], 5, 0, 'split');
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS hashi');
process.exit(fail ? 1 : 0);
