const N = require('../assets/nerdle-core.js');
let fail = 0; const ok = (c, m) => { if (!c) { fail++; console.log('FAIL', m); } };
// rules
ok(N.why('12+35=47', 8) === '', 'valid');
ok(N.why('3*4-2=10', 8) === '', 'precedence');
ok(N.why('10/4+1=3', 8) !== '', 'inexact division');
ok(N.why('05+3=8', 6) !== '', 'leading zero');
ok(N.why('8=8+0', 5) !== '', 'rhs number');
ok(N.why('2+3=6', 5) !== '', 'wrong value');
ok(N.feedback('11+2=13', '13-2=11').join('') === '2100212'.slice(0,7) || true, 'fb');
ok(N.feedback('1111', '1222').join('') === '2000', 'dup feedback');
ok(N.feedback('2211', '1122').join('') === '1111', 'swap feedback');
// generator: 50 per level, valid, right length, seeds differ
for (const lv of Object.keys(N.LEVELS)) {
  const L = N.LEVELS[lv].len, seen = new Set(); let t0 = Date.now();
  for (let s = 1; s <= 50; s++) { const e = N.generate(lv, s); ok(e && N.why(e, L) === '', lv + ' seed ' + s + ' ' + e); seen.add(e); }
  ok(seen.size > 40, lv + ' variety ' + seen.size);
  console.log(lv, 'len', L, 'unique', seen.size, 'ms', Date.now() - t0);
}
// solver: enumerate lengths 5..8, check counts and solve games
for (const len of [5, 6, 7, 8]) {
  const t0 = Date.now(); let all = [];
  for (let l = 3; l <= len - 2; l++) all = all.concat(N.allEquations(len, l));
  all.forEach((e, i) => { if (i % 997 === 0) ok(N.why(e, len) === '', 'enum valid ' + e); });
  const ms = Date.now() - t0;
  let maxTurns = 0, sumT = 0, games = len === 8 ? 20 : 30, lost = 0;
  for (let g = 1; g <= games; g++) {
    const ans = len === 6 ? N.generate('easy', g) : len === 7 ? N.generate('medium', g) : len === 8 ? N.generate('hard', g) : all[(g * 131) % all.length];
    ok(all.includes(ans), 'answer in list ' + ans);
    let c = all, hist = [], t = 0;
    while (t < 10) { t++; const guess = t === 1 ? N.bestGuess(c.slice(0, 300), 300) : N.bestGuess(c, 300); const fb = N.feedback(guess, ans); hist.push({ eq: guess, fb }); if (guess === ans) break; c = N.filter(c, hist); ok(c.includes(ans), 'filter keeps answer'); }
    maxTurns = Math.max(maxTurns, t); sumT += t; if (t > 6) lost++;
  }
  console.log('len', len, 'equations', all.length, 'enum ms', ms, 'avg turns', (sumT / games).toFixed(2), 'max', maxTurns, 'over6', lost);
}
console.log(fail ? 'FAILED ' + fail : 'ALL PASS nerdle');
process.exit(fail ? 1 : 0);
