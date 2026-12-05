/* Unlimited Dailies - nonogram (picture-cross) engine: line-logic solver, uniqueness counter and generator (own code). */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', n: 5, fill: 0.62 },
    medium: { label: 'Medium', n: 8, fill: 0.58 },
    hard: { label: 'Hard', n: 10, fill: 0.56 },
    expert: { label: 'Expert', n: 15, fill: 0.56 },
    daily: { label: 'Daily', n: 10, fill: 0.57 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function lineClue(cells) {
    var out = [], run = 0;
    for (var i = 0; i < cells.length; i++) { if (cells[i] === 1) run++; else if (run) { out.push(run); run = 0; } }
    if (run) out.push(run);
    return out;
  }
  // grid of 0/1 (h rows × w cols) -> { rows: [[..]], cols: [[..]] }
  function clues(grid) {
    var h = grid.length, w = grid[0].length, rows = [], cols = [];
    for (var r = 0; r < h; r++) rows.push(lineClue(grid[r]));
    for (var c = 0; c < w; c++) { var col = []; for (r = 0; r < h; r++) col.push(grid[r][c]); cols.push(lineClue(col)); }
    return { rows: rows, cols: cols };
  }
  // One line: st = array of -1 unknown / 0 empty / 1 filled. Returns the line with every forced cell set, or null if impossible.
  function solveLine(clue, st) {
    var n = st.length, k = clue.length, memo = {};
    function fits(j, i) { var L = clue[j]; if (i + L > n) return false; for (var x = i; x < i + L; x++) if (st[x] === 0) return false; return i + L === n || st[i + L] !== 1; }
    function ok(j, i) { // can blocks j.. be placed from cell i on?
      if (i >= n) return j === k;
      var key = j * (n + 2) + i;
      if (key in memo) return memo[key];
      var res = false;
      if (j === k) { res = true; for (var x = i; x < n; x++) if (st[x] === 1) { res = false; break; } }
      else res = (st[i] !== 1 && ok(j, i + 1)) || (fits(j, i) && ok(j + 1, i + clue[j] + 1));
      return (memo[key] = res);
    }
    if (!ok(0, 0)) return null;
    var canF = [], canE = [], reach = [], i, j;
    for (i = 0; i < n; i++) { canF.push(false); canE.push(false); }
    for (j = 0; j <= k; j++) { reach.push([]); for (i = 0; i <= n; i++) reach[j].push(false); }
    reach[0][0] = true;
    for (i = 0; i < n; i++) for (j = 0; j <= k; j++) {
      if (!reach[j][i]) continue;
      if (st[i] !== 1 && ok(j, i + 1)) { canE[i] = true; reach[j][i + 1] = true; }
      if (j < k && fits(j, i) && ok(j + 1, i + clue[j] + 1)) {
        var e = i + clue[j];
        for (var x = i; x < e; x++) canF[x] = true;
        if (e < n) { canE[e] = true; reach[j + 1][e + 1] = true; } else reach[j + 1][n] = true;
      }
    }
    var out = st.slice();
    for (i = 0; i < n; i++) if (out[i] === -1) { if (canF[i] && !canE[i]) out[i] = 1; else if (canE[i] && !canF[i]) out[i] = 0; }
    return out;
  }
  function getLine(g, isRow, idx) { if (isRow) return g[idx].slice(); var a = []; for (var r = 0; r < g.length; r++) a.push(g[r][idx]); return a; }
  function setLine(g, isRow, idx, a) { if (isRow) g[idx] = a; else for (var r = 0; r < g.length; r++) g[r][idx] = a[r]; }
  // Line logic until nothing changes. Returns false on contradiction. Mutates g.
  function propagate(rows, cols, g) {
    var h = rows.length, w = cols.length, dirty = true;
    while (dirty) {
      dirty = false;
      for (var pass = 0; pass < 2; pass++) {
        var isRow = pass === 0, cnt = isRow ? h : w, cl = isRow ? rows : cols;
        for (var i = 0; i < cnt; i++) {
          var cur = getLine(g, isRow, i), nx = solveLine(cl[i], cur);
          if (!nx) return false;
          for (var x = 0; x < nx.length; x++) if (nx[x] !== cur[x]) { setLine(g, isRow, i, nx); dirty = true; break; }
        }
      }
    }
    return true;
  }
  function blank(h, w) { var g = []; for (var r = 0; r < h; r++) { g.push([]); for (var c = 0; c < w; c++) g[r].push(-1); } return g; }
  function copy(g) { return g.map(function (r) { return r.slice(); }); }
  // Full solve with guessing. Returns { count (0,1,2 = "2 or more"), grid (first answer), logicOnly, timedOut }.
  function solve(rows, cols, ms, limit) {
    var end = Date.now() + (ms || 3000), lim = limit || 2, count = 0, first = null, timedOut = false, logicOnly = true, steps = 0;
    function rec(g) {
      if (count >= lim || timedOut) return;
      if ((++steps & 31) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!propagate(rows, cols, g)) return;
      for (var r = 0; r < g.length; r++) for (var c = 0; c < g[0].length; c++) if (g[r][c] === -1) {
        logicOnly = false;
        var a = copy(g); a[r][c] = 1; rec(a);
        var b = copy(g); b[r][c] = 0; rec(b);
        return;
      }
      count++; if (!first) first = g;
    }
    rec(blank(rows.length, cols.length));
    return { count: count, grid: first, logicOnly: logicOnly && count === 1, timedOut: timedOut };
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131);
    for (var tries = 0; tries < 4000; tries++) {
      var g = [];
      for (var i = 0; i < n; i++) { g.push([]); for (var j = 0; j < n; j++) g[i].push(r() < L.fill ? 1 : 0); }
      var cl = clues(g), emptyLine = false;
      for (i = 0; i < n; i++) if (!cl.rows[i].length || !cl.cols[i].length) emptyLine = true;
      if (emptyLine) continue;
      var t = blank(n, n);
      if (!propagate(cl.rows, cl.cols, t)) continue;
      var done = true;
      for (i = 0; i < n && done; i++) for (j = 0; j < n; j++) if (t[i][j] === -1) { done = false; break; }
      if (!done) continue; // only boards that line logic alone solves: unique and never needs a guess
      return { rows: cl.rows, cols: cl.cols, sol: g };
    }
    return null;
  }
  // true when the filled cells match every clue
  function check(rows, cols, fill) {
    var cl = clues(fill.map(function (r) { return r.map(function (v) { return v === 1 ? 1 : 0; }); }));
    return JSON.stringify(cl.rows) === JSON.stringify(rows) && JSON.stringify(cl.cols) === JSON.stringify(cols);
  }
  var api = { LEVELS: LEVELS, clues: clues, lineClue: lineClue, solveLine: solveLine, propagate: propagate, solve: solve, generate: generate, check: check };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.NonogramCore = api;
})(typeof self !== 'undefined' ? self : this);
