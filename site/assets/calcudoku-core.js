/* Unlimited Dailies - Calcudoku (KenKen-style) maths grid: Latin square + cages with a target and operation (own code). */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', n: 4, sizes: [0.12, 0.6, 0.28, 0] },
    medium: { label: 'Medium', n: 5, sizes: [0.08, 0.5, 0.34, 0.08] },
    hard: { label: 'Hard', n: 6, sizes: [0.06, 0.42, 0.38, 0.14] },
    expert: { label: 'Expert', n: 7, sizes: [0.04, 0.36, 0.4, 0.2] },
    daily: { label: 'Daily', n: 5, sizes: [0.08, 0.5, 0.34, 0.08] }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  // does a list of values meet the cage rule?
  function fits(vals, op, t) {
    var i, s;
    if (op === '=') return vals.length === 1 && vals[0] === t;
    if (op === '+') { for (s = 0, i = 0; i < vals.length; i++) s += vals[i]; return s === t; }
    if (op === '×') { for (s = 1, i = 0; i < vals.length; i++) s *= vals[i]; return s === t; }
    var m = Math.max.apply(null, vals), rest = vals.slice(); rest.splice(rest.indexOf(m), 1);
    if (op === '−') { for (s = m, i = 0; i < rest.length; i++) s -= rest[i]; return s === t; }
    if (op === '÷') { for (s = 1, i = 0; i < rest.length; i++) s *= rest[i]; return m % s === 0 && m / s === t; }
    return false;
  }
  // every way to fill one cage (cells in the same row/column must differ)
  function tuples(n, cage) {
    var cells = cage.cells, k = cells.length, out = [], v = [];
    (function rec(i) {
      if (i === k) { if (fits(v, cage.op, cage.t)) out.push(v.slice()); return; }
      for (var x = 1; x <= n; x++) {
        var ok = true;
        for (var j = 0; j < i; j++) if (v[j] === x && (Math.floor(cells[j] / n) === Math.floor(cells[i] / n) || cells[j] % n === cells[i] % n)) { ok = false; break; }
        if (ok) { v[i] = x; rec(i + 1); }
      }
    })(0);
    return out;
  }
  // cages: [{cells:[index], op:'+','−','×','÷','=', t}]. Returns { count (0,1,2 = "2 or more"), sol, timedOut }
  function solve(n, cages, ms, limit) {
    var end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0;
    var rows = [], cols = [], grid = [], done = [], T = cages.map(function (c) { return tuples(n, c); }), i;
    for (i = 0; i < n; i++) { rows.push(0); cols.push(0); }
    for (i = 0; i < n * n; i++) grid.push(0);
    function ok(c, tu) {
      var cells = cages[c].cells;
      for (var j = 0; j < cells.length; j++) { var b = 1 << tu[j]; if ((rows[Math.floor(cells[j] / n)] & b) || (cols[cells[j] % n] & b)) return false; }
      return true;
    }
    function dfs(left) {
      if (count >= lim || timedOut) return;
      if ((++steps & 255) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!left) { count++; if (!sol) sol = grid.slice(); return; }
      var best = -1, bestN = 1e9, c, k, m;
      for (c = 0; c < cages.length; c++) {
        if (done[c]) continue;
        for (m = 0, k = 0; k < T[c].length && m < bestN; k++) if (ok(c, T[c][k])) m++;
        if (m < bestN) { bestN = m; best = c; if (!m) return; }
      }
      var cells = cages[best].cells;
      done[best] = true;
      for (k = 0; k < T[best].length; k++) {
        var tu = T[best][k]; if (!ok(best, tu)) continue;
        for (var j = 0; j < cells.length; j++) { var b = 1 << tu[j]; rows[Math.floor(cells[j] / n)] |= b; cols[cells[j] % n] |= b; grid[cells[j]] = tu[j]; }
        dfs(left - 1);
        for (j = 0; j < cells.length; j++) { b = 1 << tu[j]; rows[Math.floor(cells[j] / n)] &= ~b; cols[cells[j] % n] &= ~b; grid[cells[j]] = 0; }
        if (count >= lim || timedOut) break;
      }
      done[best] = false;
    }
    dfs(cages.length);
    return { count: count, sol: sol, timedOut: timedOut };
  }
  function latin(n, r) {
    var p = shuffle(Array.from({ length: n }, function (_, i) { return i; }), r), q = shuffle(p.slice(), r), s = shuffle(p.slice(), r), g = [];
    for (var i = 0; i < n; i++) for (var j = 0; j < n; j++) g.push(s[(p[i] + q[j]) % n] + 1);
    return g;
  }
  function cagesFor(n, g, L, r) {
    var own = new Array(n * n).fill(-1), order = shuffle(Array.from({ length: n * n }, function (_, i) { return i; }), r), cages = [];
    order.forEach(function (st) {
      if (own[st] >= 0) return;
      var x = r(), size = 1, acc = 0;
      for (var k = 0; k < L.sizes.length; k++) { acc += L.sizes[k]; if (x < acc) { size = k + 1; break; } size = k + 1; }
      var cells = [st]; own[st] = cages.length;
      while (cells.length < size) {
        var nb = [];
        cells.forEach(function (c) {
          var y = Math.floor(c / n), xx = c % n;
          [[y - 1, xx], [y + 1, xx], [y, xx - 1], [y, xx + 1]].forEach(function (p) { if (p[0] >= 0 && p[0] < n && p[1] >= 0 && p[1] < n && own[p[0] * n + p[1]] < 0) nb.push(p[0] * n + p[1]); });
        });
        if (!nb.length) break;
        var pick = nb[Math.floor(r() * nb.length)]; own[pick] = cages.length; cells.push(pick);
      }
      cells.sort(function (a, b) { return a - b; });
      var v = cells.map(function (c) { return g[c]; }), op, t;
      if (cells.length === 1) { op = '='; t = v[0]; }
      else if (cells.length === 2) {
        var hi = Math.max(v[0], v[1]), lo = Math.min(v[0], v[1]), y2 = r();
        if (hi % lo === 0 && y2 < 0.45) { op = '÷'; t = hi / lo; }
        else if (y2 < 0.6) { op = '−'; t = hi - lo; }
        else if (y2 < 0.8) { op = '+'; t = hi + lo; }
        else { op = '×'; t = hi * lo; }
      } else {
        var prod = v.reduce(function (a, b) { return a * b; }, 1);
        if (prod <= 840 && r() < 0.4) { op = '×'; t = prod; } else { op = '+'; t = v.reduce(function (a, b) { return a + b; }, 0); }
      }
      cages.push({ cells: cells, op: op, t: t });
    });
    return cages;
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, r = rng(seed * 104729 + n * 31 + 7), g = latin(n, r);
    for (var tries = 0; tries < 400; tries++) {
      if (tries % 25 === 24) g = latin(n, r);
      var cages = cagesFor(n, g, L, r), s = solve(n, cages, 1500);
      if (s.count === 1 && !s.timedOut) return { n: n, cages: cages, sol: g };
    }
    return null;
  }
  // which cage each cell belongs to
  function owner(n, cages) { var o = new Array(n * n).fill(-1); cages.forEach(function (c, i) { c.cells.forEach(function (x) { o[x] = i; }); }); return o; }
  // true when a filled grid is a Latin square and meets every cage
  function check(n, cages, vals) {
    for (var i = 0; i < n; i++) {
      var rm = 0, cm = 0;
      for (var j = 0; j < n; j++) {
        var a = vals[i * n + j], b = vals[j * n + i];
        if (!(a >= 1 && a <= n) || !(b >= 1 && b <= n) || (rm & (1 << a)) || (cm & (1 << b))) return false;
        rm |= 1 << a; cm |= 1 << b;
      }
    }
    return cages.every(function (c) { return fits(c.cells.map(function (x) { return vals[x]; }), c.op, c.t); });
  }
  var api = { LEVELS: LEVELS, solve: solve, generate: generate, check: check, fits: fits, owner: owner };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.CalcudokuCore = api;
})(typeof self !== 'undefined' ? self : this);
