/* Pips-style domino puzzle engine (our own generator + solver).
   Rules: place every domino from the tray on two neighbouring squares of the board so that every
   square is covered. Coloured regions carry a condition on the pips inside them:
   sum = N, sum < N, sum > N, all equal (=) or all different (≠). Squares outside a region are free.
   Board: w × h box, cells = list of square indexes (y * w + x) that belong to the board. */
(function (root) {
  'use strict';

  function rng(seed) { // mulberry32
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // d: dominoes, w/h: box, freeP: share of squares without a condition, maxR: biggest region,
  // cmpP: share of sum regions shown as < or >, eqP/neP: chance to show = / ≠ when it fits
  var LEVELS = {
    easy: { unique: true, tight: 40, label: 'Easy', d: 5, w: 5, h: 4, freeP: 0.08, maxR: 2, cmpP: 0.1, eqP: 0.6, neP: 0.2 },
    medium: { unique: true, tight: 40, label: 'Medium', d: 8, w: 6, h: 5, freeP: 0.14, maxR: 3, cmpP: 0.25, eqP: 0.6, neP: 0.3 },
    hard: { unique: true, tight: 70, label: 'Hard', d: 11, w: 7, h: 6, freeP: 0.2, maxR: 4, cmpP: 0.35, eqP: 0.55, neP: 0.35 },
    expert: { unique: true, tight: 70, label: 'Expert', d: 12, w: 8, h: 7, freeP: 0.24, maxR: 5, cmpP: 0.4, eqP: 0.5, neP: 0.35 },
    daily: { unique: true, tight: 40, label: 'Daily', d: 8, w: 6, h: 5, freeP: 0.14, maxR: 3, cmpP: 0.25, eqP: 0.6, neP: 0.3 }
  };
  var MAXPIP = 6;

  function nbrs(i, w, h) {
    var x = i % w, y = (i - x) / w, o = [];
    if (x > 0) o.push(i - 1);
    if (x < w - 1) o.push(i + 1);
    if (y > 0) o.push(i - w);
    if (y < h - 1) o.push(i + w);
    return o;
  }

  function label(r) {
    if (r.t === 'eq') return '=';
    if (r.t === 'ne') return '≠';
    if (r.t === 'lt') return '<' + r.v;
    if (r.t === 'gt') return '>' + r.v;
    return String(r.v);
  }
  function describe(r) {
    if (r.t === 'eq') return 'all pips equal';
    if (r.t === 'ne') return 'all pips different';
    if (r.t === 'lt') return 'sum less than ' + r.v;
    if (r.t === 'gt') return 'sum more than ' + r.v;
    return 'sum exactly ' + r.v;
  }

  // Is region r still possible with the given values (-1 = empty)? lo/hi = smallest/largest pip left.
  function regionOk(r, val, lo, hi, full) {
    var s = 0, k = 0, seen = 0, first = -1;
    for (var q = 0; q < r.cells.length; q++) {
      var v = val[r.cells[q]];
      if (v < 0) { k++; continue; }
      s += v;
      if (r.t === 'eq') { if (first < 0) first = v; else if (v !== first) return false; }
      if (r.t === 'ne') { if (seen & (1 << v)) return false; seen |= 1 << v; }
    }
    if (full && k) return false;
    if (r.t === 'sum') return s + k * lo <= r.v && s + k * hi >= r.v;
    if (r.t === 'lt') return s + k * lo < r.v;
    if (r.t === 'gt') return s + k * hi > r.v;
    return true;
  }

  function key(a, b) { return a < b ? a * 10 + b : b * 10 + a; }

  /* Backtracking solver.
     pz: {w,h,cells,regions,dominoes:[[a,b]...]}; fixed: optional list of placements [{a,b,va,vb}] already on the board.
     Returns {count (distinct pip layouts, up to limit), sol:[placements], timedOut, nodes}. */
  function solve(pz, limit, deadline, fixed) {
    limit = limit || 2;
    var w = pz.w, h = pz.h, N = w * h;
    var on = new Uint8Array(N), val = new Int8Array(N).fill(-1), regOf = new Int16Array(N).fill(-1);
    pz.cells.forEach(function (i) { on[i] = 1; });
    pz.regions.forEach(function (r, ri) { r.cells.forEach(function (i) { regOf[i] = ri; }); });
    var tray = {}, types = [];
    pz.dominoes.forEach(function (d) { var k = key(d[0], d[1]); if (!tray[k]) { tray[k] = 0; types.push([Math.min(d[0], d[1]), Math.max(d[0], d[1]), k]); } tray[k]++; });
    var left = pz.dominoes.length, placed = [], seen = {}, sols = [], count = 0, sol = null, timedOut = false, nodes = 0;
    var NB = []; for (var i = 0; i < N; i++) NB.push(nbrs(i, w, h));

    function bounds() {
      var lo = 9, hi = -1;
      for (var t = 0; t < types.length; t++) if (tray[types[t][2]] > 0) { if (types[t][0] < lo) lo = types[t][0]; if (types[t][1] > hi) hi = types[t][1]; }
      if (hi < 0) { lo = 0; hi = 0; }
      return [lo, hi];
    }
    function okAt(i, b) { var ri = regOf[i]; return ri < 0 || regionOk(pz.regions[ri], val, b[0], b[1], false); }

    if (fixed) for (var f = 0; f < fixed.length; f++) {
      var p = fixed[f], k0 = key(p.va, p.vb);
      if (!on[p.a] || !on[p.b] || val[p.a] >= 0 || val[p.b] >= 0 || !tray[k0]) return { count: 0, sol: null, timedOut: false, nodes: 0 };
      tray[k0]--; left--; val[p.a] = p.va; val[p.b] = p.vb; placed.push(p);
    }
    if (fixed) { var b0 = bounds(); for (var z = 0; z < pz.regions.length; z++) if (!regionOk(pz.regions[z], val, b0[0], b0[1], left === 0)) return { count: 0, sol: null, timedOut: false, nodes: 0 }; }

    function rec() {
      if (count >= limit || timedOut) return;
      if (deadline && (++nodes & 255) === 0 && Date.now() > deadline) { timedOut = true; return; }
      if (!left) {
        for (var r = 0; r < pz.regions.length; r++) if (!regionOk(pz.regions[r], val, 0, 0, true)) return;
        var s = Array.prototype.join.call(val, ',');
        if (!seen[s]) { seen[s] = 1; count++; sols.push(placed.slice()); if (!sol) sol = sols[0]; }
        return;
      }
      // most constrained empty square: fewest (empty neighbours × pip values its region still allows)
      var b0 = bounds(), avail = 0;
      for (var t0 = 0; t0 < types.length; t0++) if (tray[types[t0][2]] > 0) avail |= (1 << types[t0][0]) | (1 << types[t0][1]);
      var best = -1, bestScore = 99;
      for (var i = 0; i < N; i++) {
        if (!on[i] || val[i] >= 0) continue;
        var dg = 0, nb = NB[i];
        for (var q = 0; q < nb.length; q++) if (on[nb[q]] && val[nb[q]] < 0) dg++;
        if (dg === 0) return;
        var nv = 7, ri0 = regOf[i];
        if (ri0 >= 0) {
          nv = 0;
          for (var v0 = 0; v0 <= MAXPIP; v0++) {
            if (!(avail & (1 << v0))) continue;
            val[i] = v0;
            if (regionOk(pz.regions[ri0], val, b0[0], b0[1], false)) nv++;
          }
          val[i] = -1;
          if (!nv) return;
        }
        var sc = dg * nv;
        if (sc < bestScore) { bestScore = sc; best = i; if (sc === 1) break; }
      }
      var nbB = NB[best];
      for (var q2 = 0; q2 < nbB.length; q2++) {
        var j = nbB[q2];
        if (!on[j] || val[j] >= 0) continue;
        for (var t = 0; t < types.length; t++) {
          var ty = types[t];
          if (!tray[ty[2]]) continue;
          for (var o = 0; o < (ty[0] === ty[1] ? 1 : 2); o++) {
            var va = o ? ty[1] : ty[0], vb = o ? ty[0] : ty[1];
            tray[ty[2]]--; left--; val[best] = va; val[j] = vb;
            var b = bounds();
            if (okAt(best, b) && okAt(j, b)) { placed.push({ a: best, b: j, va: va, vb: vb }); rec(); placed.pop(); }
            tray[ty[2]]++; left++; val[best] = -1; val[j] = -1;
            if (count >= limit || timedOut) return;
          }
        }
      }
    }
    rec();
    return { count: count, sol: sol, sols: sols, timedOut: timedOut, nodes: nodes };
  }

  // Check user placements [{a,b,va,vb}] -> {val, regState:[ 'ok' | 'bad' | 'open' ], solved}
  function check(pz, placements) {
    var N = pz.w * pz.h, val = new Int8Array(N).fill(-1), filled = 0;
    placements.forEach(function (p) { val[p.a] = p.va; val[p.b] = p.vb; filled += 2; });
    var all = true, st = pz.regions.map(function (r) {
      var full = r.cells.every(function (i) { return val[i] >= 0; });
      var ok = regionOk(r, val, 0, MAXPIP, full);
      if (!ok || !full) all = false;
      return !ok ? 'bad' : full ? 'ok' : 'open';
    });
    return { val: val, regState: st, solved: all && filled === pz.cells.length && placements.length === pz.dominoes.length };
  }

  function shuffle(a, R) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(R() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  // Build a board by growing a connected chain of dominoes inside the box.
  function growBoard(L, R) {
    var w = L.w, h = L.h, N = w * h, on = new Uint8Array(N), tiles = [];
    var cx = Math.floor(w / 2) - 1 + Math.floor(R() * 2), cy = Math.floor(h / 2);
    var s = cy * w + cx; on[s] = 1; on[s + 1] = 1; tiles.push([s, s + 1]);
    var guard = 0;
    while (tiles.length < L.d && guard++ < 4000) {
      // pick an empty square next to the board, then an empty partner next to it
      var front = [];
      for (var i = 0; i < N; i++) if (on[i]) nbrs(i, w, h).forEach(function (j) { if (!on[j]) front.push(j); });
      if (!front.length) break;
      var a = front[Math.floor(R() * front.length)];
      var parts = nbrs(a, w, h).filter(function (j) { return !on[j]; });
      if (!parts.length) continue;
      var b = parts[Math.floor(R() * parts.length)];
      on[a] = 1; on[b] = 1; tiles.push([a, b]);
    }
    if (tiles.length < L.d) return null;
    var cells = []; for (var k = 0; k < N; k++) if (on[k]) cells.push(k);
    return { cells: cells, tiles: tiles };
  }

  function makeRegions(L, R, w, h, cells, val) {
    var N = w * h, on = new Uint8Array(N), used = new Uint8Array(N), regions = [];
    cells.forEach(function (i) { on[i] = 1; });
    shuffle(cells.slice(), R).forEach(function (s) {
      if (used[s]) return;
      if (R() < L.freeP) { used[s] = 1; return; }
      var size = R() < 0.12 ? 1 : 2 + Math.floor(R() * (L.maxR - 1)), reg = [s]; used[s] = 1;
      while (reg.length < size) {
        var fr = [];
        reg.forEach(function (i) { nbrs(i, w, h).forEach(function (j) { if (on[j] && !used[j]) fr.push(j); }); });
        if (!fr.length) break;
        var j = fr[Math.floor(R() * fr.length)]; used[j] = 1; reg.push(j);
      }
      regions.push({ cells: reg.sort(function (a, b) { return a - b; }) });
    });
    regions.forEach(function (r) { setCondition(r, L, R, val); });
    return regions;
  }

  function setCondition(r, L, R, val) {
    var vs = r.cells.map(function (i) { return val[i]; }), s = 0, mask = 0, distinct = true;
    vs.forEach(function (v) { s += v; if (mask & (1 << v)) distinct = false; mask |= 1 << v; });
    var equal = vs.every(function (v) { return v === vs[0]; });
    if (vs.length > 1 && equal && R() < L.eqP) { r.t = 'eq'; return; }
    if (vs.length > 1 && distinct && R() < L.neP) { r.t = 'ne'; return; }
    if (R() < L.cmpP) {
      if (R() < 0.5 && s > 0) { r.t = 'gt'; r.v = Math.max(0, s - 1 - Math.floor(R() * 2)); return; }
      r.t = 'lt'; r.v = s + 1 + Math.floor(R() * 2); return;
    }
    r.t = 'sum'; r.v = s;
  }

  // Make one board for this level and seed. Every board has exactly one pip layout that solves it
  // (checked with our solver; loose spots are tightened until the answer is unique).
  function generate(level, seed) {
    var L = LEVELS[level] || LEVELS.easy;
    for (var attempt = 0; attempt < 30; attempt++) {
      var R = rng(seed * 7919 + attempt * 104729 + 17);
      var g = growBoard(L, R);
      if (!g) continue;
      var w = L.w, h = L.h, val = new Int8Array(w * h).fill(-1), dominoes = [], used = {}, solution = [];
      var ok = true;
      g.tiles.forEach(function (t) {
        if (!ok) return;
        for (var tr = 0; tr < 40; tr++) {
          var a = Math.floor(R() * (MAXPIP + 1)), b = Math.floor(R() * (MAXPIP + 1));
          if (tr < 20 && R() < 0.4) { // copy a neighbour's pips now and then, so "all equal" regions appear naturally
            var nv = nbrs(t[0], w, h).concat(nbrs(t[1], w, h)).filter(function (j) { return val[j] >= 0; });
            if (nv.length) { var cp = val[nv[Math.floor(R() * nv.length)]]; if (R() < 0.5) a = cp; else b = cp; }
          }
          var k = key(a, b);
          if (used[k] && tr < 39) continue;
          used[k] = 1; val[t[0]] = a; val[t[1]] = b; dominoes.push([Math.min(a, b), Math.max(a, b)]);
          solution.push({ a: t[0], b: t[1], va: a, vb: b }); return;
        }
        ok = false;
      });
      if (!ok) continue;
      var pz = { w: w, h: h, cells: g.cells, regions: makeRegions(L, R, w, h, g.cells, val), dominoes: shuffle(dominoes, R) };
      var onB = {}; g.cells.forEach(function (c) { onB[c] = 1; });
      pz.nbrsOn = function (i) { return nbrs(i, w, h).filter(function (j) { return onB[j]; }); };
      for (var tight = 0; tight <= L.tight; tight++) {
        var res = solve(pz, 2, Date.now() + 300);
        if (res.timedOut) break;
        if (res.count === 1 || (tight === L.tight && !L.unique)) {
          pz.dominoes.sort(function (x, y) { return x[0] - y[0] || x[1] - y[1]; });
          pz.solution = solution; pz.level = level; pz.seed = seed; delete pz.nbrsOn;
          return pz;
        }
        if (tight < L.tight && !tighten(pz, R, val, L, res, solution)) break;
      }
    }
    return null;
  }

  // Find a second answer and add or sharpen a condition on a square where it differs from ours.
  function tighten(pz, R, val, L, res, solution) {
    var w = pz.w, N = w * pz.h, regOf = new Int16Array(N).fill(-1);
    pz.regions.forEach(function (r, ri) { r.cells.forEach(function (i) { regOf[i] = ri; }); });
    var diff = [];
    (res.sols || []).forEach(function (sl) {
      var other = new Int8Array(N).fill(-1);
      sl.forEach(function (p) { other[p.a] = p.va; other[p.b] = p.vb; });
      pz.cells.forEach(function (i) { if (other[i] !== val[i] && diff.indexOf(i) < 0) diff.push(i); });
    });
    if (!diff.length) diff = pz.cells.slice();
    shuffle(diff, R);
    function cost(i) { var ri = regOf[i]; if (ri < 0) return 0; var t = pz.regions[ri].t; return t === 'lt' || t === 'gt' || t === 'ne' ? 1 : pz.regions[ri].cells.length > 1 ? 2 : 9; }
    diff.sort(function (a, b) { return cost(a) - cost(b); });
    function cond(r) { var s = 0; r.cells.forEach(function (c) { s += val[c]; }); var eq = r.cells.length > 1 && r.cells.every(function (c) { return val[c] === val[r.cells[0]]; }); if (eq && R() < L.eqP) { r.t = 'eq'; delete r.v; } else { r.t = 'sum'; r.v = s; } }
    // first try re-rolling the pips of a domino where the answers differ (keeps regions large)
    if (R() < 0.6) {
      var di = diff[Math.floor(R() * diff.length)], dm = null;
      solution.forEach(function (sp) { if (sp.a === di || sp.b === di) dm = sp; });
      if (dm) {
        var have = {}; pz.dominoes.forEach(function (d) { have[key(d[0], d[1])] = 1; });
        var oldK = key(dm.va, dm.vb);
        for (var tr = 0; tr < 12; tr++) {
          var na = Math.floor(R() * (MAXPIP + 1)), nb2 = Math.floor(R() * (MAXPIP + 1)), nk = key(na, nb2);
          if (have[nk]) continue;
          dm.va = na; dm.vb = nb2; val[dm.a] = na; val[dm.b] = nb2;
          for (var dd = 0; dd < pz.dominoes.length; dd++) if (key(pz.dominoes[dd][0], pz.dominoes[dd][1]) === oldK) { pz.dominoes[dd] = [Math.min(na, nb2), Math.max(na, nb2)]; break; }
          [regOf[dm.a], regOf[dm.b]].forEach(function (rx) { if (rx >= 0) refit(pz.regions[rx]); });
          return true;
        }
      }
    }
    function refit(r) {
      var s = 0, m = 0, dist = true; r.cells.forEach(function (c) { s += val[c]; if (m & (1 << val[c])) dist = false; m |= 1 << val[c]; });
      var eq = r.cells.every(function (c) { return val[c] === val[r.cells[0]]; });
      if (r.t === 'eq' && eq) return;
      if (r.t === 'ne' && dist) return;
      if (r.t === 'lt') { r.v = s + 1 + Math.floor(R() * 2); return; }
      if (r.t === 'gt' && s > 0) { r.v = Math.max(0, s - 1 - Math.floor(R() * 2)); return; }
      r.t = 'sum'; r.v = s;
    }
    for (var q = 0; q < diff.length; q++) {
      var i = diff[q], ri = regOf[i];
      if (ri < 0) { // a free square joins a neighbouring region (or becomes a small one)
        var adj = pz.nbrsOn(i).filter(function (j) { return regOf[j] >= 0 && pz.regions[regOf[j]].cells.length <= L.maxR; });
        if (adj.length) { var rr = pz.regions[regOf[adj[Math.floor(R() * adj.length)]]]; rr.cells.push(i); rr.cells.sort(function (a, b) { return a - b; }); cond(rr); return true; }
        var fr = pz.nbrsOn(i).filter(function (j) { return regOf[j] < 0; });
        var nr = { cells: fr.length ? [i, fr[0]].sort(function (a, b) { return a - b; }) : [i] }; cond(nr); pz.regions.push(nr); return true;
      }
      var r = pz.regions[ri];
      if (r.t === 'lt' || r.t === 'gt' || r.t === 'ne') { cond(r); return true; }
      if (r.cells.length > 1) { // split the region in two connected parts, both exact
        var part = [i], mates = pz.nbrsOn(i).filter(function (j) { return regOf[j] === ri; });
        if (r.cells.length > 3 && mates.length) part.push(mates[0]);
        var rest = r.cells.filter(function (c) { return part.indexOf(c) < 0; });
        if (!connected(rest, pz)) part = [i], rest = r.cells.filter(function (c) { return c !== i; });
        if (!connected(rest, pz)) continue;
        r.cells = rest; cond(r);
        var np = { cells: part.sort(function (a, b) { return a - b; }) }; cond(np); pz.regions.push(np); return true;
      }
    }
    return false;
  }

  function connected(cells, pz) {
    if (!cells.length) return false;
    var set = {}, seen = {}, st = [cells[0]], n = 0;
    cells.forEach(function (c) { set[c] = 1; });
    seen[cells[0]] = 1;
    while (st.length) { var c = st.pop(); n++; nbrs(c, pz.w, pz.h).forEach(function (j) { if (set[j] && !seen[j]) { seen[j] = 1; st.push(j); } }); }
    return n === cells.length;
  }

  var api = { LEVELS: LEVELS, MAXPIP: MAXPIP, generate: generate, solve: solve, check: check, label: label, describe: describe, nbrs: nbrs, regionOk: regionOk, key: key };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.PipsCore = api;
})(this);
