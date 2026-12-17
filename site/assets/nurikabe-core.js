/* Unlimited Dailies - Nurikabe (islands-and-sea) solver + generator (own code). */
(function (root) {
  'use strict';
  // board: { n, c: clue per cell (0 = none) }; sol: 1 = sea (shaded), 0 = island
  var LEVELS = {
    easy: { label: 'Easy', n: 5, max: 4 },
    medium: { label: 'Medium', n: 7, max: 5 },
    hard: { label: 'Hard', n: 9, max: 5 },
    expert: { label: 'Expert', n: 10, max: 5 },
    daily: { label: 'Daily', n: 7, max: 5 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  var OC = {};
  function orth(n, i) {
    var key = n * 1000 + i; if (OC[key]) return OC[key];
    var r = Math.floor(i / n), c = i % n, o = [];
    if (r > 0) o.push(i - n); if (r < n - 1) o.push(i + n); if (c > 0) o.push(i - 1); if (c < n - 1) o.push(i + 1);
    return (OC[key] = o);
  }
  // connected groups of cells where ok(i) is true -> { id: cell->group, g: [[cells]] }
  function groups(n, ok) {
    var id = new Array(n * n).fill(-1), g = [], i;
    for (i = 0; i < n * n; i++) if (ok(i) && id[i] < 0) {
      var cur = [i], st = [i]; id[i] = g.length;
      while (st.length) { var x = st.pop(), o = orth(n, x); for (var k = 0; k < o.length; k++) if (ok(o[k]) && id[o[k]] < 0) { id[o[k]] = g.length; cur.push(o[k]); st.push(o[k]); } }
      g.push(cur);
    }
    return { id: id, g: g };
  }
  function block2(n, f) { // any 2x2 where f is true on all four?
    for (var r = 0; r < n - 1; r++) for (var c = 0; c < n - 1; c++) { var i = r * n + c; if (f(i) && f(i + 1) && f(i + n) && f(i + n + 1)) return i; }
    return -1;
  }
  // full check of a shading (1 = sea)
  function check(B, sh) {
    var n = B.n, c = B.c;
    if (block2(n, function (i) { return sh[i] === 1; }) >= 0) return false;
    var sea = groups(n, function (i) { return sh[i] === 1; });
    if (sea.g.length > 1) return false;
    var isl = groups(n, function (i) { return sh[i] !== 1; });
    for (var k = 0; k < isl.g.length; k++) {
      var cl = isl.g[k].filter(function (i) { return c[i]; });
      if (cl.length !== 1 || c[cl[0]] !== isl.g[k].length) return false;
    }
    return true;
  }
  // v: -1 unknown, 0 island, 1 sea. Returns false on contradiction.
  function prop(n, c, v) {
    var N = n * n, ch = true, i, k;
    while (ch) {
      ch = false;
      // 2x2 rule
      for (var r = 0; r < n - 1; r++) for (var cc = 0; cc < n - 1; cc++) {
        var q = [r * n + cc, r * n + cc + 1, (r + 1) * n + cc, (r + 1) * n + cc + 1], s = 0, u = -1;
        for (k = 0; k < 4; k++) { if (v[q[k]] === 1) s++; else if (v[q[k]] < 0) u = q[k]; }
        if (s === 4) return false;
        if (s === 3 && u >= 0) { v[u] = 0; ch = true; }
      }
      // island groups (known island cells)
      var W = groups(n, function (x) { return v[x] === 0; }), own = new Array(W.g.length).fill(0), size = [];
      for (k = 0; k < W.g.length; k++) {
        var cnt = 0, g = W.g[k];
        for (var j = 0; j < g.length; j++) if (c[g[j]]) { cnt++; own[k] = c[g[j]]; }
        if (cnt > 1) return false;
        size.push(g.length);
        if (own[k] && g.length > own[k]) return false;
        var open = [];
        for (j = 0; j < g.length; j++) { var o = orth(n, g[j]); for (var t = 0; t < o.length; t++) if (v[o[t]] < 0 && open.indexOf(o[t]) < 0) open.push(o[t]); }
        if (own[k] && g.length === own[k]) { for (t = 0; t < open.length; t++) { v[open[t]] = 1; ch = true; } }
        else if (!open.length) return false; // closed island that is too small or has no number
        else if (open.length === 1) { v[open[0]] = 0; ch = true; }
        if (ch) break; // groups changed: recompute
      }
      if (ch) continue;
      // unknown cell touching two different numbered islands -> sea
      for (i = 0; i < N; i++) if (v[i] < 0) {
        var o2 = orth(n, i), seen = -1;
        for (k = 0; k < o2.length; k++) { var gid = W.id[o2[k]]; if (gid >= 0 && own[gid]) { if (seen >= 0 && seen !== gid) { v[i] = 1; ch = true; break; } seen = gid; } }
      }
      if (ch) continue;
      // reachability: each numbered island grows through unknown cells within its budget
      var reach = new Uint8Array(N);
      for (k = 0; k < W.g.length; k++) {
        var gk = W.g[k];
        if (!own[k]) continue;
        var budget = own[k] - gk.length, cost = {}, bk = [gk.slice()];
        for (j = 0; j < gk.length; j++) { cost[gk[j]] = 0; reach[gk[j]] = 1; }
        for (var d = 0; d <= budget; d++) {
          var fr = bk[d] || [];
          for (j = 0; j < fr.length; j++) {
            if (cost[fr[j]] !== d) continue;
            var o3 = orth(n, fr[j]);
            for (t = 0; t < o3.length; t++) {
              var y = o3[t];
              if (v[y] === 1 || cost[y] !== undefined) continue;
              var gy = W.id[y];
              if (gy >= 0 && own[gy]) continue;
              // cannot step next to another numbered island
              var bad = false, o4 = orth(n, y);
              for (var z = 0; z < o4.length; z++) { var gz = W.id[o4[z]]; if (gz >= 0 && gz !== k && own[gz]) { bad = true; break; } }
              if (bad) continue;
              var cells = gy >= 0 ? W.g[gy] : [y], nd = d + cells.length;
              if (nd > budget) continue;
              for (var q2 = 0; q2 < cells.length; q2++) { if (cost[cells[q2]] === undefined || cost[cells[q2]] > nd) { cost[cells[q2]] = nd; reach[cells[q2]] = 1; (bk[nd] = bk[nd] || []).push(cells[q2]); } }
            }
          }
        }
      }
      for (i = 0; i < N; i++) {
        if (reach[i]) continue;
        if (v[i] === 0) return false;
        if (v[i] < 0) { v[i] = 1; ch = true; }
      }
      if (ch) continue;
      // sea must stay connectable
      var S = groups(n, function (x) { return v[x] !== 0; }), sid = -1;
      for (i = 0; i < N; i++) if (v[i] === 1) { if (sid < 0) sid = S.id[i]; else if (S.id[i] !== sid) return false; }
    }
    return true;
  }
  // { count (0, 1, 2 = "2 or more"), sol, timedOut }
  function solve(B, ms, limit) {
    var n = B.n, c = B.c, end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, sols = [], timedOut = false, steps = 0, i;
    var v0 = [];
    for (i = 0; i < n * n; i++) v0.push(c[i] ? 0 : -1);
    function pick(v) { // unknown cell next to an unfinished island first
      var best = -1;
      for (var x = 0; x < v.length; x++) if (v[x] < 0) {
        if (best < 0) best = x;
        var o = orth(n, x);
        for (var k = 0; k < o.length; k++) if (v[o[k]] === 0) return x;
      }
      return best;
    }
    function dfs(v) {
      if (count >= lim || timedOut) return;
      if ((++steps & 7) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!prop(n, c, v)) return;
      var best = pick(v);
      if (best < 0) { if (check(B, v)) { count++; sols.push(v.slice()); if (!sol) sol = v.slice(); } return; }
      var a = v.slice(); a[best] = 0; dfs(a);
      if (count >= lim || timedOut) return;
      var b = v.slice(); b[best] = 1; dfs(b);
    }
    dfs(v0);
    return { count: count, sol: sol, sols: sols, timedOut: timedOut };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  // random valid layout: start all sea, open island squares until no 2x2 sea is left
  function layout(n, max, r) {
    var N = n * n, v = new Array(N).fill(1), isl = new Array(N).fill(-1), sizes = [], i, k;
    function seaOk() { var S = groups(n, function (x) { return v[x] === 1; }); return S.g.length <= 1; }
    function tryOpen(x) {
      if (v[x] !== 1) return false;
      var ids = [];
      orth(n, x).forEach(function (y) { if (isl[y] >= 0 && ids.indexOf(isl[y]) < 0) ids.push(isl[y]); });
      if (ids.length > 1) return false;
      if (ids.length === 1 && sizes[ids[0]] >= max) return false;
      v[x] = 0;
      if (!seaOk()) { v[x] = 1; return false; }
      if (ids.length) { isl[x] = ids[0]; sizes[ids[0]]++; } else { isl[x] = sizes.length; sizes.push(1); }
      return true;
    }
    // grow a few islands at random first, for variety
    var seeds = Math.max(2, Math.round(N / 9));
    for (k = 0; k < seeds; k++) {
      var s = Math.floor(r() * N); if (!tryOpen(s)) continue;
      var target = 1 + Math.floor(r() * max), id = isl[s];
      for (var t = 0; t < 30 && sizes[id] < target; t++) {
        var cells = []; for (i = 0; i < N; i++) if (isl[i] === id) cells.push(i);
        var from = cells[Math.floor(r() * cells.length)], o = orth(n, from), y = o[Math.floor(r() * o.length)];
        tryOpen(y);
      }
    }
    for (var guard = 0; guard < 400; guard++) {
      var bl = block2(n, function (x) { return v[x] === 1; });
      if (bl < 0) break;
      var q = shuffle([bl, bl + 1, bl + n, bl + n + 1], r), done = false;
      for (k = 0; k < 4 && !done; k++) done = tryOpen(q[k]);
      if (!done) return null;
    }
    if (block2(n, function (x) { return v[x] === 1; }) >= 0) return null;
    return { v: v, isl: isl, sizes: sizes };
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 7919 + n * 131 + 17);
    for (var tries = 0; tries < 400; tries++) {
      var lay = layout(n, L.max, r);
      if (!lay) continue;
      var c = new Array(n * n).fill(0), v = lay.v, isl = lay.isl, i;
      for (var id = 0; id < lay.sizes.length; id++) {
        var cells = []; for (i = 0; i < n * n; i++) if (isl[i] === id) cells.push(i);
        c[cells[Math.floor(r() * cells.length)]] = cells.length;
      }
      // repair: while a second answer exists, move a clue onto a square that answer leaves as sea
      for (var rep = 0; rep < 25; rep++) {
        var B = { n: n, c: c }, s = solve(B, 1500);
        if (s.timedOut || !s.count) break;
        if (s.count === 1) return { n: n, c: c, sol: s.sol };
        var alt = s.sols[0].join() === v.join() ? s.sols[1] : s.sols[0], opts = [], ones = [];
        for (i = 0; i < n * n; i++) {
          if (v[i] === 0 && alt[i] === 1) opts.push(i);
          // a sea square that answer fills: a new "1" island there (if the sea stays whole) rules it out
          if (v[i] === 1 && alt[i] === 0 && orth(n, i).every(function (y) { return v[y] === 1; })) ones.push(i);
        }
        var d;
        if (ones.length && r() < 0.6) {
          d = ones[Math.floor(r() * ones.length)]; v[d] = 0;
          if (groups(n, function (x) { return v[x] === 1; }).g.length === 1) { c[d] = 1; isl[d] = lay.sizes.length; lay.sizes.push(1); continue; }
          v[d] = 1;
        }
        if (!opts.length) break;
        d = opts[Math.floor(r() * opts.length)];
        for (i = 0; i < n * n; i++) if (isl[i] === isl[d] && c[i]) { c[d] = c[i]; c[i] = 0; break; }
      }
    }
    return null;
  }
  var api = { LEVELS: LEVELS, orth: orth, solve: solve, generate: generate, check: check };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.NurikabeCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
