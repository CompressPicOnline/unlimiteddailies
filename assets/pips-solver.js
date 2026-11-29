/* Unlimited Dailies - Pips-style domino solver UI (the user enters their own board) */
(function () {
  'use strict';
  var P = window.PipsCore;
  var form = document.getElementById('dsolver');
  if (!P || !form) return;
  var out = document.getElementById('dsolver-out');
  var boardEl = form.querySelector('.dboard');
  var COLORS = ['#f6c6a8', '#b9dcf2', '#c9e7b5', '#f3d27e', '#d9c5f0', '#f5b8c8', '#a9e0d4', '#e8d6b8', '#c4cdf5', '#f0e09a', '#b8e3b0', '#f2c2e6', '#bfe2ee', '#e6c7a4'];
  var DOTS = [[], [4], [0, 8], [0, 4, 8], [0, 2, 6, 8], [0, 2, 4, 6, 8], [0, 2, 3, 5, 6, 8]];
  var S = { w: 7, h: 6, on: [], reg: [], regions: [], cur: -1, mode: 'board', sol: null, shown: 0 };
  var worker = null, reqId = 0;
  try { worker = new Worker('/assets/pips-worker.js' + (document.currentScript ? document.currentScript.src.replace(/^[^?]*/, '') : '')); } catch (e) { worker = null; }

  function face(v) { var h = '<span class="pf">'; for (var k = 0; k < 9; k++) h += '<i' + (DOTS[v].indexOf(k) >= 0 ? ' class="on"' : '') + '></i>'; return h + '</span>'; }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function reset(w, h) {
    S.w = w; S.h = h; S.on = new Array(w * h).fill(false); S.reg = new Array(w * h).fill(-1); S.regions = []; S.cur = -1; S.sol = null; S.shown = 0;
    out.innerHTML = '';
  }

  function condFromInputs() {
    var t = form.elements.cond.value, v = parseInt(form.elements.cval.value, 10);
    if ((t === 'sum' || t === 'lt' || t === 'gt') && !(v >= 0)) v = 0;
    return t === 'eq' || t === 'ne' ? { t: t } : { t: t, v: v };
  }

  function draw() {
    var w = S.w, h = S.h, html = '', first = {};
    for (var i = 0; i < w * h; i++) if (S.reg[i] >= 0 && first[S.reg[i]] === undefined) first[S.reg[i]] = i;
    var firstAt = {}; for (var r in first) firstAt[first[r]] = +r;
    for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) {
      var i2 = y * w + x, ri = S.reg[i2], cls = 'dcell' + (S.on[i2] ? '' : ' off'), st = '';
      if (S.on[i2] && ri >= 0) {
        cls += ' reg'; st = ' style="background:' + COLORS[ri % COLORS.length] + '"';
        if (y === 0 || S.reg[i2 - w] !== ri) cls += ' bt';
        if (y === h - 1 || S.reg[i2 + w] !== ri) cls += ' bb';
        if (x === 0 || S.reg[i2 - 1] !== ri) cls += ' bl';
        if (x === w - 1 || S.reg[i2 + 1] !== ri) cls += ' br';
      }
      var lab = firstAt[i2] !== undefined && S.on[i2] ? '<span class="dlab">' + esc(P.label(S.regions[firstAt[i2]])) + '</span>' : '';
      html += '<button type="button" class="' + cls + '"' + st + ' data-i="' + i2 + '" aria-label="Row ' + (y + 1) + ', column ' + (x + 1) + (S.on[i2] ? (ri >= 0 ? ', region ' + P.describe(S.regions[ri]) : ', board square') : ', not part of the board') + '">' + lab + '</button>';
    }
    html += '<div class="dlayer" aria-hidden="true"></div>';
    boardEl.innerHTML = html;
    boardEl.style.gridTemplateColumns = 'repeat(' + w + ',1fr)';
    form.style.setProperty('--dw', w);
    drawSol();
    var cnt = S.on.filter(Boolean).length;
    form.querySelector('[data-count]').textContent = cnt + ' board squares' + (cnt % 2 ? ' (must be an even number)' : ' → ' + cnt / 2 + ' dominoes needed');
    form.querySelector('[data-cur]').textContent = S.cur >= 0 ? 'Painting region ' + (S.cur + 1) + ': ' + P.describe(S.regions[S.cur]) : 'No region selected – tap a square to start one';
  }

  function drawSol() {
    var layer = boardEl.querySelector('.dlayer'); if (!layer) return;
    if (!S.sol) { layer.innerHTML = ''; return; }
    var w = S.w, h = S.h, html = '';
    S.sol.slice(0, S.shown).forEach(function (p, k) {
      var ax = p.a % w, ay = (p.a - ax) / w, bx = p.b % w, by = (p.b - bx) / w, horiz = ay === by;
      var x = Math.min(ax, bx), y = Math.min(ay, by), first = (ax + ay) <= (bx + by) ? [p.va, p.vb] : [p.vb, p.va];
      html += '<span class="dom placed' + (horiz ? ' h' : ' v') + (k === S.shown - 1 && S.shown < S.sol.length ? ' hl' : '') + '" style="left:' + (x / w * 100) + '%;top:' + (y / h * 100) + '%;width:' + ((horiz ? 2 : 1) / w * 100) + '%;height:' + ((horiz ? 1 : 2) / h * 100) + '%">' + face(first[0]) + face(first[1]) + '</span>';
    });
    layer.innerHTML = html;
  }

  function parseDominoes(txt) {
    var out2 = [], re = /([0-6])\s*[-–|,\/:x ]?\s*([0-6])/g, m;
    txt = txt.replace(/[^0-6\-–|,\/:x\s]/g, ' ');
    while ((m = re.exec(txt))) out2.push([Math.min(+m[1], +m[2]), Math.max(+m[1], +m[2])]);
    return out2;
  }

  boardEl.addEventListener('click', function (e) {
    var c = e.target.closest('[data-i]'); if (!c) return;
    var i = +c.getAttribute('data-i');
    S.sol = null; S.shown = 0; out.innerHTML = '';
    if (S.mode === 'board') { S.on[i] = !S.on[i]; if (!S.on[i]) S.reg[i] = -1; }
    else if (S.mode === 'erase') S.reg[i] = -1;
    else {
      S.on[i] = true;
      if (S.cur < 0) { S.regions.push(condFromInputs()); S.cur = S.regions.length - 1; }
      S.reg[i] = S.reg[i] === S.cur ? -1 : S.cur;
    }
    draw();
  });

  form.querySelectorAll('[data-mode]').forEach(function (b) {
    b.addEventListener('click', function () {
      S.mode = b.getAttribute('data-mode');
      form.querySelectorAll('[data-mode]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      form.querySelector('.dedit[data-regedit]').hidden = S.mode !== 'region';
    });
  });
  form.querySelector('[data-newreg]').addEventListener('click', function () { S.regions.push(condFromInputs()); S.cur = S.regions.length - 1; draw(); });
  function updCond() { if (S.cur >= 0) { S.regions[S.cur] = condFromInputs(); draw(); } form.elements.cval.disabled = form.elements.cond.value === 'eq' || form.elements.cond.value === 'ne'; }
  form.elements.cond.addEventListener('change', updCond);
  form.elements.cval.addEventListener('input', updCond);
  form.elements.bw.addEventListener('change', function () { reset(+form.elements.bw.value, +form.elements.bh.value); draw(); });
  form.elements.bh.addEventListener('change', function () { reset(+form.elements.bw.value, +form.elements.bh.value); draw(); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(S.w, S.h); form.elements.doms.value = ''; draw(); });

  form.querySelector('[data-example]').addEventListener('click', function () {
    var pz = P.generate('medium', 4242);
    form.elements.bw.value = pz.w; form.elements.bh.value = pz.h;
    reset(pz.w, pz.h);
    pz.cells.forEach(function (c) { S.on[c] = true; });
    pz.regions.forEach(function (r, ri) { S.regions.push(r.t === 'eq' || r.t === 'ne' ? { t: r.t } : { t: r.t, v: r.v }); r.cells.forEach(function (c) { S.reg[c] = ri; }); });
    form.elements.doms.value = pz.dominoes.map(function (d) { return d[0] + '-' + d[1]; }).join(' ');
    draw();
    out.innerHTML = '<p class="game-msg">Example loaded – one of our own Medium boards. Press Solve.</p>';
  });

  function result(res, pz) {
    if (res.timedOut && !res.sol) { out.innerHTML = '<p class="game-msg warn">This board is taking too long to search. Check that every condition and domino is entered correctly.</p>'; return; }
    if (!res.sol) { out.innerHTML = '<p class="game-msg warn">No arrangement fits. Check the dominoes (every domino exactly once), the board squares and each region\'s condition.</p>'; return; }
    S.sol = res.sol; S.shown = 1; drawSol();
    var note = res.count > 1 ? 'There is more than one way to place the dominoes – showing one valid answer. ' : res.timedOut ? '' : 'This board has exactly one answer. ';
    out.innerHTML = '<p class="game-msg ok">' + note + 'The first domino is on the board (highlighted): it sits on the most constrained square, the one with the fewest options.</p>' +
      '<p><button type="button" class="btn primary" data-next-dom>Show next domino</button> <button type="button" class="btn" data-all>Show full answer</button></p><ol class="dsteps"></ol>';
    stepList();
    out.querySelector('[data-next-dom]').addEventListener('click', function () { if (S.shown < S.sol.length) S.shown++; drawSol(); stepList(); });
    out.querySelector('[data-all]').addEventListener('click', function () { S.shown = S.sol.length; drawSol(); stepList(); });
  }
  function stepList() {
    var w = S.w, ol = out.querySelector('.dsteps'); if (!ol) return;
    ol.innerHTML = S.sol.slice(0, S.shown).map(function (p) {
      var ax = p.a % w, ay = (p.a - ax) / w, bx = p.b % w, by = (p.b - bx) / w;
      return '<li>' + p.va + '–' + p.vb + ': row ' + (ay + 1) + ' column ' + (ax + 1) + ' gets ' + p.va + ', row ' + (by + 1) + ' column ' + (bx + 1) + ' gets ' + p.vb + '</li>';
    }).join('');
    var nb = out.querySelector('[data-next-dom]'); if (nb) nb.disabled = S.shown >= S.sol.length;
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var cells = [], regions = [];
    S.on.forEach(function (v, i) { if (v) cells.push(i); });
    S.regions.forEach(function (r, ri) {
      var rc = cells.filter(function (c) { return S.reg[c] === ri; });
      if (rc.length) regions.push({ cells: rc, t: r.t, v: r.v });
    });
    var doms = parseDominoes(form.elements.doms.value);
    if (!cells.length) { out.innerHTML = '<p class="game-msg warn">First tap the squares that make up your board.</p>'; return; }
    if (doms.length * 2 !== cells.length) { out.innerHTML = '<p class="game-msg warn">Your board has ' + cells.length + ' squares, so it needs ' + (cells.length / 2) + ' dominoes – you entered ' + doms.length + '. Type each domino as two numbers from 0 to 6, e.g. 3-5.</p>'; return; }
    var pz = { w: S.w, h: S.h, cells: cells, regions: regions, dominoes: doms };
    out.innerHTML = '<p class="game-msg">Solving…</p>';
    if (worker) {
      var id = ++reqId;
      worker.onmessage = function (ev) { if (ev.data.id === id) result(ev.data.result, pz); };
      worker.postMessage({ id: id, solve: pz, ms: 8000 });
    } else setTimeout(function () { result(P.solve(pz, 2, Date.now() + 5000), pz); }, 0);
  });

  reset(7, 6);
  draw();
  window.__pipsSolver = S;
})();
