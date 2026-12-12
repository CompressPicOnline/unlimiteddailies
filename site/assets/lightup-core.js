/* Unlimited Dailies - Light Up (Akari-style) solver + generator (own code). */
(function (root) {
  'use strict';
  // cells: -2 = white, -1 = black without number, 0..4 = black with number. extra = numbers put back after minimising (more = easier)
  var LEVELS = {
    easy: { label: 'Easy', n: 7, extra: 99 },
    medium: { label: 'Medium', n: 8, extra: 3 },
    hard: { label: 'Hard', n: 9, extra: 1 },
    expert: { label: 'Expert', n: 10, extra: 0 },
    daily: { label: 'Daily', n: 8, extra: 2 }
  };
  var W = -2, BLK = -1;
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  // for every white cell: the white cells it sees (same row/column run, itself included); for every number: its white neighbours
  function info(n, cells) {
    var see = [], nb = [], i, r, c, k;
    for (i = 0; i < n * n; i++) {
      r = Math.floor(i / n); c = i % n;
      if (cells[i] === W) {
        var s = [i];
        for (k = c - 1; k >= 0 && cells[r * n + k] === W; k--) s.push(r * n + k);
        for (k = c + 1; k < n && cells[r * n + k] === W; k++) s.push(r * n + k);
        for (k = r - 1; k >= 0 && cells[k * n + c] === W; k--) s.push(k * n + c);
        for (k = r + 1; k < n && cells[k * n + c] === W; k++) s.push(k * n + c);
        see[i] = s;
      } else if (cells[i] >= 0) {
        var m = [];
        if (r > 0 && cells[i - n] === W) m.push(i - n);
        if (r < n - 1 && cells[i + n] === W) m.push(i + n);
        if (c > 0 && cells[i - 1] === W) m.push(i - 1);
        if (c < n - 1 && cells[i + 1] === W) m.push(i + 1);
        nb.push([cells[i], m]);
      }
    }
    return { see: see, nb: nb };
  }
  // v: per cell -1 unknown, 0 no light, 1 light (only white cells used)
  function prop(n, cells, I, v) {
    var ch = true, i, k, j;
    while (ch) {
      ch = false;
      for (k = 0; k < I.nb.length; k++) {
        var want = I.nb[k][0], m = I.nb[k][1], L = 0, U = 0;
        for (j = 0; j < m.length; j++) { if (v[m[j]] === 1) L++; else if (v[m[j]] < 0) U++; }
        if (L > want || L + U < want) return false;
        if (U && (L === want || L + U === want)) { for (j = 0; j < m.length; j++) if (v[m[j]] < 0) { if (!set(m[j], L === want ? 0 : 1)) return false; } ch = true; }
      }
      for (i = 0; i < n * n; i++) if (cells[i] === W) {
        var s = I.see[i], lit = false, cand = -1, nc = 0;
        for (j = 0; j < s.length; j++) { if (v[s[j]] === 1) { lit = true; break; } if (v[s[j]] < 0) { nc++; cand = s[j]; } }
        if (lit) continue;
        if (!nc) return false;
        if (nc === 1) { if (!set(cand, 1)) return false; ch = true; }
      }
    }
    return true;
    function set(x, val) {
      if (v[x] >= 0) return v[x] === val;
      v[x] = val;
      if (val === 1) for (var q = 1; q < I.see[x].length; q++) { var y = I.see[x][q]; if (v[y] === 1) return false; v[y] = 0; }
      return true;
    }
  }
  // { count (0, 1, 2 = "2 or more"), sol (array of 0/1 per cell), timedOut }
  function solve(B, ms, limit) {
    var n = B.n, cells = B.cells, I = info(n, cells), end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0, i;
    var v0 = cells.map(function (x) { return x === W ? -1 : 0; });
    function dfs(v) {
      if (count >= lim || timedOut) return;
      if ((++steps & 15) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!prop(n, cells, I, v)) return;
      // branch on an unknown cell that can light the darkest cell (fewest options)
      var best = -1, bn = 999;
      for (var i = 0; i < n * n; i++) if (cells[i] === W) {
        var s = I.see[i], lit = false, nc = 0, cand = -1;
        for (var j = 0; j < s.length; j++) { if (v[s[j]] === 1) { lit = true; break; } if (v[s[j]] < 0) { nc++; cand = s[j]; } }
        if (!lit && nc < bn) { bn = nc; best = cand; }
      }
      if (best < 0) {
        // everything lit; remaining unknowns are simply dark
        for (i = 0; i < n * n; i++) if (v[i] < 0) v[i] = 0;
        if (!prop(n, cells, I, v)) return;
        count++; if (!sol) sol = v.slice(); return;
      }
      var a = v.slice(); a[best] = 1;
      // placing a light: everything it sees must be dark
      var ok = true; for (var q = 1; q < I.see[best].length; q++) { if (a[I.see[best][q]] === 1) ok = false; a[I.see[best][q]] = 0; }
      if (ok) dfs(a);
      if (count >= lim || timedOut) return;
      var b = v.slice(); b[best] = 0; dfs(b);
    }
    dfs(v0);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 6007 + n * 211 + 3);
    for (var tries = 0; tries < 60; tries++) {
      // black squares with 180° symmetry, about a fifth of the grid
      var cells = new Array(n * n).fill(W), i, k;
      var target = Math.round(n * n * (0.17 + r() * 0.06));
      for (k = 0; k < target * 4 && cells.filter(function (x) { return x !== W; }).length < target; k++) {
        i = Math.floor(r() * n * n); cells[i] = BLK; cells[n * n - 1 - i] = BLK;
      }
      // lights: keep lighting a random dark square until everything is lit
      var I = info(n, cells), lit = new Array(n * n).fill(0), sol = new Array(n * n).fill(0);
      var order = shuffle(Array.from({ length: n * n }, function (_, i) { return i; }), r);
      order.forEach(function (x) { if (cells[x] === W && !lit[x]) { sol[x] = 1; I.see[x].forEach(function (y) { lit[y] = 1; }); } });
      // number every black square, then remove numbers while the answer stays unique
      for (i = 0; i < n * n; i++) if (cells[i] === BLK) {
        var c = 0, rr = Math.floor(i / n), cc = i % n;
        if (rr > 0 && sol[i - n]) c++; if (rr < n - 1 && sol[i + n]) c++; if (cc > 0 && sol[i - 1]) c++; if (cc < n - 1 && sol[i + 1]) c++;
        cells[i] = c;
      }
      var B = { n: n, cells: cells }, s = solve(B, 1500);
      if (s.count !== 1) continue;
      var nums = shuffle(cells.map(function (x, i) { return x >= 0 ? i : -1; }).filter(function (x) { return x >= 0; }), r), removed = [], bad = false;
      nums.forEach(function (x) {
        if (bad) return;
        var old = cells[x]; cells[x] = BLK;
        var t = solve(B, 1500);
        if (t.timedOut) { bad = true; return; }
        if (t.count === 1) removed.push([x, old]); else cells[x] = old;
      });
      if (bad) continue;
      shuffle(removed, r);
      for (k = 0; k < L.extra && k < removed.length; k++) cells[removed[k][0]] = removed[k][1];
      return { n: n, cells: cells, sol: sol };
    }
    return null;
  }
  // true when the lights (1 per cell) light every white square, never see each other and match every number
  function check(B, lights) {
    var n = B.n, cells = B.cells, I = info(n, cells), i, k;
    for (i = 0; i < n * n; i++) if (cells[i] === W) {
      var s = I.see[i], cnt = 0;
      for (k = 0; k < s.length; k++) if (lights[s[k]] === 1) cnt++;
      if (!cnt) return false;
      if (lights[i] === 1 && cnt > 1) return false;
    } else if (lights[i] === 1) return false;
    return I.nb.every(function (q) { return q[1].filter(function (x) { return lights[x] === 1; }).length === q[0]; });
  }
  var api = { LEVELS: LEVELS, W: W, BLK: BLK, info: info, solve: solve, generate: generate, check: check };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.LightUpCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
