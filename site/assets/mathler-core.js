/* Unlimited Dailies - Mathler-style "hit the target number" puzzles (own code). Needs nerdle-core.js (evalLhs, feedback). */
(function (root) {
  'use strict';
  var N = root.NerdleCore || (typeof require !== 'undefined' ? require('./nerdle-core.js') : null);
  var LEVELS = {
    easy: { len: 5, label: 'Easy', ops: 2 },
    medium: { len: 6, label: 'Medium', ops: 2 },
    hard: { len: 7, label: 'Hard', ops: 3 },
    expert: { len: 8, label: 'Expert', ops: 3 },
    daily: { len: 6, label: 'Daily', ops: 2 }
  };
  var TRIES = 6, OPS = '+-*/';
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  // Returns { expr, target }: an expression of exactly len squares whose value is a positive whole number.
  function generate(level, seed) {
    var L = LEVELS[level], r = rng(seed * 104729 + L.len * 31 + 7), tries = 0;
    while (tries++ < 500000) {
      var k = 1 + Math.floor(r() * L.ops), s = '';
      for (var i = 0; i <= k; i++) {
        if (i) s += OPS[Math.floor(r() * 4)];
        var d = 1 + Math.floor(r() * 2), num = 1 + Math.floor(r() * 9);
        if (d > 1) num = num * 10 + Math.floor(r() * 10);
        s += num;
      }
      if (s.length !== L.len || /[*/]1(?![0-9])|^1\*/.test(s) || !/[+\-]/.test(s) && !/[*/]/.test(s)) continue;
      var v = N.evalLhs(s);
      if (v === null || v < 1 || v > 999) continue;
      return { expr: s, target: v };
    }
    return null;
  }
  function why(g, len, target) {
    if (g.length !== len) return 'Fill all ' + len + ' squares.';
    var v = N.evalLhs(g);
    if (v === null) return 'Use at least one sign, no leading zeros and only whole-number division.';
    if (v !== target) return 'That equals ' + v + ', not ' + target + '.';
    return '';
  }
  function sorted(s) { return s.split('').sort().join(''); }
  // A guess wins if it is the answer, or uses exactly the same numbers and signs and still hits the target.
  function solved(g, answer, target) { return g === answer || (sorted(g) === sorted(answer) && N.evalLhs(g) === target); }
  // All expressions of a length that equal the target (solver, lengths 5–6).
  function allExprs(len, target) {
    var res = [], chars = '0123456789+-*/';
    (function rec(s, digit, zero) {
      if (s.length === len) { if (digit && N.evalLhs(s) === target) res.push(s); return; }
      for (var c = 0; c < 14; c++) {
        var isOp = c >= 10;
        if (isOp ? (!digit || s.length === len - 1) : zero) continue;
        rec(s + chars[c], !isOp, !isOp && c === 0 && !digit);
      }
    })('', false, false);
    return res;
  }
  var api = { LEVELS: LEVELS, TRIES: TRIES, generate: generate, why: why, solved: solved, allExprs: allExprs, feedback: N.feedback, filter: N.filter, bestGuess: N.bestGuess, evalLhs: N.evalLhs };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.MathlerCore = api;
})(this);
