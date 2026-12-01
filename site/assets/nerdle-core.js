/* Unlimited Dailies - Nerdle-style equation guessing: rules, generator, feedback, solver (own code) */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { len: 6, label: 'Easy', ops: 1 },
    medium: { len: 7, label: 'Medium', ops: 2 },
    hard: { len: 8, label: 'Hard', ops: 2 },
    expert: { len: 10, label: 'Expert', ops: 3 },
    daily: { len: 8, label: 'Daily', ops: 2 }
  };
  var TRIES = 6, OPS = '+-*/';

  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }

  // Evaluate a left-hand side. Returns integer >= 0 or null when the expression breaks our rules:
  // digits and + - * / only, at least one operator, no leading zeros, no unary signs, exact division only.
  function evalLhs(s) {
    if (!/^[0-9+\-*/]+$/.test(s)) return null;
    var toks = s.match(/[0-9]+|[+\-*/]/g), nums = [], ops = [];
    for (var i = 0; i < toks.length; i++) {
      var t = toks[i], isNum = i % 2 === 0;
      if (isNum !== /^[0-9]/.test(t)) return null;
      if (isNum) { if (t.length > 1 && t[0] === '0') return null; nums.push(+t); } else ops.push(t);
    }
    if (!ops.length || toks.length % 2 === 0) return null;
    var terms = [nums[0]], add = [];
    for (i = 0; i < ops.length; i++) {
      var o = ops[i], b = nums[i + 1];
      if (o === '*') terms[terms.length - 1] *= b;
      else if (o === '/') { var a = terms[terms.length - 1]; if (b === 0 || a % b !== 0) return null; terms[terms.length - 1] = a / b; }
      else { add.push(o); terms.push(b); }
    }
    var v = terms[0];
    for (i = 0; i < add.length; i++) v = add[i] === '+' ? v + terms[i + 1] : v - terms[i + 1];
    return v >= 0 && Number.isSafeInteger(v) ? v : null;
  }

  // Returns '' when eq is a valid equation, otherwise a short reason.
  function why(eq, len) {
    if (eq.length !== len) return 'Fill all ' + len + ' squares.';
    var parts = eq.split('=');
    if (parts.length !== 2) return 'Use exactly one = sign.';
    if (!/^(0|[1-9][0-9]*)$/.test(parts[1])) return 'The right of = must be a single whole number (no leading zeros).';
    var v = evalLhs(parts[0]);
    if (v === null) return 'The left side needs at least one sign, no leading zeros and only whole-number division.';
    if (v !== +parts[1]) return 'That does not compute: the left side equals ' + v + '.';
    return '';
  }

  // Feedback per square: 2 = right place, 1 = in the answer elsewhere, 0 = not (or no more) in the answer.
  function feedback(g, a) {
    var n = g.length, res = new Array(n), cnt = {}, i;
    for (i = 0; i < n; i++) { if (g[i] === a[i]) res[i] = 2; else { res[i] = 0; cnt[a[i]] = (cnt[a[i]] || 0) + 1; } }
    for (i = 0; i < n; i++) if (res[i] !== 2 && cnt[g[i]]) { res[i] = 1; cnt[g[i]]--; }
    return res;
  }

  function generate(level, seed) {
    var L = LEVELS[level], r = rng(seed * 7919 + L.len), tries = 0;
    while (tries++ < 500000) {
      var k = 1 + Math.floor(r() * L.ops), s = '';
      for (var i = 0; i <= k; i++) {
        if (i) s += OPS[Math.floor(r() * 4)];
        var d = 1 + Math.floor(r() * (L.len > 8 ? 3 : 2)), num = 1 + Math.floor(r() * 9);
        for (var j = 1; j < d; j++) num = num * 10 + Math.floor(r() * 10);
        s += num;
      }
      if (/[*/]1(?![0-9])|^1\*/.test(s)) continue; // skip trivial ×1 ÷1
      var v = evalLhs(s);
      if (v === null || v === 0) continue;
      var eq = s + '=' + v;
      if (eq.length === L.len) return eq;
    }
    return null;
  }

  // All valid equations of a given length (solver). Calls back per left-side length so the page can yield.
  function lhsStrings(n, out) {
    var chars = '0123456789+-*/';
    // zero = the number being written is a lone "0", so only a sign may follow
    (function rec(s, digit, zero) {
      if (s.length === n) { if (digit) out(s); return; }
      for (var c = 0; c < 14; c++) {
        var isOp = c >= 10;
        if (isOp ? (!digit || s.length === n - 1) : zero) continue;
        rec(s + chars[c], !isOp, !isOp && c === 0 && !digit);
      }
    })('', false, false);
  }
  function allEquations(len, lhsLen) {
    var res = [];
    lhsStrings(lhsLen, function (s) { var v = evalLhs(s); if (v !== null && String(v).length === len - lhsLen - 1) res.push(s + '=' + v); });
    return res;
  }

  function filter(cands, guesses) {
    return cands.filter(function (c) {
      for (var i = 0; i < guesses.length; i++) { var f = feedback(guesses[i].eq, c); for (var j = 0; j < f.length; j++) if (f[j] !== guesses[i].fb[j]) return false; }
      return true;
    });
  }

  // Best next guess among the candidates: the one that leaves the smallest expected group.
  function bestGuess(cands, limitMs) {
    if (cands.length <= 2) return cands[0];
    var t0 = Date.now(), best = cands[0], bestScore = Infinity, pool = cands.length > 400 ? cands.slice(0, 400) : cands;
    var sample = cands.length > 1500 ? cands.filter(function (_, i) { return i % Math.ceil(cands.length / 1500) === 0; }) : cands;
    for (var i = 0; i < pool.length; i++) {
      var groups = {}, score = 0;
      for (var j = 0; j < sample.length; j++) { var k = feedback(pool[i], sample[j]).join(''); groups[k] = (groups[k] || 0) + 1; }
      for (var key in groups) score += groups[key] * groups[key];
      if (score < bestScore) { bestScore = score; best = pool[i]; }
      if (Date.now() - t0 > (limitMs || 800)) break;
    }
    return best;
  }

  var api = { LEVELS: LEVELS, TRIES: TRIES, evalLhs: evalLhs, why: why, feedback: feedback, generate: generate, allEquations: allEquations, filter: filter, bestGuess: bestGuess };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.NerdleCore = api;
})(this);
