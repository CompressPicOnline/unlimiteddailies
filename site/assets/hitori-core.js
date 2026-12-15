/* Unlimited Dailies - Hitori (shade-the-repeats) solver + generator (own code). */
(function (root) {
  'use strict';
  // board: { n, g: numbers per cell }; sol: 1 = shaded, 0 = white
  var LEVELS = {
    easy: { label: 'Easy', n: 5 },
    medium: { label: 'Medium', n: 6 },
    hard: { label: 'Hard', n: 8 },
    expert: { label: 'Expert', n: 9 },
    daily: { label: 'Daily', n: 7 }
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
  // cells in the same row or column holding the same number
  function twins(B) {
    var n = B.n, g = B.g, t = [], i, k;
    for (i = 0; i < n * n; i++) {
      var r = Math.floor(i / n), c = i % n, a = [];
      for (k = 0; k < n; k++) {
        if (k !== c && g[r * n + k] === g[i]) a.push(r * n + k);
        if (k !== r && g[k * n + c] === g[i]) a.push(k * n + c);
      }
      t.push(a);
    }
    return t;
  }
  // are all non-shaded cells (v !== 1) connected?
  function connected(n, v) {
    var start = -1, seen = {}, cnt = 0, total = 0, i;
    for (i = 0; i < n * n; i++) if (v[i] !== 1) { total++; if (start < 0) start = i; }
    if (start < 0) return true;
    var st = [start]; seen[start] = 1;
    while (st.length) {
      var x = st.pop(); cnt++;
      var o = orth(n, x);
      for (var k = 0; k < o.length; k++) if (v[o[k]] !== 1 && !seen[o[k]]) { seen[o[k]] = 1; st.push(o[k]); }
    }
    return cnt === total;
  }
  // v: -1 unknown, 0 white, 1 shaded
  function prop(n, T, v) {
    var ch = true, i, k;
    while (ch) {
      ch = false;
      for (i = 0; i < n * n; i++) {
        if (v[i] === 1) {
          var o = orth(n, i);
          for (k = 0; k < o.length; k++) { if (v[o[k]] === 1) return false; if (v[o[k]] < 0) { v[o[k]] = 0; ch = true; } }
        } else if (v[i] === 0) {
          for (k = 0; k < T[i].length; k++) { var x = T[i][k]; if (v[x] === 0) return false; if (v[x] < 0) { v[x] = 1; ch = true; } }
        }
      }
      if (!connected(n, v)) return false;
    }
    return true;
  }
  // { count (0, 1, 2 = "2 or more"), sol, timedOut }
  function solve(B, ms, limit) {
    var n = B.n, T = twins(B), end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0, i;
    var v0 = [];
    for (i = 0; i < n * n; i++) v0.push(T[i].length ? -1 : 0);
    function dfs(v) {
      if (count >= lim || timedOut) return;
      if ((++steps & 15) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!prop(n, T, v)) return;
      var best = v.indexOf(-1);
      if (best < 0) { count++; if (!sol) sol = v.slice(); return; }
      var a = v.slice(); a[best] = 1; dfs(a);
      if (count >= lim || timedOut) return;
      var b = v.slice(); b[best] = 0; dfs(b);
    }
    dfs(v0);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131 + 11), i, k;
    for (var tries = 0; tries < 3000; tries++) {
      // random Latin square: no repeats among the white cells
      var rows = shuffle(Array.from({ length: n }, function (_, x) { return x; }), r), cols = shuffle(rows.slice(), r), sym = shuffle(rows.slice(), r), g = [];
      for (i = 0; i < n * n; i++) g.push(sym[(rows[Math.floor(i / n)] + cols[i % n]) % n] + 1);
      // shaded cells: never touching, whites stay connected
      var v = new Array(n * n).fill(0), want = Math.round(n * n * 0.3), order = shuffle(Array.from({ length: n * n }, function (_, x) { return x; }), r), placed = 0;
      for (k = 0; k < order.length && placed < want; k++) {
        var x = order[k];
        if (orth(n, x).some(function (y) { return v[y]; })) continue;
        v[x] = 1;
        if (connected(n, v)) placed++; else v[x] = 0;
      }
      // every shaded cell repeats a white number in its row or column
      for (i = 0; i < n * n; i++) if (v[i]) {
        var rr = Math.floor(i / n), cc = i % n, opts = [];
        for (k = 0; k < n; k++) { if (!v[rr * n + k]) opts.push(g[rr * n + k]); if (!v[k * n + cc]) opts.push(g[k * n + cc]); }
        g[i] = opts[Math.floor(r() * opts.length)];
      }
      var B = { n: n, g: g }, s = solve(B, 1500);
      if (s.count === 1 && !s.timedOut) return { n: n, g: g, sol: s.sol };
    }
    return null;
  }
  // true when the shading (1 per cell) follows every rule
  function check(B, sh) {
    var n = B.n, i, k;
    for (i = 0; i < n * n; i++) {
      if (sh[i]) { if (orth(n, i).some(function (y) { return sh[y]; })) return false; continue; }
      var r = Math.floor(i / n), c = i % n;
      for (k = 0; k < n; k++) {
        if (k !== c && !sh[r * n + k] && B.g[r * n + k] === B.g[i]) return false;
        if (k !== r && !sh[k * n + c] && B.g[k * n + c] === B.g[i]) return false;
      }
    }
    return connected(n, sh);
  }
  var api = { LEVELS: LEVELS, orth: orth, solve: solve, generate: generate, check: check };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.HitoriCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
