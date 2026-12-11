// Skyscrapers tests: every generated board has exactly one answer (its stored solution); solver handles user boards.
var S = require('../assets/skyscrapers-core.js'), fail = 0, maxMs = 0;
Object.keys(S.LEVELS).forEach(function (lv) {
  var t0 = Date.now(), giv = 0, cl = 0;
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = S.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.n !== S.LEVELS[lv].n || !S.check(g, g.sol)) { fail++; console.log('bad', lv, s); continue; }
    var sol = S.solve(g, 5000);
    if (sol.count !== 1 || sol.sol.join() !== g.sol.join()) { fail++; console.log('not unique', lv, s); }
    giv += g.giv.filter(Boolean).length; cl += g.t.concat(g.b, g.l, g.r).filter(Boolean).length;
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms', 'avg givens', (giv / 50).toFixed(1), 'avg clues', (cl / 50).toFixed(1));
});
if (S.seen([2, 1, 4, 3]) !== 2 || S.seen([1, 2, 3, 4]) !== 4 || S.seen([4, 1, 2, 3]) !== 1) { fail++; console.log('seen wrong'); }
var z = function (n) { return new Array(n).fill(0); };
var e = { n: 4, giv: z(16), t: z(4), b: z(4), l: z(4), r: z(4) };
if (S.solve(e).count !== 2) { fail++; console.log('empty board should have many'); }
var bad = JSON.parse(JSON.stringify(e)); bad.t[0] = 4; bad.b[0] = 4; // 4 seen from both ends impossible
if (S.solve(bad).count !== 0) { fail++; console.log('impossible board solved'); }
// 8x8 user board: all edge clues of a Latin square
var n = 8, g = [], b = { n: n, giv: z(64), t: [], b: [], l: [], r: [] }, r, c;
for (r = 0; r < n; r++) for (c = 0; c < n; c++) g.push((r * 3 + c * 5 + Math.floor(r / 2)) % n + 1);
var okLatin = true; for (r = 0; r < n; r++) { var rs = {}, cs = {}; for (c = 0; c < n; c++) { rs[g[r * n + c]] = 1; cs[g[c * n + r]] = 1; } if (Object.keys(rs).length !== n || Object.keys(cs).length !== n) okLatin = false; }
if (!okLatin) { g = []; for (r = 0; r < n; r++) for (c = 0; c < n; c++) g.push((r + c) % n + 1); }
for (r = 0; r < n; r++) {
  var col = [], row = []; for (c = 0; c < n; c++) { col.push(g[c * n + r]); row.push(g[r * n + c]); }
  b.t.push(S.seen(col)); b.b.push(S.seen(col.slice().reverse())); b.l.push(S.seen(row)); b.r.push(S.seen(row.slice().reverse()));
}
var t = Date.now(), st = S.solve(b, 8000, 1); console.log('8x8 stress', st.count, Date.now() - t, 'ms timedOut', st.timedOut);
if (!st.count || !S.check(b, st.sol)) { fail++; console.log('8x8 failed'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS skyscrapers');
process.exit(fail ? 1 : 0);
