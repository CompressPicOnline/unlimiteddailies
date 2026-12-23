/* Unlimited Dailies - Suguru (Tectonic-style) region number puzzle (own code).
   Rules: a region of k squares holds 1..k once each; equal numbers never touch, not even diagonally. */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', n: 5, extra: 0.3 },
    medium: { label: 'Medium', n: 6, extra: 0.12 },
    hard: { label: 'Hard', n: 7, extra: 0 },
    expert: { label: 'Expert', n: 8, extra: 0 },
    daily: { label: 'Daily', n: 6, extra: 0.12 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  // the up to 8 squares around square i (king moves)
  function around(w, h) {
    var out = [];
    for (var i = 0; i < w * h; i++) {
      var y = Math.floor(i / w), x = i % w, l = [];
      for (var dy = -1; dy <= 1; dy++) for (var dx = -1; dx <= 1; dx++) {
        if (!dx && !dy) continue;
        var yy = y + dy, xx = x + dx;
        if (yy >= 0 && yy < h && xx >= 0 && xx < w) l.push(yy * w + xx);
      }
      out.push(l);
    }
    return out;
  }
  // reg: region id per square; giv: given number per square (0 = empty).
  // Returns { count (0, 1, 2 = "2 or more"), sol, aborted } – node-limited so every device gets the same result.
  function solve(w, h, reg, giv, limit, maxNodes) {
    var N = w * h, nb = around(w, h), lim = limit || 2, cap = maxNodes || 200000, nodes = 0, count = 0, sol = null, aborted = false;
    var size = {}, cells = {}, i;
    for (i = 0; i < N; i++) { size[reg[i]] = (size[reg[i]] || 0) + 1; (cells[reg[i]] = cells[reg[i]] || []).push(i); }
    var ids = Object.keys(cells);
    var v = new Array(N).fill(0);
    function cand(c) {
      var m = ((1 << (size[reg[c]] + 1)) - 2), k, l = cells[reg[c]];
      for (k = 0; k < l.length; k++) if (v[l[k]]) m &= ~(1 << v[l[k]]);
      l = nb[c];
      for (k = 0; k < l.length; k++) if (v[l[k]]) m &= ~(1 << v[l[k]]);
      return m;
    }
    function bits(m) { var c = 0; while (m) { m &= m - 1; c++; } return c; }
    for (i = 0; i < N; i++) if (giv[i]) {
      if (giv[i] > size[reg[i]] || !(cand(i) & (1 << giv[i]))) return { count: 0, sol: null, aborted: false };
      v[i] = giv[i];
    }
    function dfs() {
      if (count >= lim || aborted) return;
      if (++nodes > cap) { aborted = true; return; }
      var best = -1, bm = 0, bn = 99, c, m, k, x;
      for (c = 0; c < N; c++) if (!v[c]) {
        m = cand(c); k = bits(m);
        if (!k) return;
        if (k < bn) { bn = k; best = c; bm = m; if (k === 1) break; }
      }
      if (best < 0) { count++; if (!sol) sol = v.slice(); return; }
      if (bn > 1) { // hidden single: a number with only one place left in its region
        for (var r = 0; r < ids.length; r++) {
          var l = cells[ids[r]], s = size[ids[r]];
          for (x = 1; x <= s; x++) {
            var spot = -1, n2 = 0, have = false;
            for (k = 0; k < l.length; k++) { if (v[l[k]] === x) { have = true; break; } if (!v[l[k]] && (cand(l[k]) & (1 << x))) { n2++; spot = l[k]; } }
            if (have) continue;
            if (!n2) return;
            if (n2 === 1) { best = spot; bm = 1 << x; bn = 1; break; }
          }
          if (bn === 1) break;
        }
      }
      for (x = 1; x <= 9; x++) if (bm & (1 << x)) {
        v[best] = x; dfs(); v[best] = 0;
        if (count >= lim || aborted) return;
      }
    }
    dfs();
    return { count: count, sol: sol, aborted: aborted };
  }
  // split an n×n grid into regions of 1–5 squares (mostly 4–5)
  function regions(n, r) {
    var N = n * n, reg = new Array(N).fill(-1), order = shuffle(Array.from({ length: N }, function (_, i) { return i; }), r), id = 0, sz = [];
    function free(c) {
      var y = Math.floor(c / n), x = c % n, o = [];
      if (y > 0 && reg[c - n] < 0) o.push(c - n); if (y < n - 1 && reg[c + n] < 0) o.push(c + n);
      if (x > 0 && reg[c - 1] < 0) o.push(c - 1); if (x < n - 1 && reg[c + 1] < 0) o.push(c + 1);
      return o;
    }
    order.forEach(function (st) {
      if (reg[st] >= 0) return;
      var want = r() < 0.6 ? 5 : r() < 0.7 ? 4 : 3, l = [st]; reg[st] = id;
      while (l.length < want) {
        var o = []; l.forEach(function (c) { o = o.concat(free(c)); });
        if (!o.length) break;
        var p = o[Math.floor(r() * o.length)]; reg[p] = id; l.push(p);
      }
      sz.push(l.length); id++;
    });
    // merge tiny regions into a small neighbour where possible (keeps singles rare)
    for (var c = 0; c < N; c++) {
      var a = reg[c]; if (sz[a] > 2) continue;
      var y = Math.floor(c / n), x = c % n, opts = [];
      [[y - 1, x], [y + 1, x], [y, x - 1], [y, x + 1]].forEach(function (p) { if (p[0] >= 0 && p[0] < n && p[1] >= 0 && p[1] < n) { var b = reg[p[0] * n + p[1]]; if (b !== a && sz[a] + sz[b] <= 5) opts.push(b); } });
      if (opts.length) { var b = opts[Math.floor(r() * opts.length)]; for (var k = 0; k < N; k++) if (reg[k] === a) reg[k] = b; sz[b] += sz[a]; sz[a] = 0; }
    }
    // renumber 0..m-1 in reading order
    var map = {}, m = 0; for (c = 0; c < N; c++) { if (!(reg[c] in map)) map[reg[c]] = m++; reg[c] = map[reg[c]]; }
    return reg;
  }
  // random full answer for a region layout (shuffled search)
  function fill(n, reg, r) {
    var N = n * n, nb = around(n, n), size = {}, cells = {}, v = new Array(N).fill(0), nodes = 0, i;
    for (i = 0; i < N; i++) { size[reg[i]] = (size[reg[i]] || 0) + 1; (cells[reg[i]] = cells[reg[i]] || []).push(i); }
    var order = shuffle(Array.from({ length: N }, function (_, i) { return i; }), r);
    function opts(c) {
      var o = [], x, k, ok;
      for (x = 1; x <= size[reg[c]]; x++) {
        ok = true;
        for (k = 0; k < cells[reg[c]].length && ok; k++) if (v[cells[reg[c]][k]] === x) ok = false;
        for (k = 0; k < nb[c].length && ok; k++) if (v[nb[c][k]] === x) ok = false;
        if (ok) o.push(x);
      }
      return shuffle(o, r);
    }
    function dfs() {
      if (++nodes > 20000) return false;
      var best = -1, bo = null;
      for (var k = 0; k < N; k++) { var c = order[k]; if (v[c]) continue; var o = opts(c); if (!o.length) return false; if (!bo || o.length < bo.length) { bo = o; best = c; if (o.length === 1) break; } }
      if (best < 0) return true;
      for (var j = 0; j < bo.length; j++) { v[best] = bo[j]; if (dfs()) return true; }
      v[best] = 0; return false;
    }
    return dfs() ? v : null;
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, N = n * n, r = rng(seed * 7919 + n * 131 + 3);
    for (var tries = 0; tries < 200; tries++) {
      var reg = regions(n, r), sol = fill(n, reg, r);
      if (!sol) continue;
      var giv = sol.slice(), order = shuffle(Array.from({ length: N }, function (_, i) { return i; }), r), removed = [];
      for (var k = 0; k < N; k++) {
        var c = order[k], keep = giv[c]; giv[c] = 0;
        var s = solve(n, n, reg, giv, 2, 20000);
        if (s.count !== 1 || s.aborted) giv[c] = keep; else removed.push(c);
      }
      // easier levels give some numbers back
      var back = Math.round(removed.length * L.extra);
      for (k = 0; k < back; k++) giv[removed[k]] = sol[removed[k]];
      return { n: n, reg: reg, giv: giv, sol: sol };
    }
    return null;
  }
  // true when a filled grid follows every rule
  function check(w, h, reg, vals) {
    var N = w * h, nb = around(w, h), size = {}, seen = {}, i;
    for (i = 0; i < N; i++) size[reg[i]] = (size[reg[i]] || 0) + 1;
    for (i = 0; i < N; i++) {
      var x = vals[i], key = reg[i] + ':' + x;
      if (!(x >= 1 && x <= size[reg[i]]) || seen[key]) return false;
      seen[key] = 1;
      for (var k = 0; k < nb[i].length; k++) if (vals[nb[i][k]] === x) return false;
    }
    return true;
  }
  // squares that break a rule right now (repeat in a region, touching equal numbers, number too big)
  function clashes(w, h, reg, vals) {
    var N = w * h, nb = around(w, h), size = {}, b = {}, i, j;
    for (i = 0; i < N; i++) size[reg[i]] = (size[reg[i]] || 0) + 1;
    for (i = 0; i < N; i++) if (vals[i]) {
      if (vals[i] > size[reg[i]]) b[i] = 1;
      for (j = 0; j < nb[i].length; j++) if (vals[nb[i][j]] === vals[i]) b[i] = 1;
      for (j = 0; j < N; j++) if (j !== i && reg[j] === reg[i] && vals[j] === vals[i]) b[i] = 1;
    }
    return b;
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check, clashes: clashes };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.SuguruCore = api;
  // as a Web Worker: build boards / run the solver off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.reg ? { id: d.id, r: solve(d.w, d.h, d.reg, d.giv, 2, 3000000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
