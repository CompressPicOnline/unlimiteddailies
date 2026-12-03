// Digits-style tests: every generated puzzle reaches its target with the stored steps; solver finds valid answers.
var D = require('../assets/digits-core.js'), fail = 0;
function check(nums, target, steps) {
  var pool = nums.slice();
  for (var i = 0; i < steps.length; i++) {
    var s = steps[i], ia = pool.indexOf(s.a); if (ia < 0) return false; pool.splice(ia, 1);
    var ib = pool.indexOf(s.b); if (ib < 0) return false; pool.splice(ib, 1);
    if (D.apply(s.a, s.op, s.b) !== s.r) return false;
    pool.push(s.r);
  }
  return pool.indexOf(target) >= 0;
}
var maxMs = 0;
Object.keys(D.LEVELS).forEach(function (lv) {
  var L = D.LEVELS[lv], t0 = Date.now();
  for (var s = 1; s <= 50; s++) {
    var t1 = Date.now(), g = D.generate(lv, s); maxMs = Math.max(maxMs, Date.now() - t1);
    if (!g || g.target < L.min || g.target > L.max || g.nums.length !== 6 || !check(g.nums, g.target, g.steps) || g.steps.length < L.steps) { fail++; console.log('bad', lv, s, JSON.stringify(g)); continue; }
    var sol = D.solve(g.nums, g.target, 3000);
    if (!sol.exact || !check(g.nums, g.target, sol.steps)) { fail++; console.log('solver failed', lv, s); }
  }
  console.log(lv, '50 ok', (Date.now() - t0) + 'ms');
});
// known boards
var a = D.solve([3, 5, 9, 10, 15, 20], 254, 5000); if (!a.exact || !check([3, 5, 9, 10, 15, 20], 254, a.steps)) { fail++; console.log('254 fail'); }
var b = D.solve([1, 2], 1000, 2000); if (b.exact || b.closest !== 3) { fail++; console.log('impossible case wrong', JSON.stringify(b)); }
var t = Date.now(), c = D.solve([2, 3, 4, 6, 7, 25], 997, 8000); console.log('hard search ms', Date.now() - t, c.exact, c.timedOut);
if (c.exact && !check([2, 3, 4, 6, 7, 25], 997, c.steps)) { fail++; console.log('997 wrong'); }
console.log('max generate ms', maxMs);
console.log(fail ? 'FAIL ' + fail : 'ALL PASS digits');
process.exit(fail ? 1 : 0);
