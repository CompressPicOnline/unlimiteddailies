/* Unlimited Dailies - Kakuro: fill white squares with 1-9 so each run adds up to its clue, no repeats in a run (own code). */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', n: 6, black: 0.18 },
    medium: { label: 'Medium', n: 7, black: 0.22 },
    hard: { label: 'Hard', n: 8, black: 0.24 },
    expert: { label: 'Expert', n: 9, black: 0.34 },
    daily: { label: 'Daily', n: 7, black: 0.22 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  var POP = [], SUM = [];
  for (var m = 0; m < 512; m++) { var p = 0, s = 0; for (var d = 0; d < 9; d++) if (m & (1 << d)) { p++; s += d + 1; } POP.push(p); SUM.push(s); }
  var CACHE = {};
  function allowed(avail, left, sum) {
    if (left <= 0 || sum <= 0) return 0;
    var key = avail * 1000 + left * 100 + sum;
    if (key in CACHE) return CACHE[key];
    var u = 0;
    for (var sub = avail; sub; sub = (sub - 1) & avail) if (POP[sub] === left && SUM[sub] === sum) u |= sub;
    return (CACHE[key] = u);
  }
  // white: array of 0/1 (n*n). Returns runs [{cells, t?, dir:'a'|'d', clue: index of black square before the run}]
  function runsOf(n, white) {
    var runs = [];
    for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) {
      var i = r * n + c, cells, k;
      if (white[i] && (c === 0 || !white[i - 1])) { cells = []; for (k = c; k < n && white[r * n + k]; k++) cells.push(r * n + k); runs.push({ cells: cells, dir: 'a', clue: i - 1 }); }
      if (white[i] && (r === 0 || !white[i - n])) { cells = []; for (k = r; k < n && white[k * n + c]; k++) cells.push(k * n + c); runs.push({ cells: cells, dir: 'd', clue: i - n }); }
    }
    return runs;
  }
  // runs: [{cells, t}], N squares. Returns { count (0,1,2 = "2 or more"), sol, timedOut }
  function solve(N, runs, ms, limit, avoid) {
    var end = Date.now() + (ms || 3000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0;
    var of = [], rM = [], rS = [], rL = [], grid = new Array(N).fill(0), cells = [], i;
    for (i = 0; i < N; i++) of.push([]);
    runs.forEach(function (rn, k) { rn.cells.forEach(function (x) { of[x].push(k); }); rM.push(0); rS.push(rn.t); rL.push(rn.cells.length); });
    for (i = 0; i < N; i++) if (of[i].length) cells.push(i);
    for (i = 0; i < runs.length; i++) if (!(runs[i].t >= 1) || !allowed(511, rL[i], rS[i])) return { count: 0, sol: null, timedOut: false };
    function cand(x) { var m = 511, o = of[x]; for (var j = 0; j < o.length; j++) { var k = o[j]; m &= allowed(511 & ~rM[k], rL[k], rS[k]); } return m; }
    function dfs(left) {
      if (count >= lim || timedOut) return;
      if ((++steps & 1023) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!left) { if (avoid && grid.join() === avoid.join()) return; count++; if (!sol) sol = grid.slice(); if (avoid) count = lim; return; }
      var best = -1, bm = 0, bp = 99;
      for (var j = 0; j < cells.length; j++) {
        var x = cells[j]; if (grid[x]) continue;
        var mm = cand(x), p = POP[mm];
        if (!p) return;
        if (p < bp) { bp = p; best = x; bm = mm; if (p === 1) break; }
      }
      var o = of[best];
      for (var d = 0; d < 9; d++) {
        var bit = 1 << d; if (!(bm & bit)) continue;
        for (var q = 0; q < o.length; q++) { rM[o[q]] |= bit; rS[o[q]] -= d + 1; rL[o[q]]--; }
        grid[best] = d + 1;
        dfs(left - 1);
        for (q = 0; q < o.length; q++) { rM[o[q]] &= ~bit; rS[o[q]] += d + 1; rL[o[q]]++; }
        grid[best] = 0;
        if (count >= lim || timedOut) break;
      }
    }
    dfs(cells.length);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  function layout(n, L, r) {
    var w = new Array(n * n).fill(0), i, r0, c0, changed;
    for (r0 = 1; r0 < n; r0++) for (c0 = 1; c0 < n; c0++) w[r0 * n + c0] = 1;
    for (i = 0; i < n * n; i++) {
      r0 = Math.floor(i / n); c0 = i % n;
      if (!w[i] || r0 === 0 || c0 === 0) continue;
      if (r() < L.black) { w[i] = 0; var mr = n - r0, mc = n - c0; if (mr > 0 && mc > 0) w[mr * n + mc] = 0; } // point symmetry of the inner grid
    }
    do { // no single-square runs, no runs longer than 9
      changed = false;
      for (i = 0; i < n * n; i++) {
        if (!w[i]) continue;
        r0 = Math.floor(i / n); c0 = i % n;
        var h = (c0 > 0 && w[i - 1]) || (c0 < n - 1 && w[i + 1]), v = (r0 > 0 && w[i - n]) || (r0 < n - 1 && w[i + n]);
        if (!h || !v) { w[i] = 0; changed = true; }
      }
    } while (changed);
    var cnt = w.reduce(function (a, x) { return a + x; }, 0);
    if (cnt < (n - 1) * (n - 1) * 0.55) return null;
    var st = w.indexOf(1), seen = {}, stack = [st], got = 0; seen[st] = 1; // connected
    while (stack.length) { var x = stack.pop(); got++; [x - 1, x + 1, x - n, x + n].forEach(function (y) { if (y >= 0 && y < n * n && w[y] && !seen[y] && (Math.abs(y - x) === n || Math.floor(y / n) === Math.floor(x / n))) { seen[y] = 1; stack.push(y); } }); }
    if (got !== cnt) return null;
    var runs = runsOf(n, w);
    if (runs.some(function (rn) { return rn.cells.length > 9; })) return null;
    return { w: w, runs: runs };
  }
  function fill(n, runs, r) {
    var N = n * n, of = [], used = runs.map(function () { return 0; }), g = new Array(N).fill(0), order = [], i, steps = 0;
    for (i = 0; i < N; i++) of.push([]);
    runs.forEach(function (rn, k) { rn.cells.forEach(function (x) { of[x].push(k); }); });
    for (i = 0; i < N; i++) if (of[i].length) order.push(i);
    var digits = [1, 2, 3, 4, 5, 6, 7, 8, 9];
    function go(j) {
      if (j === order.length) return true;
      if (++steps > 20000) return false;
      var x = order[j], ds = shuffle(digits.slice(), r);
      for (var q = 0; q < 9; q++) {
        var bit = 1 << (ds[q] - 1), o = of[x];
        if ((used[o[0]] | used[o[1]]) & bit) continue;
        used[o[0]] |= bit; used[o[1]] |= bit; g[x] = ds[q];
        if (go(j + 1)) return true;
        used[o[0]] &= ~bit; used[o[1]] &= ~bit; g[x] = 0;
      }
      return false;
    }
    return go(0) ? g : null;
  }
  function sums(runs, g) { return runs.map(function (rn) { return { cells: rn.cells, dir: rn.dir, clue: rn.clue, t: rn.cells.reduce(function (a, x) { return a + g[x]; }, 0) }; }); }
  // fill, then repair: while a second answer exists, change one square where the answers differ
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, N = n * n, r = rng(seed * 7919 + n * 131 + 11);
    for (var tries = 0; tries < 200; tries++) {
      var lay = layout(n, L, r); if (!lay) { tries--; continue; }
      var g = fill(n, lay.runs, r); if (!g) continue;
      var of = []; for (var i = 0; i < N; i++) of.push([]);
      lay.runs.forEach(function (rn, k) { rn.cells.forEach(function (x) { of[x].push(k); }); });
      for (var it = 0; it < 120; it++) {
        var runs = sums(lay.runs, g), s = solve(N, runs, 300, 2);
        if (s.timedOut) break;
        if (s.count === 1) return { n: n, w: lay.w, runs: runs, sol: g };
        var alt = solve(N, runs, 300, 2, g), diff = [];
        if (!alt.sol) break;
        for (i = 0; i < N; i++) if (alt.sol[i] !== g[i]) diff.push(i);
        if (!diff.length) break;
        var x = diff[Math.floor(r() * diff.length)], used = 0;
        of[x].forEach(function (k) { lay.runs[k].cells.forEach(function (y) { if (y !== x) used |= 1 << (g[y] - 1); }); });
        var opts = []; for (var d = 1; d <= 9; d++) if (!(used & (1 << (d - 1))) && d !== g[x]) opts.push(d);
        if (!opts.length) break;
        opts = opts.map(function (d) { return [Math.abs(d - 5) + r() * 0.5, d]; }); // extreme digits make sums tighter
        opts.sort(function (a, b) { return b[0] - a[0]; });
        g[x] = opts[Math.floor(r() * Math.min(2, opts.length))][1];
      }
    }
    return null;
  }
  // true when every white square holds 1-9, no run repeats a digit and every run adds up
  function check(runs, vals) {
    return runs.every(function (rn) {
      var m = 0, s = 0;
      for (var j = 0; j < rn.cells.length; j++) { var v = vals[rn.cells[j]]; if (!(v >= 1 && v <= 9) || (m & (1 << (v - 1)))) return false; m |= 1 << (v - 1); s += v; }
      return s === rn.t;
    });
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check, runsOf: runsOf, allowed: allowed };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.KakuroCore = api;
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.runs ? { id: d.id, r: solve(d.N, d.runs, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
