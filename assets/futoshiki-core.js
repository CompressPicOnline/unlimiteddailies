/* Unlimited Dailies - Futoshiki (inequality Latin square): solver + generator (own code). */
(function (root) {
  'use strict';
  // extra = clues added back after the clue set is made minimal (more = easier)
  var LEVELS = {
    easy: { label: 'Easy', n: 4, extra: 4 },
    medium: { label: 'Medium', n: 5, extra: 3 },
    hard: { label: 'Hard', n: 6, extra: 2 },
    expert: { label: 'Expert', n: 7, extra: 0 },
    daily: { label: 'Daily', n: 5, extra: 2 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function bits(m) { var c = 0; while (m) { m &= m - 1; c++; } return c; }
  function lo(m) { for (var x = 1; x < 32; x++) if (m & (1 << x)) return x; return 0; }
  function hi(m) { for (var x = 31; x > 0; x--) if (m & (1 << x)) return x; return 0; }
  // board: { n, giv:[n*n] 0 = empty, h:[n*(n-1)] sign between (r,c) and (r,c+1), v:[n*(n-1)] sign between (r,c) and (r+1,c); 1 = '<', 2 = '>', 0 = none }
  // list of pairs [smaller, bigger]
  function pairs(b) {
    var n = b.n, out = [], r, c, s;
    for (r = 0; r < n; r++) for (c = 0; c < n - 1; c++) { s = b.h[r * (n - 1) + c]; if (s) out.push(s === 1 ? [r * n + c, r * n + c + 1] : [r * n + c + 1, r * n + c]); }
    for (r = 0; r < n - 1; r++) for (c = 0; c < n; c++) { s = b.v[r * n + c]; if (s) out.push(s === 1 ? [r * n + c, (r + 1) * n + c] : [(r + 1) * n + c, r * n + c]); }
    return out;
  }
  // shrink domains until nothing changes; false if a square has no option left
  function prop(n, d, P) {
    var ch = true, i, k, m;
    while (ch) {
      ch = false;
      for (i = 0; i < n * n; i++) if (bits(d[i]) === 1) {
        var r = Math.floor(i / n), c = i % n;
        for (k = 0; k < n; k++) {
          var j = r * n + k; if (j !== i && (d[j] & d[i])) { d[j] &= ~d[i]; if (!d[j]) return false; ch = true; }
          j = k * n + c; if (j !== i && (d[j] & d[i])) { d[j] &= ~d[i]; if (!d[j]) return false; ch = true; }
        }
      }
      // hidden singles: a number with only one place left in a row or column
      for (k = 0; k < n; k++) for (var x = 1; x <= n; x++) {
        var bx = 1 << x, pr = -1, nr = 0, pc = -1, nc = 0;
        for (var t = 0; t < n; t++) { if (d[k * n + t] & bx) { nr++; pr = k * n + t; } if (d[t * n + k] & bx) { nc++; pc = t * n + k; } }
        if (!nr || !nc) return false;
        if (nr === 1 && d[pr] !== bx) { d[pr] = bx; ch = true; }
        if (nc === 1 && d[pc] !== bx) { d[pc] = bx; ch = true; }
      }
      for (k = 0; k < P.length; k++) {
        var a = P[k][0], b = P[k][1], mb = hi(d[b]), ma = lo(d[a]);
        m = d[a] & ((1 << mb) - 1); if (m !== d[a]) { d[a] = m; if (!m) return false; ch = true; }
        m = d[b] & ~((2 << ma) - 1); if (m !== d[b]) { d[b] = m; if (!m) return false; ch = true; }
      }
    }
    return true;
  }
  // { count (0, 1, 2 = "2 or more"), sol, timedOut }
  function solve(b, ms, limit) {
    var n = b.n, P = pairs(b), all = 0, end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0, i;
    for (i = 1; i <= n; i++) all |= 1 << i;
    var d0 = [];
    for (i = 0; i < n * n; i++) d0.push(b.giv[i] ? (1 << b.giv[i]) & all : all);
    function dfs(d) {
      if (count >= lim || timedOut) return;
      if ((++steps & 63) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!prop(n, d, P)) return;
      var best = -1, bn = 99;
      for (var i = 0; i < n * n; i++) { var c = bits(d[i]); if (c > 1 && c < bn) { bn = c; best = i; } }
      if (best < 0) { count++; if (!sol) sol = d.map(lo); return; }
      for (var x = 1; x <= n; x++) if (d[best] & (1 << x)) { var e = d.slice(); e[best] = 1 << x; dfs(e); if (count >= lim || timedOut) return; }
    }
    if (d0.indexOf(0) < 0) dfs(d0);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  function latin(n, r) {
    var p = shuffle(Array.from({ length: n }, function (_, i) { return i; }), r), q = shuffle(p.slice(), r), s = shuffle(p.slice(), r), g = [];
    for (var i = 0; i < n; i++) for (var j = 0; j < n; j++) g.push(s[(p[i] + q[j]) % n] + 1);
    return g;
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131 + 3);
    for (var tries = 0; tries < 20; tries++) {
      var g = latin(n, r), b = { n: n, giv: g.slice(), h: [], v: [] }, rr, c, clues = [], k;
      for (rr = 0; rr < n; rr++) for (c = 0; c < n - 1; c++) b.h.push(g[rr * n + c] < g[rr * n + c + 1] ? 1 : 2);
      for (rr = 0; rr < n - 1; rr++) for (c = 0; c < n; c++) b.v.push(g[rr * n + c] < g[(rr + 1) * n + c] ? 1 : 2);
      // remove givens first (futoshiki leans on the signs), then signs, keeping exactly one answer
      var gs = shuffle(Array.from({ length: n * n }, function (_, i) { return ['giv', i]; }), r), ss = [];
      for (k = 0; k < b.h.length; k++) ss.push(['h', k]);
      for (k = 0; k < b.v.length; k++) ss.push(['v', k]);
      shuffle(ss, r);
      var removed = [], ok = true;
      gs.concat(ss).forEach(function (cl) {
        if (!ok) return;
        var old = b[cl[0]][cl[1]]; b[cl[0]][cl[1]] = 0;
        var s = solve(b, 800);
        if (s.timedOut) { ok = false; return; }
        if (s.count === 1) removed.push([cl, old]); else b[cl[0]][cl[1]] = old;
      });
      if (!ok) continue;
      // add some clues back for easier levels (prefer signs so the puzzle stays a futoshiki)
      shuffle(removed, r).sort(function (x, y) { return (x[0][0] === 'giv') - (y[0][0] === 'giv'); });
      for (k = 0; k < L.extra && k < removed.length; k++) b[removed[k][0][0]][removed[k][0][1]] = removed[k][1];
      return { n: n, giv: b.giv, h: b.h, v: b.v, sol: g };
    }
    return null;
  }
  // true when a full grid is a Latin square that keeps every given and sign
  function check(b, vals) {
    var n = b.n, i, j;
    for (i = 0; i < n; i++) {
      var rm = 0, cm = 0;
      for (j = 0; j < n; j++) {
        var a = vals[i * n + j], c = vals[j * n + i];
        if (!(a >= 1 && a <= n) || !(c >= 1 && c <= n) || (rm & (1 << a)) || (cm & (1 << c))) return false;
        rm |= 1 << a; cm |= 1 << c;
      }
    }
    for (i = 0; i < n * n; i++) if (b.giv[i] && b.giv[i] !== vals[i]) return false;
    return pairs(b).every(function (p) { return vals[p[0]] < vals[p[1]]; });
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check, pairs: pairs };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.FutoshikiCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
