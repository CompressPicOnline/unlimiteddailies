// Suguru tests: every generated board has exactly one answer, the stored answer follows all rules, givens match it; solver handles user boards.
var S = require('../assets/suguru-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), givTot = 0, sizes = {};
  for (var s = 1; s <= 40; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g.n, g.n, g.reg, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    for (var i = 0; i < g.giv.length; i++) if (g.giv[i] && g.giv[i] !== g.sol[i]) { fail++; console.log('given differs', lv, s); break; }
    var r = S.solve(g.n, g.n, g.reg, g.giv, 2, 2000000);
    if (r.count !== 1 || r.aborted || r.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s, r.count, r.aborted); }
    var g2 = S.generate(lv, s); if (JSON.stringify(g2) !== JSON.stringify(g)) { fail++; console.log('not deterministic', lv, s); }
    givTot += g.giv.filter(Boolean).length;
    var cnt = {}; g.reg.forEach(function (x) { cnt[x] = (cnt[x] || 0) + 1; }); Object.keys(cnt).forEach(function (k) { sizes[cnt[k]] = (sizes[cnt[k]] || 0) + 1; });
  }
  console.log(lv, '40 ok', (Date.now() - t0) + 'ms', 'avg givens', (givTot / 40).toFixed(1), 'region sizes', JSON.stringify(sizes));
});
// tiny board with two answers: one 2-square region side by side is impossible (1 and 2 touch is fine) -> check counts
// two touching single squares must both be 1 -> impossible
var none = S.solve(2, 1, [0, 1], [0, 0]); if (none.count !== 0) { fail++; console.log('impossible board solved'); }
// non-square 4×2 board of two 2×2 regions: many answers -> "2 or more", and the answer found follows the rules
var two = S.solve(4, 2, [0, 0, 1, 1, 0, 0, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0]); if (two.count !== 2 || !S.check(4, 2, [0, 0, 1, 1, 0, 0, 1, 1], two.sol)) { fail++; console.log('4x2 failed'); }
// a given that breaks the rules is rejected
var badg = S.solve(4, 2, [0, 0, 1, 1, 0, 0, 1, 1], [5, 0, 0, 0, 0, 0, 0, 0]); if (badg.count !== 0) { fail++; console.log('given too big accepted'); }
// 10×10 user board: an expert-style board stretched by solving a generated 8×8 inside the solver limits
var g = S.generate('expert', 99), t = Date.now(), st = S.solve(8, 8, g.reg, g.giv, 2, 3000000); console.log('8x8 solve ms', Date.now() - t, 'count', st.count);
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS suguru');
process.exit(fail ? 1 : 0);
