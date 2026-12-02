// Mathler-style tests: generated puzzles valid for every level; solver finds the answer.
var M = require('../assets/mathler-core.js'), fail = 0;
Object.keys(M.LEVELS).forEach(function (lv) {
  for (var s = 1; s <= 50; s++) {
    var g = M.generate(lv, s);
    if (!g || M.why(g.expr, M.LEVELS[lv].len, g.target) || !M.solved(g.expr, g.expr, g.target)) { fail++; console.log('bad', lv, s, g); }
  }
  console.log(lv, '50 ok');
});
if (!M.solved('3*12+5', '12*3+5', 41) || M.solved('21+4*5', '12*3+5', 41)) { fail++; console.log('solved() wrong'); }
var worst = 0;
['easy', 'medium', 'daily'].forEach(function (lv) {
  for (var s = 1; s <= 15; s++) {
    var g = M.generate(lv, s), all = M.allExprs(M.LEVELS[lv].len, g.target), gs = [], turns = 0;
    if (all.indexOf(g.expr) < 0) { fail++; console.log('answer missing', lv, s); continue; }
    while (turns < 10) {
      var c = M.filter(all, gs), guess = M.bestGuess(c, 300); turns++;
      if (M.solved(guess, g.expr, g.target)) break;
      gs.push({ eq: guess, fb: M.feedback(guess, g.expr) });
    }
    worst = Math.max(worst, turns);
  }
});
console.log('solver worst turns', worst);
if (worst > 6) fail++;
console.log(fail ? 'FAIL ' + fail : 'ALL PASS mathler');
process.exit(fail ? 1 : 0);
