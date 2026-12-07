/* Unlimited Dailies - Killer Sudoku: sudoku rules + cages whose numbers add up to a target, no repeats in a cage (own code). */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', n: 6, sizes: [0.1, 0.55, 0.3, 0.05] },
    medium: { label: 'Medium', n: 9, sizes: [0.04, 0.5, 0.34, 0.12] },
    hard: { label: 'Hard', n: 9, sizes: [0, 0.34, 0.4, 0.2, 0.06] },
    expert: { label: 'Expert', n: 9, sizes: [0, 0.3, 0.38, 0.24, 0.08] },
    daily: { label: 'Daily', n: 9, sizes: [0.02, 0.44, 0.36, 0.14, 0.04] }
  };
  function boxDims(n) { return n === 6 ? [2, 3] : n === 4 ? [2, 2] : [3, 3]; }
  function boxOf(n, i) { var b = boxDims(n), r = Math.floor(i / n), c = i % n; return Math.floor(r / b[0]) * (n / b[1]) + Math.floor(c / b[1]); }
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  // POP/SUM of a digit mask (bit d-1 = digit d)
  var POP = [], SUM = [];
  for (var m = 0; m < 512; m++) { var p = 0, s = 0; for (var d = 0; d < 9; d++) if (m & (1 << d)) { p++; s += d + 1; } POP.push(p); SUM.push(s); }
  var CACHE = {};
  // union of digits that can appear in some set of `left` different digits from `avail` adding up to `sum`
  function allowed(avail, left, sum) {
    var key = avail * 1000 + left * 50 + sum;
    if (key in CACHE) return CACHE[key];
    var u = 0;
    for (var sub = avail; sub; sub = (sub - 1) & avail) if (POP[sub] === left && SUM[sub] === sum) u |= sub;
    return (CACHE[key] = u);
  }
  // cages: [{cells:[index], t}]. Returns { count (0,1,2 = "2 or more"), sol, timedOut }
  function solve(n, cages, ms, limit) {
    var end = Date.now() + (ms || 3000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0, full = (1 << n) - 1;
    var N = n * n, rowM = new Array(n).fill(0), colM = new Array(n).fill(0), boxM = new Array(n).fill(0);
    var own = new Array(N).fill(-1), cM = [], cS = [], cL = [], grid = new Array(N).fill(0), bx = [], i;
    cages.forEach(function (c, k) { c.cells.forEach(function (x) { own[x] = k; }); cM.push(0); cS.push(c.t); cL.push(c.cells.length); });
    for (i = 0; i < N; i++) { bx.push(boxOf(n, i)); if (own[i] < 0) return { count: 0, sol: null, timedOut: false }; }
    function cand(i) {
      var k = own[i], m = full & ~(rowM[Math.floor(i / n)] | colM[i % n] | boxM[bx[i]]);
      return m & allowed(full & ~cM[k], cL[k], cS[k]);
    }
    function dfs(left) {
      if (count >= lim || timedOut) return;
      if ((++steps & 1023) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!left) { count++; if (!sol) sol = grid.slice(); return; }
      var best = -1, bm = 0, bp = 99;
      for (var j = 0; j < N; j++) {
        if (grid[j]) continue;
        var m = cand(j), p = POP[m];
        if (!p) return;
        if (p < bp) { bp = p; best = j; bm = m; if (p === 1) break; }
      }
      var r = Math.floor(best / n), c = best % n, b = bx[best], k = own[best];
      for (var d = 0; d < n; d++) {
        var bit = 1 << d; if (!(bm & bit)) continue;
        rowM[r] |= bit; colM[c] |= bit; boxM[b] |= bit; cM[k] |= bit; cS[k] -= d + 1; cL[k]--; grid[best] = d + 1;
        dfs(left - 1);
        rowM[r] &= ~bit; colM[c] &= ~bit; boxM[b] &= ~bit; cM[k] &= ~bit; cS[k] += d + 1; cL[k]++; grid[best] = 0;
        if (count >= lim || timedOut) break;
      }
    }
    dfs(N);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  // a random full sudoku grid
  function fullGrid(n, r) {
    var N = n * n, g = new Array(N).fill(0), rowM = new Array(n).fill(0), colM = new Array(n).fill(0), boxM = new Array(n).fill(0);
    (function fill(i) {
      if (i === N) return true;
      var rr = Math.floor(i / n), c = i % n, b = boxOf(n, i), ds = shuffle(Array.from({ length: n }, function (_, x) { return x; }), r);
      for (var q = 0; q < n; q++) {
        var bit = 1 << ds[q]; if ((rowM[rr] | colM[c] | boxM[b]) & bit) continue;
        rowM[rr] |= bit; colM[c] |= bit; boxM[b] |= bit; g[i] = ds[q] + 1;
        if (fill(i + 1)) return true;
        rowM[rr] &= ~bit; colM[c] &= ~bit; boxM[b] &= ~bit; g[i] = 0;
      }
      return false;
    })(0);
    return g;
  }
  function cagesFor(n, g, L, r) {
    var own = new Array(n * n).fill(-1), order = shuffle(Array.from({ length: n * n }, function (_, i) { return i; }), r), cages = [];
    order.forEach(function (st) {
      if (own[st] >= 0) return;
      var x = r(), size = 1, acc = 0;
      for (var k = 0; k < L.sizes.length; k++) { acc += L.sizes[k]; size = k + 1; if (x < acc) break; }
      var cells = [st], used = 1 << (g[st] - 1); own[st] = cages.length;
      while (cells.length < size) {
        var nb = [];
        cells.forEach(function (c) {
          var y = Math.floor(c / n), xx = c % n;
          [[y - 1, xx], [y + 1, xx], [y, xx - 1], [y, xx + 1]].forEach(function (p) {
            var q = p[0] * n + p[1];
            if (p[0] >= 0 && p[0] < n && p[1] >= 0 && p[1] < n && own[q] < 0 && !(used & (1 << (g[q] - 1)))) nb.push(q);
          });
        });
        if (!nb.length) break;
        var pick = nb[Math.floor(r() * nb.length)]; own[pick] = cages.length; cells.push(pick); used |= 1 << (g[pick] - 1);
      }
      cells.sort(function (a, b) { return a - b; });
      cages.push({ cells: cells, t: cells.reduce(function (a, c) { return a + g[c]; }, 0) });
    });
    return cages;
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131 + 3), g = fullGrid(n, r);
    for (var tries = 0; tries < 300; tries++) {
      if (tries % 20 === 19) g = fullGrid(n, r);
      var cages = cagesFor(n, g, L, r), s = solve(n, cages, 300);
      if (s.count === 1 && !s.timedOut) return { n: n, cages: cages, sol: g };
    }
    return null;
  }
  function owner(n, cages) { var o = new Array(n * n).fill(-1); cages.forEach(function (c, i) { c.cells.forEach(function (x) { o[x] = i; }); }); return o; }
  // true when a filled grid follows sudoku rules and every cage adds up with no repeats
  function check(n, cages, vals) {
    var full = (1 << n) - 1, R = new Array(n).fill(0), C = new Array(n).fill(0), B = new Array(n).fill(0);
    for (var i = 0; i < n * n; i++) {
      var v = vals[i]; if (!(v >= 1 && v <= n)) return false;
      var bit = 1 << (v - 1), r = Math.floor(i / n), c = i % n, b = boxOf(n, i);
      if ((R[r] | C[c] | B[b]) & bit) return false;
      R[r] |= bit; C[c] |= bit; B[b] |= bit;
    }
    return cages.every(function (cg) {
      var m = 0, s = 0;
      for (var j = 0; j < cg.cells.length; j++) { var bit = 1 << (vals[cg.cells[j]] - 1); if (m & bit) return false; m |= bit; s += vals[cg.cells[j]]; }
      return s === cg.t;
    }) && R.every(function (x) { return x === full; });
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check, owner: owner, boxDims: boxDims, boxOf: boxOf };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.KillerCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.cages ? { id: d.id, r: solve(d.n, d.cages, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
