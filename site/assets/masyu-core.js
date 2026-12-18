/* Unlimited Dailies - Masyu (pearl loop) solver + generator (own code). */
(function (root) {
  'use strict';
  // board: { n, c: per cell 0 none / 1 white pearl / 2 black pearl }; sol: per edge 1 = loop passes
  // edges: horizontal (r,c)-(r,c+1) id r*(n-1)+c, then vertical (r,c)-(r+1,c) id n*(n-1)+r*n+c
  var LEVELS = {
    easy: { label: 'Easy', n: 6, keep: 0.45 },
    medium: { label: 'Medium', n: 7, keep: 0.25 },
    hard: { label: 'Hard', n: 8, keep: 0 },
    expert: { label: 'Expert', n: 10, keep: 0 },
    daily: { label: 'Daily', n: 7, keep: 0.15 }
  };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  var GC = {};
  // geometry: nb[i*4+d] neighbour cell, ed[i*4+d] edge (d: 0 up, 1 right, 2 down, 3 left), ea/eb edge ends
  function geo(n) {
    if (GC[n]) return GC[n];
    var H = n * (n - 1), E = 2 * H, nb = new Int16Array(n * n * 4).fill(-1), ed = new Int16Array(n * n * 4).fill(-1), ea = [], eb = [], r, c;
    for (r = 0; r < n; r++) for (c = 0; c < n - 1; c++) { var e = r * (n - 1) + c, a = r * n + c; ea[e] = a; eb[e] = a + 1; nb[a * 4 + 1] = a + 1; ed[a * 4 + 1] = e; nb[(a + 1) * 4 + 3] = a; ed[(a + 1) * 4 + 3] = e; }
    for (r = 0; r < n - 1; r++) for (c = 0; c < n; c++) { var f = H + r * n + c, b = r * n + c; ea[f] = b; eb[f] = b + n; nb[b * 4 + 2] = b + n; ed[b * 4 + 2] = f; nb[(b + n) * 4] = b; ed[(b + n) * 4] = f; }
    return (GC[n] = { n: n, E: E, nb: nb, ed: ed, ea: ea, eb: eb });
  }
  // edge two steps from cell i in direction d (the edge leaving the neighbour), or -1
  function far(G, i, d) { var j = G.nb[i * 4 + d]; return j < 0 ? -1 : G.ed[j * 4 + d]; }

  function check(b, s) {
    var G = geo(b.n), n = b.n, N = n * n, i, d, deg = new Array(N).fill(0), total = 0, start = -1;
    for (var e = 0; e < G.E; e++) if (s[e]) { deg[G.ea[e]]++; deg[G.eb[e]]++; total++; start = G.ea[e]; }
    if (!total) return false;
    for (i = 0; i < N; i++) {
      if (deg[i] !== 0 && deg[i] !== 2) return false;
      if (b.c[i] && deg[i] !== 2) return false;
      if (!b.c[i]) continue;
      var on = []; for (d = 0; d < 4; d++) if (G.ed[i * 4 + d] >= 0 && s[G.ed[i * 4 + d]]) on.push(d);
      var straight = (on[1] - on[0]) === 2;
      if (b.c[i] === 2) {
        if (straight) return false;
        for (var k = 0; k < 2; k++) { var fe = far(G, i, on[k]); if (fe < 0 || !s[fe]) return false; }
      } else {
        if (!straight) return false;
        var t0 = far(G, i, on[0]), t1 = far(G, i, on[1]);
        if (t0 >= 0 && s[t0] && t1 >= 0 && s[t1]) return false;
      }
    }
    // one loop: walk from start
    var seen = 0, prev = -1, cur = start;
    do {
      seen++;
      var nx = -1;
      for (d = 0; d < 4; d++) { var ee = G.ed[cur * 4 + d]; if (ee >= 0 && s[ee] && G.nb[cur * 4 + d] !== prev) { nx = G.nb[cur * 4 + d]; break; } }
      if (nx < 0) return false;
      prev = cur; cur = nx;
      if (seen > total) return false;
    } while (cur !== start);
    return seen === total;
  }

  // propagate edge states (-1 unknown, 0 off, 1 on); returns false on contradiction
  function prop(b, G, s) {
    var n = b.n, N = n * n, c = b.c, changed = true, i, d, e;
    function set(e, v) { if (e < 0) return v === 0; if (s[e] === v) return true; if (s[e] !== -1) return false; s[e] = v; changed = true; return true; }
    while (changed) {
      changed = false;
      for (i = 0; i < N; i++) {
        var on = 0, unk = 0;
        for (d = 0; d < 4; d++) { e = G.ed[i * 4 + d]; if (e < 0) continue; if (s[e] === 1) on++; else if (s[e] === -1) unk++; }
        if (on > 2) return false;
        var need = c[i] ? 2 : -1;
        if (on === 2) { for (d = 0; d < 4; d++) { e = G.ed[i * 4 + d]; if (e >= 0 && s[e] === -1) s[e] = 0, changed = true; } }
        else if (need === 2) {
          if (on + unk < 2) return false;
          if (on + unk === 2) for (d = 0; d < 4; d++) { e = G.ed[i * 4 + d]; if (e >= 0 && s[e] === -1) s[e] = 1, changed = true; }
        } else if (on === 1) {
          if (unk === 0) return false;
          if (unk === 1) for (d = 0; d < 4; d++) { e = G.ed[i * 4 + d]; if (e >= 0 && s[e] === -1) s[e] = 1, changed = true; }
        } else if (unk === 1) for (d = 0; d < 4; d++) { e = G.ed[i * 4 + d]; if (e >= 0 && s[e] === -1) s[e] = 0, changed = true; }
        if (!c[i]) continue;
        if (c[i] === 2) {
          for (d = 0; d < 4; d++) {
            e = G.ed[i * 4 + d]; var fe = far(G, i, d), oe = G.ed[i * 4 + ((d + 2) & 3)];
            if (e < 0) continue;
            if (fe < 0 || s[fe] === 0) { if (!set(e, 0)) return false; }
            if (s[e] === 1) { if (!set(fe, 1) || !set(oe, 0)) return false; }
            if (s[e] === 0 && oe >= 0) { if (!set(oe, 1)) return false; }
            if (oe < 0 && !set(e, 1)) return false;
          }
        } else {
          for (d = 0; d < 2; d++) {
            var a1 = G.ed[i * 4 + d], a2 = G.ed[i * 4 + d + 2], p1 = G.ed[i * 4 + d + 1], p2 = G.ed[i * 4 + ((d + 3) & 3)];
            // straight: both edges of an axis are equal
            if (a1 < 0 || a2 < 0) { if (!set(a1, 0) || !set(a2, 0)) return false; continue; }
            if (s[a1] === 1 || s[a2] === 1) { if (!set(a1, 1) || !set(a2, 1) || !set(p1, 0) || !set(p2, 0)) return false; }
            if (s[a1] === 0 || s[a2] === 0) { if (!set(a1, 0) || !set(a2, 0)) return false; }
            if (s[a1] === 1) {
              var f1 = far(G, i, d), f2 = far(G, i, d + 2);
              if (f1 >= 0 && f2 >= 0) { if (s[f1] === 1 && !set(f2, 0)) return false; if (s[f2] === 1 && !set(f1, 0)) return false; }
            }
          }
        }
      }
      if (changed) continue;
      // no early sub-loops: an edge joining both ends of one path is off unless it can finish the loop
      var par = new Int16Array(N), cnt = new Int16Array(N), deg = new Int8Array(N), tot = 0, cl = -1;
      for (i = 0; i < N; i++) par[i] = i;
      var find = function (x) { while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; } return x; };
      for (e = 0; e < G.E; e++) if (s[e] === 1) { var ra = find(G.ea[e]), rb = find(G.eb[e]); deg[G.ea[e]]++; deg[G.eb[e]]++; tot++; if (ra === rb) { cl = rb; cnt[rb]++; continue; } par[ra] = rb; cnt[rb] += cnt[ra] + 1; }
      if (cl >= 0) {
        cl = find(cl);
        if (cnt[cl] !== tot) return false;
        for (i = 0; i < N; i++) if (c[i] && find(i) !== cl) return false;
        for (e = 0; e < G.E; e++) if (s[e] === -1) { s[e] = 0; changed = true; }
        continue;
      }
      for (e = 0; e < G.E; e++) if (s[e] === -1 && deg[G.ea[e]] === 1 && deg[G.eb[e]] === 1) {
        var r = find(G.ea[e]);
        if (r !== find(G.eb[e])) continue;
        var ok = cnt[r] === tot;
        for (i = 0; ok && i < N; i++) if (c[i] && find(i) !== r) ok = false;
        if (!ok) { s[e] = 0; changed = true; }
      }
    }
    return true;
  }

  // count answers up to 2 within a node limit -> { count, sol, timedOut }
  function solve(b, limit) {
    var G = geo(b.n), N = b.n * b.n, nodes = 0, res = { count: 0, sol: null, timedOut: false };
    limit = limit || 20000;
    function rec(s) {
      if (res.count > 1 || res.timedOut) return;
      if (++nodes > limit) { res.timedOut = true; return; }
      if (!prop(b, G, s)) return;
      var pick = -1, i, d, best = 9;
      // branch on an edge at the end of a path (fewest options first)
      for (i = 0; i < N && best > 1; i++) {
        var on = 0, unk = 0, ue = -1;
        for (d = 0; d < 4; d++) { var e = G.ed[i * 4 + d]; if (e < 0) continue; if (s[e] === 1) on++; else if (s[e] === -1) { unk++; ue = e; } }
        if (unk && (on === 1 || b.c[i]) && unk < best) { best = unk; pick = ue; }
      }
      if (pick < 0) for (i = 0; i < G.E; i++) if (s[i] === -1) { pick = i; break; }
      if (pick < 0) {
        var sol = Array.prototype.map.call(s, function (x) { return x === 1 ? 1 : 0; });
        if (check(b, sol)) { res.count++; if (!res.sol) res.sol = sol; }
        return;
      }
      var a = Int8Array.from(s); a[pick] = 1; rec(a);
      var z = Int8Array.from(s); z[pick] = 0; rec(z);
    }
    rec(new Int8Array(G.E).fill(-1));
    if (res.timedOut && res.count < 2) res.count = res.count ? 2 : 0;
    return res;
  }

  // random simple loop: boundary of a hole-free polyomino on the (n-1)x(n-1) grid between cell centres
  function randomLoop(n, r) {
    var m = n - 1, inR = new Uint8Array(m * m), size = 0, target = m * m, mix = 0.03;
    function at(y, x) { return y >= 0 && x >= 0 && y < m && x < m && inR[y * m + x]; }
    function okVertex(y, x) { var a = at(y - 1, x - 1), b2 = at(y - 1, x), c2 = at(y, x - 1), d = at(y, x); return !((a && d && !b2 && !c2) || (b2 && c2 && !a && !d)); }
    function noHoles() {
      var W = m + 2, seen = new Uint8Array(W * W), st = [0], k = 0; seen[0] = 1;
      while (st.length) { var p = st.pop(), y = Math.floor(p / W) - 1, x = p % W - 1; k++; [[-1, 0], [1, 0], [0, -1], [0, 1]].forEach(function (o) { var yy = y + o[0], xx = x + o[1]; if (yy < -1 || xx < -1 || yy > m || xx > m) return; var q = (yy + 1) * W + xx + 1; if (!seen[q] && !at(yy, xx)) { seen[q] = 1; st.push(q); } }); }
      return k === W * W - size;
    }
    var s0 = Math.floor(r() * m * m); inR[s0] = 1; size = 1;
    for (var tries = 0; size < target && tries < m * m * 20; tries++) {
      var cand = [];
      // prefer squares touching the region on one side only: thin, winding shapes give loops with many turns
      for (var q = 0; q < m * m; q++) if (!inR[q]) { var y = Math.floor(q / m), x = q % m, k2 = at(y - 1, x) + at(y + 1, x) + at(y, x - 1) + at(y, x + 1); if (k2 === 1 || (k2 === 2 && r() < mix)) cand.push(q); }
      if (!cand.length) break;
      var p = cand[Math.floor(r() * cand.length)], py = Math.floor(p / m), px = p % m;
      inR[p] = 1; size++;
      if (okVertex(py, px) && okVertex(py, px + 1) && okVertex(py + 1, px) && okVertex(py + 1, px + 1) && noHoles()) continue;
      inR[p] = 0; size--;
    }
    function connected() {
      var st = [], seen = new Uint8Array(m * m), k = 0, q;
      for (q = 0; q < m * m; q++) if (inR[q]) { st.push(q); seen[q] = 1; break; }
      while (st.length) { q = st.pop(); k++; var y = Math.floor(q / m), x = q % m; [[y - 1, x], [y + 1, x], [y, x - 1], [y, x + 1]].forEach(function (o) { if (at(o[0], o[1]) && !seen[o[0] * m + o[1]]) { seen[o[0] * m + o[1]] = 1; st.push(o[0] * m + o[1]); } }); }
      return k === size && size > 0;
    }
    function edges() {
      var G = geo(n), H = n * (n - 1), s = new Array(G.E).fill(0);
      for (var yy = 0; yy < m; yy++) for (var xx = 0; xx < m; xx++) if (inR[yy * m + xx]) {
        if (!at(yy - 1, xx)) s[yy * (n - 1) + xx] = 1;
        if (!at(yy + 1, xx)) s[(yy + 1) * (n - 1) + xx] = 1;
        if (!at(yy, xx - 1)) s[H + yy * n + xx] = 1;
        if (!at(yy, xx + 1)) s[H + yy * n + xx + 1] = 1;
      }
      return s;
    }
    // score: many pearls (black ones count double), few cells the loop skips
    function score() {
      var s = edges(), c = pearls(n, s), v = new Uint8Array(n * n), G = geo(n), sc = 0, i;
      for (var e = 0; e < G.E; e++) if (s[e]) v[G.ea[e]] = v[G.eb[e]] = 1;
      for (i = 0; i < n * n; i++) sc += c[i] ? c[i] : v[i] ? -1 : -1.5;
      return sc;
    }
    // hill-climb: flip single squares while the shape stays valid and the score does not drop
    var cur = score();
    for (var it = 0; it < m * m * 12; it++) {
      var f = Math.floor(r() * m * m), fy = Math.floor(f / m), fx = f % m;
      inR[f] ^= 1; size += inR[f] ? 1 : -1;
      if (okVertex(fy, fx) && okVertex(fy, fx + 1) && okVertex(fy + 1, fx) && okVertex(fy + 1, fx + 1) && noHoles() && connected()) {
        var sc = score();
        if (sc >= cur) { cur = sc; continue; }
      }
      inR[f] ^= 1; size += inR[f] ? 1 : -1;
    }
    return edges();
  }
  // pearls the loop allows at each cell (0 none, 1 white, 2 black)
  function pearls(n, s) {
    var G = geo(n), c = new Array(n * n).fill(0);
    for (var i = 0; i < n * n; i++) {
      var on = []; for (var d = 0; d < 4; d++) { var e = G.ed[i * 4 + d]; if (e >= 0 && s[e]) on.push(d); }
      if (on.length !== 2) continue;
      if (on[1] - on[0] === 2) { var t0 = far(G, i, on[0]), t1 = far(G, i, on[1]); if (!(t0 >= 0 && s[t0] && t1 >= 0 && s[t1])) c[i] = 1; }
      else { var f0 = far(G, i, on[0]), f1 = far(G, i, on[1]); if (f0 >= 0 && s[f0] && f1 >= 0 && s[f1]) c[i] = 2; }
    }
    return c;
  }
  function generate(level, seed) {
    var L = LEVELS[level] || LEVELS.easy, n = L.n, r = rng(seed * 7919 + n);
    for (var attempt = 0; attempt < 60; attempt++) {
      var sol = randomLoop(n, r), c = pearls(n, sol), b = { n: n, c: c }, i;
      var start = solve(b, 30000);
      if (start.count !== 1) continue;
      var idx = []; for (i = 0; i < n * n; i++) if (c[i]) idx.push(i);
      for (i = idx.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = idx[i]; idx[i] = idx[j]; idx[j] = t; }
      var left = idx.length, floor = Math.ceil(idx.length * L.keep);
      for (i = 0; i < idx.length && left > floor; i++) {
        var k = idx[i], was = c[k]; c[k] = 0;
        if (solve(b, 6000).count === 1) left--; else c[k] = was;
      }
      return { n: n, c: c, sol: sol };
    }
    return null;
  }
  // SVG board: v per edge (1 line, 2 cross), bad = cells to mark red, sel = selected cell (solver)
  function draw(el, n, c, v, bad, sel) {
    var G = geo(n), S = 10, z = n * S, h = '<svg viewBox="0 0 ' + z + ' ' + z + '" role="img" aria-label="Masyu grid">', i;
    for (i = 0; i < n * n; i++) h += '<rect class="mycell' + (sel === i ? ' sel' : '') + '" data-c="' + i + '" x="' + (i % n) * S + '" y="' + Math.floor(i / n) * S + '" width="' + S + '" height="' + S + '"/>';
    for (i = 0; i < G.E; i++) {
      if (!v[i]) continue;
      var a = G.ea[i], b = G.eb[i], x1 = (a % n) * S + 5, y1 = Math.floor(a / n) * S + 5, x2 = (b % n) * S + 5, y2 = Math.floor(b / n) * S + 5;
      if (v[i] === 1) h += '<line class="myline" x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '"/>';
      else { var mx = (x1 + x2) / 2, my = (y1 + y2) / 2; h += '<path class="slx" d="M' + (mx - 1.3) + ' ' + (my - 1.3) + 'l2.6 2.6m0 -2.6l-2.6 2.6"/>'; }
    }
    for (i = 0; i < n * n; i++) if (c[i]) h += '<circle class="mypearl ' + (c[i] === 2 ? 'blk' : 'wht') + (bad && bad[i] ? ' bad' : '') + '" cx="' + ((i % n) * S + 5) + '" cy="' + (Math.floor(i / n) * S + 5) + '" r="3.1"/>';
    el.innerHTML = h + '</svg>';
  }
  var api = { LEVELS: LEVELS, geo: geo, solve: solve, generate: generate, check: check, draw: draw };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.MasyuCore = api;
  if (typeof document === 'undefined' && typeof importScripts === 'function' && typeof module === 'undefined') {
    root.onmessage = function (e) { var d = e.data; root.postMessage(d.b ? { id: d.id, r: solve(d.b, 60000) } : { id: d.id, g: generate(d.level, d.seed) }); };
  }
})(typeof self !== 'undefined' ? self : this);
