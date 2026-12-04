/* Unlimited Dailies - Sumplete-style sum grid: delete numbers so every row and column adds up to its target (own code). */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', n: 4, max: 9 },
    medium: { label: 'Medium', n: 5, max: 9 },
    hard: { label: 'Hard', n: 6, max: 9 },
    expert: { label: 'Expert', n: 7, max: 19 },
    daily: { label: 'Daily', n: 5, max: 9 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  // grid: n×n numbers, rows/cols: targets. Returns { count (0,1,2 = "2 or more"), keep: n×n booleans of the first solution, timedOut }.
  function solve(grid, rows, cols, ms, limit) {
    var n = grid.length, end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, first = null, timedOut = false, steps = 0;
    var opts = [], suf = [], colRem = cols.slice(), pick = [];
    for (var r = 0; r < n; r++) {
      opts.push([]);
      for (var m = 0; m < (1 << n); m++) {
        var s = 0; for (var c = 0; c < n; c++) if (m & (1 << c)) s += grid[r][c];
        if (s === rows[r]) opts[r].push(m);
      }
    }
    for (r = n; r >= 0; r--) { suf[r] = []; for (c = 0; c < n; c++) suf[r][c] = r === n ? 0 : suf[r + 1][c] + grid[r][c]; }
    function dfs(r) {
      if (count >= lim || timedOut) return;
      if ((++steps & 1023) === 0 && Date.now() > end) { timedOut = true; return; }
      if (r === n) { count++; if (!first) first = pick.slice(); return; }
      for (var k = 0; k < opts[r].length; k++) {
        var m = opts[r][k], ok = true, c;
        for (c = 0; c < n; c++) {
          var rem = colRem[c] - (m & (1 << c) ? grid[r][c] : 0);
          if (rem < 0 || rem > suf[r + 1][c]) { ok = false; break; }
        }
        if (!ok) continue;
        for (c = 0; c < n; c++) if (m & (1 << c)) colRem[c] -= grid[r][c];
        pick[r] = m; dfs(r + 1);
        for (c = 0; c < n; c++) if (m & (1 << c)) colRem[c] += grid[r][c];
        if (count >= lim || timedOut) return;
      }
    }
    dfs(0);
    var keep = first && first.map(function (m) { var row = []; for (var c = 0; c < n; c++) row.push(!!(m & (1 << c))); return row; });
    return { count: count, keep: keep, timedOut: timedOut };
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 101 + L.max);
    for (var tries = 0; tries < 3000; tries++) {
      var grid = [], keep = [], rows = [], cols = [], i, j;
      for (i = 0; i < n; i++) { grid.push([]); keep.push([]); for (j = 0; j < n; j++) { grid[i].push(1 + Math.floor(r() * L.max)); keep[i].push(r() >= 0.4); } }
      for (i = 0; i < n; i++) { rows.push(0); cols.push(0); }
      var del = 0;
      for (i = 0; i < n; i++) for (j = 0; j < n; j++) { if (keep[i][j]) { rows[i] += grid[i][j]; cols[j] += grid[i][j]; } else del++; }
      if (del < n || rows.indexOf(0) >= 0 || cols.indexOf(0) >= 0) continue;
      var s = solve(grid, rows, cols, 1500);
      if (s.count !== 1 || s.timedOut) continue;
      return { grid: grid, rows: rows, cols: cols, keep: keep };
    }
    return null;
  }
  // true when the not-deleted numbers match every target
  function check(grid, rows, cols, del) {
    var n = grid.length;
    for (var i = 0; i < n; i++) {
      var rs = 0, cs = 0;
      for (var j = 0; j < n; j++) { if (!del[i][j]) rs += grid[i][j]; if (!del[j][i]) cs += grid[j][i]; }
      if (rs !== rows[i] || cs !== cols[i]) return false;
    }
    return true;
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.SumpleteCore = api;
})(typeof self !== 'undefined' ? self : this);
