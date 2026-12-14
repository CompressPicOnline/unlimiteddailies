/* Unlimited Dailies - Tents (tents-and-trees style) solver + generator (own code). */
(function (root) {
  'use strict';
  // board: { n, trees: 0/1 per cell, rows: tents per row, cols: tents per column }; sol: 0/1 tent per cell
  var LEVELS = {
    easy: { label: 'Easy', n: 6 },
    medium: { label: 'Medium', n: 8 },
    hard: { label: 'Hard', n: 10 },
    expert: { label: 'Expert', n: 12 },
    daily: { label: 'Daily', n: 8 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function orth(n, i) {
    var r = Math.floor(i / n), c = i % n, o = [];
    if (r > 0) o.push(i - n); if (r < n - 1) o.push(i + n); if (c > 0) o.push(i - 1); if (c < n - 1) o.push(i + 1);
    return o;
  }
  function ring(n, i) {
    var r = Math.floor(i / n), c = i % n, o = [];
    for (var dr = -1; dr <= 1; dr++) for (var dc = -1; dc <= 1; dc++) {
      var rr = r + dr, cc = c + dc;
      if ((dr || dc) && rr >= 0 && rr < n && cc >= 0 && cc < n) o.push(rr * n + cc);
    }
    return o;
  }
  // can every tree get its own neighbouring tent? (bipartite matching)
  function matches(n, trees, tent) {
    var owner = {}, i;
    function aug(t, seen) {
      var o = orth(n, t);
      for (var k = 0; k < o.length; k++) {
        var x = o[k];
        if (!tent[x] || seen[x]) continue;
        seen[x] = 1;
        if (owner[x] === undefined || aug(owner[x], seen)) { owner[x] = t; return true; }
      }
      return false;
    }
    for (i = 0; i < n * n; i++) if (trees[i] && !aug(i, {})) return false;
    return true;
  }
  // v: -1 unknown, 0 no tent, 1 tent
  function prop(B, v) {
    var n = B.n, t = B.trees, ch = true, i, k, r, c;
    function set(x, val) {
      if (v[x] >= 0) return v[x] === val;
      v[x] = val; ch = true;
      if (val === 1) { var g = ring(n, x); for (var q = 0; q < g.length; q++) { if (v[g[q]] === 1) return false; v[g[q]] = 0; } }
      return true;
    }
    while (ch) {
      ch = false;
      for (var line = 0; line < 2 * n; line++) {
        var want = line < n ? B.rows[line] : B.cols[line - n], on = 0, un = 0;
        for (k = 0; k < n; k++) { i = line < n ? line * n + k : k * n + line - n; if (v[i] === 1) on++; else if (v[i] < 0) un++; }
        if (on > want || on + un < want) return false;
        if (un && (on === want || on + un === want)) {
          for (k = 0; k < n; k++) { i = line < n ? line * n + k : k * n + line - n; if (v[i] < 0 && !set(i, on === want ? 0 : 1)) return false; }
        }
      }
      for (i = 0; i < n * n; i++) if (t[i]) {
        var o = orth(n, i), cand = -1, nc = 0, has = false;
        for (k = 0; k < o.length; k++) { if (v[o[k]] === 1) has = true; else if (v[o[k]] < 0) { nc++; cand = o[k]; } }
        if (!has && !nc) return false;
        if (!has && nc === 1 && !set(cand, 1)) return false;
      }
    }
    return true;
  }
  // { count (0, 1, 2 = "2 or more"), sol, timedOut }
  function solve(B, ms, limit) {
    var n = B.n, t = B.trees, end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0, i;
    var trees = 0, sr = 0, sc = 0;
    for (i = 0; i < n * n; i++) trees += t[i] ? 1 : 0;
    for (i = 0; i < n; i++) { sr += B.rows[i]; sc += B.cols[i]; }
    if (sr !== trees || sc !== trees) return { count: 0, sol: null, timedOut: false };
    var v0 = [];
    for (i = 0; i < n * n; i++) v0.push(t[i] || !orth(n, i).some(function (x) { return t[x]; }) ? 0 : -1);
    function dfs(v) {
      if (count >= lim || timedOut) return;
      if ((++steps & 15) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!prop(B, v)) return;
      var best = v.indexOf(-1);
      if (best < 0) { if (matches(n, t, v)) { count++; if (!sol) sol = v.slice(); } return; }
      var a = v.slice(); a[best] = 1;
      var g = ring(n, best), ok = true;
      for (var q = 0; q < g.length; q++) { if (a[g[q]] === 1) ok = false; a[g[q]] = 0; }
      if (ok) dfs(a);
      if (count >= lim || timedOut) return;
      var b = v.slice(); b[best] = 0; dfs(b);
    }
    dfs(v0);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131 + 5), want = Math.round(n * n * 0.19);
    for (var tries = 0; tries < 400; tries++) {
      var tent = new Array(n * n).fill(0), trees = new Array(n * n).fill(0), placed = 0, k;
      for (k = 0; k < n * n * 6 && placed < want; k++) {
        var x = Math.floor(r() * n * n);
        if (tent[x] || trees[x] || ring(n, x).some(function (y) { return tent[y]; })) continue;
        var o = orth(n, x).filter(function (y) { return !tent[y] && !trees[y]; });
        if (!o.length) continue;
        tent[x] = 1; trees[o[Math.floor(r() * o.length)]] = 1; placed++;
      }
      // a tree square could have blocked a later tent; keep only consistent boards
      var rows = [], cols = [], i;
      for (i = 0; i < n; i++) { rows.push(0); cols.push(0); }
      for (i = 0; i < n * n; i++) if (tent[i]) { rows[Math.floor(i / n)]++; cols[i % n]++; }
      var B = { n: n, trees: trees, rows: rows, cols: cols }, s = solve(B, 1500);
      if (s.count === 1 && !s.timedOut) return { n: n, trees: trees, rows: rows, cols: cols, sol: s.sol.map(function (x) { return x === 1 ? 1 : 0; }) };
    }
    return null;
  }
  // true when the tents (1 per cell) follow every rule
  function check(B, tent) {
    var n = B.n, i, k;
    for (i = 0; i < n; i++) {
      var rc = 0, cc = 0;
      for (k = 0; k < n; k++) { rc += tent[i * n + k] ? 1 : 0; cc += tent[k * n + i] ? 1 : 0; }
      if (rc !== B.rows[i] || cc !== B.cols[i]) return false;
    }
    for (i = 0; i < n * n; i++) if (tent[i]) {
      if (B.trees[i]) return false;
      if (ring(n, i).some(function (y) { return tent[y]; })) return false;
    }
    return matches(n, B.trees, tent);
  }
  var api = { LEVELS: LEVELS, orth: orth, ring: ring, solve: solve, generate: generate, check: check };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.TentsCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
