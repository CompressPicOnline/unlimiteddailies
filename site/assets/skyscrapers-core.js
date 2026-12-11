/* Unlimited Dailies - Skyscrapers (Latin square + visibility clues): solver + generator (own code). */
(function (root) {
  'use strict';
  // extra = edge clues added back after the clue set is made minimal (more = easier)
  var LEVELS = {
    easy: { label: 'Easy', n: 4, extra: 4 },
    medium: { label: 'Medium', n: 5, extra: 3 },
    hard: { label: 'Hard', n: 6, extra: 1 },
    expert: { label: 'Expert', n: 7, extra: 0 },
    daily: { label: 'Daily', n: 5, extra: 2 }
  };
  var SIDES = ['t', 'r', 'b', 'l'];
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function bits(m) { var c = 0; while (m) { m &= m - 1; c++; } return c; }
  function lo(m) { for (var x = 1; x < 32; x++) if (m & (1 << x)) return x; return 0; }
  // how many buildings are seen looking along the array
  function seen(a) { var m = 0, c = 0; for (var i = 0; i < a.length; i++) if (a[i] > m) { m = a[i]; c++; } return c; }
  // all orderings of 1..n with the counts seen from both ends, bucketed by clue pair (cached per n)
  var PERMS = {}, BUCKET = {};
  function perms(n) {
    if (PERMS[n]) return PERMS[n];
    var out = [], a = [];
    (function go(used) {
      if (a.length === n) { var p = a.slice(); out.push({ p: p, f: seen(p), b: seen(p.slice().reverse()) }); return; }
      for (var x = 1; x <= n; x++) if (!(used & (1 << x))) { a.push(x); go(used | (1 << x)); a.pop(); }
    })(0);
    return (PERMS[n] = out);
  }
  function bucket(n, f, b) {
    var k = n * 100 + f * 10 + b;
    if (!BUCKET[k]) BUCKET[k] = perms(n).filter(function (q) { return (!f || q.f === f) && (!b || q.b === b); });
    return BUCKET[k];
  }
  // board: { n, giv:[n*n] (0 = empty), t,b:[n] clues above/below each column, l,r:[n] clues left/right of each row (0 = none) }
  // every row/column that has a clue: cells in order from the start clue, plus both clues
  function lines(B) {
    var n = B.n, out = [], i, k, c;
    for (i = 0; i < n; i++) {
      if (B.t[i] || B.b[i]) { c = []; for (k = 0; k < n; k++) c.push(k * n + i); out.push([c, B.t[i], B.b[i]]); }
      if (B.l[i] || B.r[i]) { c = []; for (k = 0; k < n; k++) c.push(i * n + k); out.push([c, B.l[i], B.r[i]]); }
    }
    return out;
  }
  function latinProp(n, d) {
    var ch = true, i, k;
    while (ch) {
      ch = false;
      for (i = 0; i < n * n; i++) if (bits(d[i]) === 1) {
        var r = Math.floor(i / n), c = i % n;
        for (k = 0; k < n; k++) {
          var j = r * n + k; if (j !== i && (d[j] & d[i])) { d[j] &= ~d[i]; if (!d[j]) return false; ch = true; }
          j = k * n + c; if (j !== i && (d[j] & d[i])) { d[j] &= ~d[i]; if (!d[j]) return false; ch = true; }
        }
      }
      for (k = 0; k < n; k++) for (var x = 1; x <= n; x++) {
        var bx = 1 << x, pr = -1, nr = 0, pc = -1, nc = 0;
        for (var t = 0; t < n; t++) { if (d[k * n + t] & bx) { nr++; pr = k * n + t; } if (d[t * n + k] & bx) { nc++; pc = t * n + k; } }
        if (!nr || !nc) return false;
        if (nr === 1 && d[pr] !== bx) { d[pr] = bx; ch = true; }
        if (nc === 1 && d[pc] !== bx) { d[pc] = bx; ch = true; }
      }
    }
    return true;
  }
  // Latin rules + keep only orderings of each clued line that fit its clues and the current options
  function prop(n, d, L) {
    var ch = true;
    while (ch) {
      if (!latinProp(n, d)) return false;
      ch = false;
      for (var k = 0; k < L.length; k++) {
        var cells = L[k][0], list = bucket(n, L[k][1], L[k][2]), u = new Array(n).fill(0), any = false;
        for (var q = 0; q < list.length; q++) {
          var p = list[q].p, ok = true;
          for (var i = 0; i < n; i++) if (!(d[cells[i]] & (1 << p[i]))) { ok = false; break; }
          if (ok) { any = true; for (i = 0; i < n; i++) u[i] |= 1 << p[i]; }
        }
        if (!any) return false;
        for (i = 0; i < n; i++) if ((d[cells[i]] & u[i]) !== d[cells[i]]) { d[cells[i]] &= u[i]; ch = true; }
      }
    }
    return true;
  }
  // { count (0, 1, 2 = "2 or more"), sol, timedOut }
  function solve(B, ms, limit) {
    var n = B.n, L = lines(B), all = 0, end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0, i;
    for (i = 1; i <= n; i++) all |= 1 << i;
    var d0 = [];
    for (i = 0; i < n * n; i++) d0.push(B.giv[i] ? (1 << B.giv[i]) & all : all);
    function dfs(d) {
      if (count >= lim || timedOut) return;
      if ((++steps & 15) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!prop(n, d, L)) return;
      var best = -1, bn = 99;
      for (var i = 0; i < n * n; i++) { var c = bits(d[i]); if (c > 1 && c < bn) { bn = c; best = i; } }
      if (best < 0) { count++; if (!sol) sol = d.map(lo); return; }
      for (var x = 1; x <= n; x++) if (d[best] & (1 << x)) { var e = d.slice(); e[best] = 1 << x; dfs(e); if (count >= lim || timedOut) return; }
    }
    if (d0.indexOf(0) < 0) dfs(d0);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  // a random Latin square (random filling with backtracking, not just shuffled rows)
  function latin(n, r) {
    var all = 0, res = null;
    for (var x = 1; x <= n; x++) all |= 1 << x;
    (function dfs(d) {
      if (res || !latinProp(n, d)) return;
      var best = -1, bn = 99;
      for (var i = 0; i < n * n; i++) { var c = bits(d[i]); if (c > 1 && c < bn) { bn = c; best = i; } }
      if (best < 0) { res = d.map(lo); return; }
      var opts = []; for (x = 1; x <= n; x++) if (d[best] & (1 << x)) opts.push(x);
      shuffle(opts, r).forEach(function (v) { if (res) return; var e = d.slice(); e[best] = 1 << v; dfs(e); });
    })(new Array(n * n).fill(all));
    return res;
  }
  function clues(n, g) {
    var B = { n: n, giv: new Array(n * n).fill(0), t: [], b: [], l: [], r: [] };
    for (var i = 0; i < n; i++) {
      var col = [], row = [];
      for (var k = 0; k < n; k++) { col.push(g[k * n + i]); row.push(g[i * n + k]); }
      B.t.push(seen(col)); B.b.push(seen(col.slice().reverse())); B.l.push(seen(row)); B.r.push(seen(row.slice().reverse()));
    }
    return B;
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131 + 5);
    for (var tries = 0; tries < 20; tries++) {
      var g = latin(n, r), B = clues(n, g), k;
      B.giv = g.slice();
      // remove given numbers first (skyscrapers lean on the edge clues), then edge clues, keeping one answer
      var gs = shuffle(Array.from({ length: n * n }, function (_, i) { return ['giv', i]; }), r), es = [];
      SIDES.forEach(function (s) { for (k = 0; k < n; k++) es.push([s, k]); });
      shuffle(es, r);
      var removed = [], ok = true;
      gs.concat(es).forEach(function (cl) {
        if (!ok) return;
        var old = B[cl[0]][cl[1]]; B[cl[0]][cl[1]] = 0;
        var s = solve(B, 1500);
        if (s.timedOut) { ok = false; return; }
        if (s.count === 1) removed.push([cl, old]); else B[cl[0]][cl[1]] = old;
      });
      if (!ok) continue;
      // easier levels get some edge clues back
      removed = removed.filter(function (x) { return x[0][0] !== 'giv'; });
      shuffle(removed, r);
      for (k = 0; k < L.extra && k < removed.length; k++) B[removed[k][0][0]][removed[k][0][1]] = removed[k][1];
      return { n: n, giv: B.giv, t: B.t, b: B.b, l: B.l, r: B.r, sol: g };
    }
    return null;
  }
  // true when a full grid is a Latin square that keeps every given number and edge clue
  function check(B, vals) {
    var n = B.n, i, j;
    for (i = 0; i < n; i++) {
      var rm = 0, cm = 0;
      for (j = 0; j < n; j++) {
        var a = vals[i * n + j], c = vals[j * n + i];
        if (!(a >= 1 && a <= n) || !(c >= 1 && c <= n) || (rm & (1 << a)) || (cm & (1 << c))) return false;
        rm |= 1 << a; cm |= 1 << c;
      }
    }
    for (i = 0; i < n * n; i++) if (B.giv[i] && B.giv[i] !== vals[i]) return false;
    return lines(B).every(function (ln) {
      var a = ln[0].map(function (x) { return vals[x]; });
      return (!ln[1] || seen(a) === ln[1]) && (!ln[2] || seen(a.reverse()) === ln[2]);
    });
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check, seen: seen, lines: lines };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.SkyscrapersCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
