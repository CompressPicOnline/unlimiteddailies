// Node tests for the Pips-style domino engine: generator boards are valid, uniquely solvable and the solver works.
var P = require('../assets/pips-core.js');
var fail = 0;
function ok(c, m) { if (!c) { fail++; console.log('FAIL', m); } }
['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (lv) {
  var t0 = Date.now(), max = 0, n = 0;
  for (var s = 1; s <= 50; s++) {
    var seed = lv === 'daily' ? 700000 + s : s, a = Date.now();
    var pz = P.generate(lv, seed), ms = Date.now() - a; if (ms > max) max = ms;
    ok(pz, lv + ' ' + s + ' generated'); if (!pz) continue;
    var on = {}; pz.cells.forEach(function (c) { on[c] = 1; });
    ok(pz.cells.length === pz.dominoes.length * 2, lv + s + ' cells = 2×dominoes');
    var seen = {}; pz.regions.forEach(function (r) { r.cells.forEach(function (c) { ok(on[c] && !seen[c], lv + s + ' region cell valid'); seen[c] = 1; }); });
    // stored solution: dominoes are adjacent, cover every square once, match the tray and meet every condition
    var cov = {}, tray = {}; pz.dominoes.forEach(function (d) { var k = P.key(d[0], d[1]); tray[k] = (tray[k] || 0) + 1; });
    pz.solution.forEach(function (p) {
      ok(P.nbrs(p.a, pz.w, pz.h).indexOf(p.b) >= 0, lv + s + ' adjacent');
      ok(!cov[p.a] && !cov[p.b] && on[p.a] && on[p.b], lv + s + ' covers once'); cov[p.a] = cov[p.b] = 1;
      var k = P.key(p.va, p.vb); ok(tray[k] > 0, lv + s + ' in tray'); tray[k]--;
    });
    ok(P.check(pz, pz.solution).solved, lv + s + ' solution meets all conditions');
    var r = P.solve(pz, 2, Date.now() + 10000);
    ok(!r.timedOut && r.count === 1, lv + s + ' unique (count ' + r.count + ')');
    ok(r.sol && P.check(pz, r.sol).solved, lv + s + ' solver answer valid');
    n++;
  }
  console.log(lv, 'ok', n, '/50 max gen ms', max, 'total ms', Date.now() - t0);
});
// wrong placements are reported
var pz = P.generate('medium', 3), bad = pz.solution.map(function (p) { return { a: p.a, b: p.b, va: p.vb, vb: p.va }; });
ok(!P.check(pz, bad).solved || pz.solution.every(function (p) { return p.va === p.vb; }), 'flipped board not solved');
ok(!P.check(pz, pz.solution.slice(1)).solved, 'incomplete board not solved');
// solver on boards the user types: big boards with loose regions (many answers) and impossible boards
var big = P.generate('expert', 77); big.regions = big.regions.filter(function (r, i) { return i % 2; });
var t = Date.now(), rb = P.solve(big, 2, Date.now() + 8000);
console.log('loose expert board: count', rb.count, 'ms', Date.now() - t, 'timedOut', rb.timedOut);
ok(rb.sol && P.check(big, rb.sol).solved, 'solver finds a valid answer on a loose board');
var imp = P.generate('hard', 5); imp.regions.push({ cells: [imp.cells[0]], t: 'gt', v: 6 });
var ri = P.solve(imp, 2, Date.now() + 8000); ok(ri.count === 0, 'impossible board has no answer');
var fx = P.generate('hard', 9), fr = P.solve(fx, 1, Date.now() + 5000, fx.solution.slice(0, 3)); ok(fr.count === 1, 'solve with fixed placements');
console.log(fail ? 'FAILURES: ' + fail : 'ALL PASS pips');
process.exit(fail ? 1 : 0);
