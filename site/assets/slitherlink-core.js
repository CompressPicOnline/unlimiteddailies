/* Unlimited Dailies - Slitherlink (loop puzzle) solver + generator (own code). */
(function (root) {
  'use strict';
  // cells: -1 = no clue, 0..3 = clue. Edges: horizontal (r 0..n, c 0..n-1) first, then vertical (r 0..n-1, c 0..n).
  // extra = clues put back after minimising (more = easier)
  var LEVELS = {
    easy: { label: 'Easy', n: 5, extra: 6 },
    medium: { label: 'Medium', n: 6, extra: 4 },
    hard: { label: 'Hard', n: 8, extra: 2 },
    expert: { label: 'Expert', n: 10, extra: 0 },
    daily: { label: 'Daily', n: 7, extra: 3 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(a, r) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  var cache = {};
  // geometry for an n×n board: edges of each cell, edges at each point, the two points of each edge
  function geo(n) {
    if (cache[n]) return cache[n];
    var H = (n + 1) * n, E = H + n * (n + 1), P = (n + 1) * (n + 1), cellE = [], ptE = [], eP = [], r, c, i;
    for (i = 0; i < P; i++) ptE.push([]);
    for (r = 0; r <= n; r++) for (c = 0; c < n; c++) { i = r * n + c; eP[i] = [r * (n + 1) + c, r * (n + 1) + c + 1]; }
    for (r = 0; r < n; r++) for (c = 0; c <= n; c++) { i = H + r * (n + 1) + c; eP[i] = [r * (n + 1) + c, (r + 1) * (n + 1) + c]; }
    for (i = 0; i < E; i++) { ptE[eP[i][0]].push(i); ptE[eP[i][1]].push(i); }
    for (r = 0; r < n; r++) for (c = 0; c < n; c++) cellE.push([r * n + c, (r + 1) * n + c, H + r * (n + 1) + c, H + r * (n + 1) + c + 1]);
    // for each cell, its 4 corners as [point, edge, edge] (the cell's two edges meeting at that point)
    var cellC = cellE.map(function (e, i) {
      var rr = Math.floor(i / n), cc = i % n, tl = rr * (n + 1) + cc;
      return [[tl, e[0], e[2]], [tl + 1, e[0], e[3]], [tl + n + 1, e[1], e[2]], [tl + n + 2, e[1], e[3]]];
    });
    return (cache[n] = { n: n, H: H, E: E, P: P, cellE: cellE, cellC: cellC, ptE: ptE, eP: eP });
  }
  // v: per edge -1 unknown, 0 empty, 1 line. Returns false on contradiction.
  function prop(G, cells, v) {
    var ch = true, i, j, k;
    while (ch) {
      ch = false;
      for (i = 0; i < cells.length; i++) if (cells[i] >= 0) {
        var e = G.cellE[i], on = 0, un = 0;
        for (j = 0; j < 4; j++) { if (v[e[j]] === 1) on++; else if (v[e[j]] < 0) un++; }
        if (on > cells[i] || on + un < cells[i]) return false;
        if (un && (on === cells[i] || on + un === cells[i])) { for (j = 0; j < 4; j++) if (v[e[j]] < 0) v[e[j]] = on === cells[i] ? 0 : 1; ch = true; }
      }
      // a 1 or 3 whose corner has no way out: its two edges at that corner are both empty (1) or both lines (3)
      for (i = 0; i < cells.length; i++) if (cells[i] === 1 || cells[i] === 3) {
        var ce = G.cellE[i], cr = G.cellC[i];
        for (k = 0; k < 4; k++) {
          var ex = G.ptE[cr[k][0]], free = false;
          for (j = 0; j < ex.length; j++) if (ex[j] !== cr[k][1] && ex[j] !== cr[k][2] && v[ex[j]] !== 0) { free = true; break; }
          if (free) continue;
          var want = cells[i] === 1 ? 0 : 1;
          for (j = 1; j < 3; j++) { var ed = cr[k][j]; if (v[ed] < 0) { v[ed] = want; ch = true; } else if (v[ed] !== want) return false; }
        }
      }
      for (i = 0; i < G.P; i++) {
        var pe = G.ptE[i], o = 0, u = 0;
        for (j = 0; j < pe.length; j++) { if (v[pe[j]] === 1) o++; else if (v[pe[j]] < 0) u++; }
        if (o > 2 || (o === 1 && !u)) return false;
        if (!u) continue;
        if (o === 2 || (o === 0 && u === 1)) { for (j = 0; j < pe.length; j++) if (v[pe[j]] < 0) v[pe[j]] = 0; ch = true; }
        else if (o === 1 && u === 1) { for (j = 0; j < pe.length; j++) if (v[pe[j]] < 0) v[pe[j]] = 1; ch = true; }
      }
      if (ch) continue;
      // loop rule: a closed loop must be the only line; an unknown edge joining two ends of one path closes a loop early
      var par = [], deg = [];
      for (i = 0; i < G.P; i++) { par[i] = i; deg[i] = 0; }
      var find = function (x) { while (par[x] !== x) x = par[x] = par[par[x]]; return x; };
      var nOn = 0;
      for (i = 0; i < G.E; i++) if (v[i] === 1) { nOn++; var a = G.eP[i][0], b = G.eP[i][1]; deg[a]++; deg[b]++; par[find(a)] = find(b); }
      if (!nOn) return true;
      var compEdges = {}, compOpen = {};
      for (i = 0; i < G.E; i++) if (v[i] === 1) { k = find(G.eP[i][0]); compEdges[k] = (compEdges[k] || 0) + 1; }
      for (i = 0; i < G.P; i++) if (deg[i] === 1) compOpen[find(i)] = 1;
      var comps = Object.keys(compEdges);
      for (k = 0; k < comps.length; k++) if (!compOpen[comps[k]]) {
        // a closed loop: everything else must be empty
        if (comps.length > 1) return false;
        for (i = 0; i < G.E; i++) if (v[i] < 0) { v[i] = 0; ch = true; }
        if (ch) break;
      }
      if (ch) continue;
      for (i = 0; i < G.E; i++) if (v[i] < 0) {
        var p = G.eP[i][0], q = G.eP[i][1];
        if (deg[p] === 1 && deg[q] === 1 && find(p) === find(q) && (comps.length > 1 || !closes(G, cells, v, i))) { v[i] = 0; ch = true; }
      }
    }
    return true;
  }
  // would turning edge x on (and every other unknown off) finish a valid answer?
  function closes(G, cells, v, x) {
    for (var i = 0; i < cells.length; i++) if (cells[i] >= 0) {
      var e = G.cellE[i], on = 0;
      for (var j = 0; j < 4; j++) if (v[e[j]] === 1 || e[j] === x) on++;
      if (on !== cells[i]) return false;
    }
    return true;
  }
  // one step of lookahead: an edge whose line (or empty) value leads straight to a contradiction takes the other value
  function probe(G, cells, v) {
    if (!prop(G, cells, v)) return false;
    var again = true;
    while (again) {
      again = false;
      for (var i = 0; i < G.E; i++) if (v[i] < 0) {
        for (var t = 0; t < 2; t++) {
          var w = v.slice(); w[i] = t;
          if (!prop(G, cells, w)) { v[i] = 1 - t; if (!prop(G, cells, v)) return false; again = true; break; }
        }
      }
    }
    return true;
  }
  function pickEdge(G, v) {
    // continue a path end first (fewest choices), otherwise any unknown edge
    var best = -1, bu = 9, i, j;
    for (i = 0; i < G.P; i++) {
      var pe = G.ptE[i], o = 0, u = 0, cand = -1;
      for (j = 0; j < pe.length; j++) { if (v[pe[j]] === 1) o++; else if (v[pe[j]] < 0) { u++; cand = pe[j]; } }
      if (o === 1 && u && u < bu) { bu = u; best = cand; if (u === 2) return best; }
    }
    if (best >= 0) return best;
    for (i = 0; i < G.E; i++) if (v[i] < 0) return i;
    return -1;
  }
  // { count (0, 1, 2 = "2 or more"), sol (0/1 per edge), timedOut }
  // avoid (optional): a known answer; branches try the opposite value first, so a second answer shows up fast
  // maxNodes (optional): stop after this many search nodes instead of a clock, so the generator gives the same board on every device
  function solve(B, ms, limit, avoid, maxNodes) {
    var n = B.n, cells = B.cells, G = geo(n), end = Date.now() + (ms || 2000), lim = limit || 2, count = 0, sol = null, timedOut = false, steps = 0;
    function dfs(v) {
      if (count >= lim || timedOut) return;
      ++steps;
      if (maxNodes ? steps > maxNodes : (steps & 31) === 0 && Date.now() > end) { timedOut = true; return; }
      if (!probe(G, cells, v)) return;
      var x = pickEdge(G, v);
      if (x < 0) { if (check(B, v)) { count++; if (!sol) sol = v.slice(); } return; }
      var first = avoid ? 1 - avoid[x] : 1;
      var a = v.slice(); a[x] = first; dfs(a);
      if (count >= lim || timedOut) return;
      var b = v.slice(); b[x] = 1 - first; dfs(b);
    }
    dfs(new Array(G.E).fill(-1));
    return { count: count, sol: sol, timedOut: timedOut, steps: steps };
  }
  // true when the lines (1 per edge) form exactly one closed loop and match every clue
  function check(B, lines) {
    var G = geo(B.n), i, j, deg = new Array(G.P).fill(0), nOn = 0, start = -1;
    for (i = 0; i < B.cells.length; i++) if (B.cells[i] >= 0) {
      var on = 0; for (j = 0; j < 4; j++) if (lines[G.cellE[i][j]] === 1) on++;
      if (on !== B.cells[i]) return false;
    }
    for (i = 0; i < G.E; i++) if (lines[i] === 1) { nOn++; deg[G.eP[i][0]]++; deg[G.eP[i][1]]++; start = i; }
    if (!nOn) return false;
    for (i = 0; i < G.P; i++) if (deg[i] !== 0 && deg[i] !== 2) return false;
    // walk the loop from one edge and make sure it uses every line
    var seen = {}, len = 0, e = start, p = G.eP[start][1];
    while (!seen[e]) {
      seen[e] = 1; len++;
      var pe = G.ptE[p], nx = -1;
      for (j = 0; j < pe.length; j++) if (pe[j] !== e && lines[pe[j]] === 1) nx = pe[j];
      if (nx < 0) return false;
      p = G.eP[nx][0] === p ? G.eP[nx][1] : G.eP[nx][0]; e = nx;
    }
    return len === nOn;
  }
  // grow a random shape of cells whose border is one simple loop
  function shape(n, r) {
    var N = n * n, ins = new Array(N).fill(0), target = Math.round(N * (0.45 + r() * 0.15)), cnt = 1, fails = 0;
    ins[Math.floor(r() * N)] = 1;
    function nb(i) { var a = [], rr = Math.floor(i / n), c = i % n; if (rr) a.push(i - n); if (rr < n - 1) a.push(i + n); if (c) a.push(i - 1); if (c < n - 1) a.push(i + 1); return a; }
    function ok() {
      // no point where two inside cells meet only at a corner
      for (var rr = 0; rr < n - 1; rr++) for (var c = 0; c < n - 1; c++) {
        var a = ins[rr * n + c], b = ins[rr * n + c + 1], d = ins[(rr + 1) * n + c], e = ins[(rr + 1) * n + c + 1];
        if (a === e && b === d && a !== b) return false;
      }
      // every outside cell reaches the edge of the grid through outside cells (no holes)
      var seen = new Array(N).fill(0), st = [], i, k;
      for (i = 0; i < N; i++) { var R = Math.floor(i / n), C = i % n; if (!ins[i] && (!R || !C || R === n - 1 || C === n - 1)) { seen[i] = 1; st.push(i); } }
      while (st.length) { i = st.pop(); var m = nb(i); for (k = 0; k < m.length; k++) if (!ins[m[k]] && !seen[m[k]]) { seen[m[k]] = 1; st.push(m[k]); } }
      for (i = 0; i < N; i++) if (!ins[i] && !seen[i]) return false;
      return true;
    }
    while (cnt < target && fails < N * 6) {
      var fr = [];
      for (var i = 0; i < N; i++) if (!ins[i] && nb(i).some(function (x) { return ins[x]; })) fr.push(i);
      var x = fr[Math.floor(r() * fr.length)];
      ins[x] = 1;
      if (ok()) cnt++; else { ins[x] = 0; fails++; }
    }
    return ins;
  }
  function generate(level, seed) {
    var L = LEVELS[level], n = L.n, G = geo(n), r = rng(seed * 7919 + n * 131 + 5);
    for (var tries = 0; tries < 40; tries++) {
      var ins = shape(n, r), sol = new Array(G.E).fill(0), i, rr, c;
      // an edge is a line when exactly one of its two sides is inside
      for (rr = 0; rr <= n; rr++) for (c = 0; c < n; c++) { var up = rr ? ins[(rr - 1) * n + c] : 0, dn = rr < n ? ins[rr * n + c] : 0; sol[rr * n + c] = up !== dn ? 1 : 0; }
      for (rr = 0; rr < n; rr++) for (c = 0; c <= n; c++) { var lf = c ? ins[rr * n + c - 1] : 0, rt = c < n ? ins[rr * n + c] : 0; sol[G.H + rr * (n + 1) + c] = lf !== rt ? 1 : 0; }
      var cells = G.cellE.map(function (e) { return sol[e[0]] + sol[e[1]] + sol[e[2]] + sol[e[3]]; });
      var B = { n: n, cells: cells };
      if (!check(B, sol)) continue;
      var s = solve(B, 1e9, 2, sol, 400);
      if (s.count !== 1) continue;
      // remove clues while the answer stays unique (a clue whose check runs long is simply kept; total work is capped)
      var order = shuffle(cells.map(function (_, i) { return i; }), r), removed = [], budget = n * n * 12;
      for (i = 0; i < order.length; i++) {
        var x = order[i], old = cells[x]; cells[x] = -1;
        var t = budget > 0 ? solve(B, 1e9, 2, sol, 60) : { count: 2, steps: 0 };
        budget -= t.steps;
        if (!t.timedOut && t.count === 1) removed.push([x, old]); else cells[x] = old;
      }
      shuffle(removed, r);
      for (i = 0; i < L.extra && i < removed.length; i++) cells[removed[i][0]] = removed[i][1];
      return { n: n, cells: cells, sol: sol };
    }
    return null;
  }
  // SVG drawing shared by the game and solver pages: v = per edge 0 empty, 1 line, 2 cross
  function draw(el, n, cells, v, cellCls, opts) {
    var G = geo(n), S = 10, M = 3, size = n * S + 2 * M, h = '<svg viewBox="0 0 ' + size + ' ' + size + '" role="img" aria-label="' + (opts.label || 'Slitherlink grid') + '">', i, r, c;
    for (i = 0; i < n * n; i++) {
      r = Math.floor(i / n); c = i % n;
      if (opts.cells) h += '<rect class="slcell' + (opts.sel === i ? ' sel' : '') + '" data-c="' + i + '" x="' + (M + c * S) + '" y="' + (M + r * S) + '" width="' + S + '" height="' + S + '"/>';
      if (cells[i] >= 0) h += '<text class="slclue' + (cellCls[i] || '') + '" x="' + (M + c * S + S / 2) + '" y="' + (M + r * S + S / 2) + '">' + cells[i] + '</text>';
    }
    for (i = 0; i < G.E; i++) {
      var a = G.eP[i][0], b = G.eP[i][1], x1 = M + (a % (n + 1)) * S, y1 = M + Math.floor(a / (n + 1)) * S, x2 = M + (b % (n + 1)) * S, y2 = M + Math.floor(b / (n + 1)) * S;
      if (v[i] === 1) h += '<line class="slline" x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '"/>';
      else if (v[i] === 2) { var mx = (x1 + x2) / 2, my = (y1 + y2) / 2; h += '<path class="slx" d="M' + (mx - 1.3) + ' ' + (my - 1.3) + 'l2.6 2.6m0 -2.6l-2.6 2.6"/>'; }
      if (opts.edges) h += '<line class="slhit" data-e="' + i + '" x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '"/>';
    }
    for (i = 0; i < G.P; i++) h += '<circle class="sldot" cx="' + (M + (i % (n + 1)) * S) + '" cy="' + (M + Math.floor(i / (n + 1)) * S) + '" r="0.9"/>';
    el.innerHTML = h + '</svg>';
  }
  var api = { LEVELS: LEVELS, geo: geo, solve: solve, generate: generate, check: check, draw: draw };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.SlitherCore = api;
  // as a Web Worker: build boards off the main thread so the page never freezes
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 8000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
