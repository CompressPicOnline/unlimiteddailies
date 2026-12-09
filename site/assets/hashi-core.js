/* Unlimited Dailies - Hashi (bridges): join numbered islands with straight bridges (own code). */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', n: 7, k: 10 },
    medium: { label: 'Medium', n: 9, k: 16 },
    hard: { label: 'Hard', n: 11, k: 24 },
    expert: { label: 'Expert', n: 13, k: 34 },
    daily: { label: 'Daily', n: 9, k: 16 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  // islands: [{r,c,v}]. Edges join each island to the nearest island right of it and below it.
  function edgesOf(n, isl) {
    var at = {}, edges = [], i, k;
    isl.forEach(function (s, j) { at[s.r * n + s.c] = j; });
    isl.forEach(function (s, j) {
      for (k = s.c + 1; k < n; k++) if ((s.r * n + k) in at) { edges.push({ a: j, b: at[s.r * n + k], h: 1, cells: range(s.r * n + s.c + 1, s.r * n + k, 1) }); break; }
      for (k = s.r + 1; k < n; k++) if ((k * n + s.c) in at) { edges.push({ a: j, b: at[k * n + s.c], h: 0, cells: range((s.r + 1) * n + s.c, k * n + s.c, n) }); break; }
    });
    var on = {};
    edges.forEach(function (e, j) { e.x = []; e.cells.forEach(function (c) { (on[c] = on[c] || []).push(j); }); });
    for (i in on) if (on[i].length === 2) { edges[on[i][0]].x.push(on[i][1]); edges[on[i][1]].x.push(on[i][0]); }
    return edges;
  }
  function range(a, b, s) { var o = []; for (var x = a; x < b; x += s) o.push(x); return o; }
  // Returns { count (0,1,2 = "2 or more"), sol: bridges per edge, edges, timedOut }
  function solve(n, isl, ms, limit) {
    var edges = edgesOf(n, isl), E = edges.length, I = isl.length, inc = [], end = Date.now() + (ms || 3000), lim = limit || 2;
    var count = 0, sol = null, timedOut = false, steps = 0, i;
    for (i = 0; i < I; i++) inc.push([]);
    edges.forEach(function (e, j) { inc[e.a].push(j); inc[e.b].push(j); });
    var lo = new Array(E).fill(0), hi = new Array(E).fill(2);
    function connected(hi) {
      if (I < 2) return true;
      var seen = new Array(I).fill(0), st = [0], got = 1; seen[0] = 1;
      while (st.length) { var x = st.pop(); inc[x].forEach(function (j) { if (!hi[j]) return; var y = edges[j].a === x ? edges[j].b : edges[j].a; if (!seen[y]) { seen[y] = 1; got++; st.push(y); } }); }
      return got === I;
    }
    function prop(lo, hi) {
      var ch = true, j, q;
      while (ch) {
        ch = false;
        for (i = 0; i < I; i++) {
          var o = inc[i], sl = 0, sh = 0, v = isl[i].v;
          for (q = 0; q < o.length; q++) { sl += lo[o[q]]; sh += hi[o[q]]; }
          if (sl > v || sh < v) return false;
          for (q = 0; q < o.length; q++) {
            j = o[q];
            var nl = Math.max(lo[j], v - (sh - hi[j])), nh = Math.min(hi[j], v - (sl - lo[j]));
            if (nl > nh) return false;
            if (nl !== lo[j] || nh !== hi[j]) { sl += nl - lo[j]; sh += nh - hi[j]; lo[j] = nl; hi[j] = nh; ch = true; }
          }
        }
        for (j = 0; j < E; j++) if (lo[j]) for (q = 0; q < edges[j].x.length; q++) { var f = edges[j].x[q]; if (lo[f]) return false; if (hi[f]) { hi[f] = 0; ch = true; } }
      }
      return connected(hi);
    }
    function dfs(lo, hi) {
      if (count >= lim || timedOut) return;
      if ((++steps & 255) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!prop(lo, hi)) return;
      var best = -1, bs = 99;
      for (var j = 0; j < E; j++) if (lo[j] < hi[j]) {
        var s = Math.min(slack(edges[j].a), slack(edges[j].b));
        if (s < bs) { bs = s; best = j; }
      }
      if (best < 0) { count++; if (!sol) sol = lo.slice(); return; }
      for (var v = hi[best]; v >= lo[best]; v--) {
        var l2 = lo.slice(), h2 = hi.slice(); l2[best] = h2[best] = v;
        dfs(l2, h2);
        if (count >= lim || timedOut) return;
      }
      function slack(x) { var t = 0; inc[x].forEach(function (k) { t += hi[k] - lo[k]; }); return t; }
    }
    if (I) dfs(lo, hi);
    return { count: count, sol: sol, edges: edges, timedOut: timedOut };
  }
  // Grow islands from a random start, laying real bridges as we go, then keep the board only if it has exactly one answer.
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131 + 17), D = [[0, 1], [0, -1], [1, 0], [-1, 0]];
    for (var tries = 0; tries < 400; tries++) {
      var cell = new Array(n * n).fill(0), isl = [], br = {}; // cell: 0 empty, -1 bridge, j+1 island j
      var add = function (rr, cc) { isl.push({ r: rr, c: cc, v: 0 }); cell[rr * n + cc] = isl.length; };
      add(Math.floor(r() * n), Math.floor(r() * n));
      for (var at = 0; at < 3000 && isl.length < L.k; at++) {
        var s = isl[Math.floor(r() * isl.length)], d = D[Math.floor(r() * 4)], len = 2 + Math.floor(r() * Math.min(4, n - 2));
        var tr = s.r + d[0] * len, tc = s.c + d[1] * len, ok = tr >= 0 && tc >= 0 && tr < n && tc < n && !cell[tr * n + tc];
        for (var k = 1; ok && k < len; k++) if (cell[(s.r + d[0] * k) * n + s.c + d[1] * k]) ok = false;
        if (ok) D.forEach(function (e) { var y = tr + e[0], x = tc + e[1]; if (y >= 0 && x >= 0 && y < n && x < n && cell[y * n + x] > 0) ok = false; });
        if (!ok) continue;
        var from = cell[s.r * n + s.c] - 1;
        for (k = 1; k < len; k++) cell[(s.r + d[0] * k) * n + s.c + d[1] * k] = -1;
        add(tr, tc);
        br[from + ',' + (isl.length - 1)] = r() < 0.45 ? 2 : 1;
      }
      if (isl.length < L.k) continue;
      for (var key in br) { var p = key.split(','); isl[+p[0]].v += br[key]; isl[+p[1]].v += br[key]; }
      // extra bridges between islands that see each other with a clear path
      var ed = edgesOf(n, isl);
      ed.forEach(function (e) {
        if (br[e.a + ',' + e.b] || br[e.b + ',' + e.a] || r() > 0.35) return;
        if (e.cells.some(function (c) { return cell[c]; })) return;
        var m = r() < 0.3 ? 2 : 1; e.cells.forEach(function (c) { cell[c] = -1; }); isl[e.a].v += m; isl[e.b].v += m;
      });
      var res = solve(n, isl, 400, 2);
      if (res.count === 1 && !res.timedOut) return { n: n, islands: isl, edges: res.edges, sol: res.sol };
    }
    return null;
  }
  // bridges: count per edge. True when every island has its number, no bridges cross and all islands are joined.
  function check(n, isl, edges, b) {
    var t = new Array(isl.length).fill(0);
    for (var j = 0; j < edges.length; j++) {
      if (b[j] < 0 || b[j] > 2) return false;
      t[edges[j].a] += b[j]; t[edges[j].b] += b[j];
      if (b[j]) for (var q = 0; q < edges[j].x.length; q++) if (b[edges[j].x[q]]) return false;
    }
    if (isl.some(function (s, i) { return t[i] !== s.v; })) return false;
    var seen = { 0: 1 }, st = [0], got = 1;
    while (st.length) { var x = st.pop(); edges.forEach(function (e, j) { if (!b[j]) return; var y = e.a === x ? e.b : e.b === x ? e.a : -1; if (y >= 0 && !seen[y]) { seen[y] = 1; got++; st.push(y); } }); }
    return got === isl.length;
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check, edgesOf: edgesOf };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.HashiCore = api;
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.islands ? { id: d.id, r: strip(solve(d.n, d.islands, 8000)) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
  function strip(r) { return { count: r.count, sol: r.sol, timedOut: r.timedOut }; }
})(typeof self !== 'undefined' ? self : this);
