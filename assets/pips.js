/* Unlimited Dailies - Pips-style domino puzzle UI */
(function () {
  'use strict';
  var P = window.PipsCore;
  var root = document.getElementById('dgame');
  if (!P || !root) return;

  var boardEl = root.querySelector('.dboard');
  var trayEl = root.querySelector('.dtray');
  var msgEl = root.querySelector('.game-msg');
  var timerEl = root.querySelector('[data-timer]');
  var titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 10, 29); // Pips daily #1
  var COLORS = ['#f6c6a8', '#b9dcf2', '#c9e7b5', '#f3d27e', '#d9c5f0', '#f5b8c8', '#a9e0d4', '#e8d6b8', '#c4cdf5', '#f0e09a', '#b8e3b0', '#f2c2e6', '#bfe2ee', '#e6c7a4'];
  var DOTS = [[], [4], [0, 8], [0, 4, 8], [0, 2, 6, 8], [0, 2, 4, 6, 8], [0, 2, 3, 5, 6, 8]];
  var ORIENT = ['right', 'down', 'right (flipped)', 'down (flipped)'];

  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_d_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_d_' + k, JSON.stringify(v)); } catch (e) {} }
  };

  var state = null, tick = null, worker = null, reqId = 0;
  try { worker = new Worker('/assets/pips-worker.js' + (document.currentScript ? document.currentScript.src.replace(/^[^?]*/, '') : '')); } catch (e) { worker = null; }

  function dayKey(t) { var d = new Date(t); return d.getUTCFullYear() + '-' + String(d.getUTCMonth() + 1).padStart(2, '0') + '-' + String(d.getUTCDate()).padStart(2, '0'); }
  function dailyNumber() { var d = new Date(); return Math.floor((Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) - EPOCH) / 86400000) + 1; }
  function fmt(ms) { var s = Math.floor(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function setMsg(t, kind) { msgEl.textContent = t; msgEl.className = 'game-msg' + (kind ? ' ' + kind : ''); }
  function face(v) { var h = '<span class="pf" data-v="' + v + '">'; for (var k = 0; k < 9; k++) h += '<i' + (DOTS[v].indexOf(k) >= 0 ? ' class="on"' : '') + '></i>'; return h + '</span>'; }

  // boards are built in a background thread; the next board of the level is prepared in advance
  var pending = {}, cache = {};
  if (worker) {
    worker.onmessage = function (e) { var cb = pending[e.data.id]; delete pending[e.data.id]; if (cb) cb(e.data.puzzle); };
    worker.onerror = function () { worker = null; for (var k in pending) { var cb = pending[k]; delete pending[k]; cb(null, true); } };
  }
  function generate(level, seed, cb) {
    var ck = level + ':' + seed;
    if (cache[ck]) { var c = cache[ck]; delete cache[ck]; setTimeout(function () { cb(c); }, 0); return; }
    if (cache[ck + ':wait']) { cache[ck + ':wait'].push(cb); return; }
    if (!worker) { setTimeout(function () { cb(P.generate(level, seed)); }, 0); return; }
    var id = ++reqId;
    pending[id] = function (pz, broken) { if (broken) pz = P.generate(level, seed); cb(pz); };
    worker.postMessage({ id: id, level: level, seed: seed });
  }
  function prefetch(level, seed) {
    var ck = level + ':' + seed;
    if (!worker || cache[ck] || cache[ck + ':wait']) return;
    var waiters = cache[ck + ':wait'] = [], id = ++reqId;
    pending[id] = function (pz, broken) {
      delete cache[ck + ':wait'];
      if (broken) pz = P.generate(level, seed);
      if (waiters.length) waiters.forEach(function (f) { f(pz); }); else cache[ck] = pz;
    };
    worker.postMessage({ id: id, level: level, seed: seed });
  }

  function load(level, id) {
    var today = dailyNumber();
    if (level === 'daily' && !(id > 0 && id <= today)) id = today;
    var seed = level === 'daily' ? 700000 + id : id;
    root.setAttribute('data-level', level);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = 'Building board…';
    setMsg('Building a fresh board…');
    clearInterval(tick); timerEl.textContent = '0:00';
    var want = level + ':' + id;
    root.setAttribute('data-want', want);
    generate(level, seed, function (pz) {
      if (root.getAttribute('data-want') !== want) return;
      if (!pz) return load(level, id + 1);
      start(level, id, pz);
      if (level !== 'daily') prefetch(level, id + 1);
    });
  }

  function start(level, id, pz) {
    state = { level: level, id: id, pz: pz, placed: [], sel: -1, orient: 0, history: [], start: 0, solvedAt: 0, hints: 0, regOf: {} };
    pz.regions.forEach(function (r, ri) { r.cells.forEach(function (c) { state.regOf[c] = ri; }); });
    if (level !== 'daily') store.set('last_' + level, id);
    titleEl.textContent = level === 'daily' ? 'Daily Pips #' + id : P.LEVELS[level].label + ' · ' + pz.dominoes.length + ' dominoes · #' + id;
    setMsg('Tap a domino, then tap the square for its first half. Tap the domino again to turn it.');
    boardEl.classList.remove('solved');
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    var sv = store.get('prog', null);
    if (sv && sv.k === level + ':' + id && sv.pl) {
      state.placed = sv.pl; state.hints = sv.h || 0;
      if (sv.t > 0) { state.start = Date.now() - sv.t; resumeClock(); }
      setMsg('Welcome back – your progress on this board was restored.');
    }
    build();
    render();
  }

  function save() { if (!state || (!state.solvedAt && !state.start && !state.placed.length)) return; store.set('prog', state.solvedAt ? null : { k: state.level + ':' + state.id, pl: state.placed, h: state.hints, t: state.start ? Date.now() - state.start : 0 }); }
  function resumeClock() {
    clearInterval(tick);
    tick = setInterval(function () { if (!state.solvedAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
    timerEl.textContent = fmt(Date.now() - state.start);
  }
  function startClock() { if (state.start) return; state.start = Date.now(); resumeClock(); }
  function query() { return state.level === 'daily' ? '?daily=' + state.id : '?level=' + state.level + '&p=' + state.id; }

  function build() {
    var pz = state.pz, w = pz.w, h = pz.h, on = {}, html = '', ro = state.regOf;
    pz.cells.forEach(function (c) { on[c] = 1; });
    // crop the box to the rows/columns the board uses
    var minX = w, maxX = 0, minY = h, maxY = 0;
    pz.cells.forEach(function (c) { var x = c % w, y = (c - x) / w; minX = Math.min(minX, x); maxX = Math.max(maxX, x); minY = Math.min(minY, y); maxY = Math.max(maxY, y); });
    state.crop = { x: minX, y: minY, w: maxX - minX + 1, h: maxY - minY + 1 };
    var first = {};
    pz.regions.forEach(function (r, ri) { first[r.cells[0]] = ri; });
    for (var y = minY; y <= maxY; y++) for (var x = minX; x <= maxX; x++) {
      var i = y * w + x;
      if (!on[i]) { html += '<span class="dvoid"></span>'; continue; }
      var ri = ro[i], cls = 'dcell', st = '';
      if (ri !== undefined) {
        cls += ' reg';
        st = ' style="background:' + COLORS[ri % COLORS.length] + '"';
        if (ro[i - w] !== ri || y === 0) cls += ' bt';
        if (ro[i + w] !== ri || y === h - 1) cls += ' bb';
        if (x === 0 || ro[i - 1] !== ri) cls += ' bl';
        if (x === w - 1 || ro[i + 1] !== ri) cls += ' br';
      }
      var lab = first[i] !== undefined ? '<span class="dlab" data-r="' + first[i] + '">' + P.label(pz.regions[first[i]]) + '</span>' : '';
      html += '<button type="button" class="' + cls + '"' + st + ' data-i="' + i + '" aria-label="Row ' + (y - minY + 1) + ', column ' + (x - minX + 1) +
        (ri !== undefined ? ': region ' + P.describe(pz.regions[ri]) : ': free square') + '">' + lab + '</button>';
    }
    html += '<div class="dlayer" aria-hidden="true"></div>';
    boardEl.innerHTML = html;
    boardEl.style.gridTemplateColumns = 'repeat(' + state.crop.w + ',1fr)';
    root.style.setProperty('--dw', state.crop.w);
  }

  function pos(i) { var w = state.pz.w, x = i % w, y = (i - x) / w; return { x: x - state.crop.x, y: y - state.crop.y }; }

  function render() {
    save();
    var pz = state.pz, res = P.check(pz, state.placed), cw = state.crop.w, ch = state.crop.h, html = '';
    state.placed.forEach(function (p, k) {
      var a = pos(p.a), b = pos(p.b), x = Math.min(a.x, b.x), y = Math.min(a.y, b.y), horiz = a.y === b.y;
      var first = (a.x + a.y) <= (b.x + b.y) ? [p.va, p.vb] : [p.vb, p.va];
      html += '<span class="dom placed' + (horiz ? ' h' : ' v') + (state.hl === k ? ' hl' : '') + '" style="left:' + (x / cw * 100) + '%;top:' + (y / ch * 100) + '%;width:' + ((horiz ? 2 : 1) / cw * 100) + '%;height:' + ((horiz ? 1 : 2) / ch * 100) + '%">' + face(first[0]) + face(first[1]) + '</span>';
    });
    boardEl.querySelector('.dlayer').innerHTML = html;
    boardEl.querySelectorAll('.dlab').forEach(function (el) { var s = res.regState[+el.getAttribute('data-r')]; el.className = 'dlab' + (s === 'ok' ? ' ok' : s === 'bad' ? ' bad' : ''); });
    var used = {}; state.placed.forEach(function (p) { used[p.d] = 1; });
    var th = '';
    pz.dominoes.forEach(function (d, k) {
      if (used[k]) { th += '<span class="dom ghost"></span>'; return; }
      var sel = state.sel === k, o = sel ? state.orient : 0, vals = o >= 2 ? [d[1], d[0]] : [d[0], d[1]];
      th += '<button type="button" class="dom' + ((o % 2) ? ' v' : ' h') + (sel ? ' sel' : '') + '" data-d="' + k + '" aria-pressed="' + sel + '" aria-label="Domino ' + d[0] + ' and ' + d[1] + (sel ? ', selected, pointing ' + ORIENT[o] : '') + '">' + face(vals[0]) + face(vals[1]) + '</button>';
    });
    trayEl.innerHTML = th;
    return res;
  }

  function placeAt(i) {
    if (state.solvedAt) return;
    var k = state.sel;
    var hit = -1; state.placed.forEach(function (p, pi) { if (p.a === i || p.b === i) hit = pi; });
    if (hit >= 0) { // tap a placed domino: back to the tray, selected
      state.history.push(state.placed.slice());
      var back = state.placed.splice(hit, 1)[0];
      state.sel = back.d; state.orient = 0; state.hl = -1; render();
      setMsg('Domino back in the tray and selected – tap a square to put it somewhere else.');
      return;
    }
    if (k < 0) { setMsg('First pick a domino from the tray below the board.'); return; }
    var pz = state.pz, w = pz.w, d = pz.dominoes[k], o = state.orient, j = o % 2 ? i + w : i + 1;
    var on = pz.cells.indexOf(j) >= 0 && (o % 2 || (i % w) < w - 1);
    var free = on && !state.placed.some(function (p) { return p.a === j || p.b === j; });
    if (!free) {
      // try the other direction so a tap near an edge still works
      var j2 = o % 2 ? i - w : i - 1;
      if (pz.cells.indexOf(j2) >= 0 && (o % 2 || i % w > 0) && !state.placed.some(function (p) { return p.a === j2 || p.b === j2; })) { j = j2; o = (o + 2) % 4; }
      else { setMsg('It does not fit there – turn the domino (tap it again) or pick another square.', 'warn'); return; }
    }
    startClock();
    state.history.push(state.placed.slice());
    var va = o >= 2 ? d[1] : d[0], vb = o >= 2 ? d[0] : d[1];
    state.placed.push({ a: i, b: j, va: va, vb: vb, d: k });
    state.sel = -1; state.orient = 0; state.hl = -1;
    afterChange();
  }

  function afterChange() {
    var res = render();
    if (res.solved) return win();
    var bad = res.regState.filter(function (s) { return s === 'bad'; }).length, left = state.pz.dominoes.length - state.placed.length;
    if (bad) setMsg(bad === 1 ? 'A red label means that region can no longer meet its condition.' : bad + ' regions (red labels) can no longer meet their conditions.', 'warn');
    else if (!left) setMsg('All dominoes are down, but a condition is not met yet – check the labels.', 'warn');
    else setMsg(left + ' domino' + (left > 1 ? 'es' : '') + ' left in the tray.');
  }

  function win() {
    state.solvedAt = Date.now();
    clearInterval(tick);
    var time = state.solvedAt - (state.start || state.solvedAt);
    timerEl.textContent = fmt(time);
    setMsg('Solved! 🎉', 'ok');
    save();
    boardEl.classList.add('solved');
    recordWin(time);
    setTimeout(function () { showWin(time); }, 500);
  }

  function recordWin(time) {
    var stats = store.get('stats', {}), s = stats[state.level] || { solved: 0, best: 0 };
    s.solved++; if (!s.best || time < s.best) s.best = time;
    stats[state.level] = s; store.set('stats', stats);
    if (state.level === 'daily' && state.id === dailyNumber()) {
      var last = store.get('daily_last', ''), today = dayKey(Date.now()), yk = dayKey(Date.now() - 86400000), st = store.get('streak', 0);
      if (last !== today) st = last === yk ? st + 1 : 1;
      store.set('streak', st); store.set('daily_last', today);
    }
    renderStats();
  }

  function renderStats() {
    var el = root.querySelector('[data-stats]'); if (!el) return;
    var stats = store.get('stats', {}), parts = [];
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { if (stats[k]) parts.push(P.LEVELS[k].label + ': ' + stats[k].solved + ' solved, best ' + fmt(stats[k].best)); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }

  function shareText(time) {
    var label = state.level === 'daily' ? 'Daily #' + state.id : P.LEVELS[state.level].label + ' #' + state.id;
    return 'Pips Unlimited ' + label + ' solved in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : ' – no hints') +
      '\n' + new Array(state.pz.dominoes.length + 1).join('🁫') + ' ' + state.pz.dominoes.length + ' dominoes\n' + location.origin + location.pathname + query();
  }

  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=medium&p=' + ((store.get('last_medium', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }

  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'Solved in ' + fmt(time) + (state.hints ? ' using ' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + '.' : ' without hints.');
    var nx = modal.querySelector('[data-next]'); nx.href = nextUrl();
    modal.hidden = false; nx.focus();
    var sb = modal.querySelector('[data-share]'); sb.textContent = 'Share result';
    sb.onclick = function () {
      var txt = shareText(time), btn = this;
      if (navigator.share) { navigator.share({ text: txt }).catch(function () {}); return; }
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(function () { btn.textContent = 'Copied!'; }, function () {});
    };
  }
  function hideWin() { if (modal) modal.hidden = true; }

  function sameP(p, s) { return (p.a === s.a && p.b === s.b && p.va === s.va && p.vb === s.vb) || (p.a === s.b && p.b === s.a && p.va === s.vb && p.vb === s.va); }

  // Every board has exactly one answer, so a hint compares with it: first remove a wrong domino, otherwise
  // place the domino on the board square with the fewest free neighbours (the one a careful player would look at first).
  function hint() {
    if (state.solvedAt || !state.pz) return;
    startClock();
    state.hints++;
    var sol = state.pz.solution;
    for (var k = state.placed.length - 1; k >= 0; k--) {
      var p = state.placed[k];
      if (!sol.some(function (s) { return sameP(p, s); })) {
        state.history.push(state.placed.slice()); state.placed.splice(k, 1); state.hl = -1; afterChange();
        setMsg('That ' + p.va + '–' + p.vb + ' domino was in the wrong place – it is back in the tray.', 'warn');
        return;
      }
    }
    var filled = {}; state.placed.forEach(function (p) { filled[p.a] = 1; filled[p.b] = 1; });
    var w = state.pz.w, best = null, bestDeg = 9;
    sol.forEach(function (s) {
      if (filled[s.a]) return;
      [s.a, s.b].forEach(function (c) {
        var dg = P.nbrs(c, w, state.pz.h).filter(function (j) { return state.pz.cells.indexOf(j) >= 0 && !filled[j]; }).length;
        if (dg < bestDeg) { bestDeg = dg; best = s; }
      });
    });
    if (!best) return;
    var used = {}; state.placed.forEach(function (p) { used[p.d] = 1; });
    var dk = -1, want = P.key(best.va, best.vb);
    state.pz.dominoes.forEach(function (d, k) { if (dk < 0 && !used[k] && P.key(d[0], d[1]) === want) dk = k; });
    if (dk < 0) return;
    state.history.push(state.placed.slice());
    state.placed.push({ a: best.a, b: best.b, va: best.va, vb: best.vb, d: dk });
    state.sel = -1; state.hl = state.placed.length - 1;
    afterChange();
    if (!state.solvedAt) setMsg('Hint: the ' + best.va + '–' + best.vb + ' domino goes here (highlighted). Squares with few free neighbours are the best place to start.');
  }

  function undo() { if (state.solvedAt || !state.history.length) return; state.placed = state.history.pop(); state.sel = -1; state.hl = -1; afterChange(); }
  function restart() { store.set('prog', null); state.placed = []; state.history = []; state.sel = -1; state.hl = -1; state.solvedAt = 0; state.start = 0; state.hints = 0; boardEl.classList.remove('solved'); clearInterval(tick); timerEl.textContent = '0:00'; render(); setMsg('Board cleared.'); }
  function rotate() { if (state.sel < 0) { setMsg('Pick a domino first, then turn it.'); return; } state.orient = (state.orient + 1) % 4; render(); var b = trayEl.querySelector('[data-d="' + state.sel + '"]'); if (b) b.focus(); setMsg('Turned – the first half now goes on the square you tap, the second half ' + ORIENT[state.orient].replace(' (flipped)', '') + ' of it.'); }

  trayEl.addEventListener('click', function (e) {
    var b = e.target.closest('[data-d]'); if (!b || !state || state.solvedAt) return;
    var k = +b.getAttribute('data-d');
    if (state.sel === k) { rotate(); return; }
    state.sel = k; state.orient = 0; render();
    var nb = trayEl.querySelector('[data-d="' + k + '"]'); if (nb) nb.focus();
    setMsg('Now tap the square for the left half. Tap the domino again (or press R) to turn it.');
  });
  boardEl.addEventListener('click', function (e) { var c = e.target.closest('[data-i]'); if (c && state) placeAt(+c.getAttribute('data-i')); });
  root.addEventListener('keydown', function (e) { if ((e.key === 'r' || e.key === 'R') && state && !e.ctrlKey && !e.metaKey) { e.preventDefault(); rotate(); } });

  root.querySelectorAll('[data-level-btn]').forEach(function (b) {
    b.addEventListener('click', function () {
      var lv = b.getAttribute('data-level-btn');
      load(lv, lv === 'daily' ? 0 : (store.get('last_' + lv, 0) || 0) + (state && state.level === lv ? 1 : 0) || 1);
    });
  });
  root.querySelector('[data-action="undo"]').addEventListener('click', function () { if (state) undo(); });
  root.querySelector('[data-action="rotate"]').addEventListener('click', function () { if (state) rotate(); });
  root.querySelector('[data-action="restart"]').addEventListener('click', function () { if (state) restart(); });
  root.querySelector('[data-action="hint"]').addEventListener('click', function () { if (state) hint(); });
  root.querySelector('[data-action="new"]').addEventListener('click', function () {
    hideWin(); if (!state) return;
    if (state.level === 'daily') load('medium', (store.get('last_medium', 0) || 0) + 1); else load(state.level, state.id + 1);
  });
  if (modal) {
    modal.querySelector('[data-close]').addEventListener('click', hideWin);
    modal.addEventListener('click', function (e) { if (e.target === modal) hideWin(); });
  }

  var q = new URLSearchParams(location.search);
  var lv = q.get('level'), pid = parseInt(q.get('p'), 10), dn = parseInt(q.get('daily'), 10);
  if (dn > 0) { lv = 'daily'; pid = dn; }
  else {
    if (!P.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
    if (lv === 'daily') pid = 0;
  }
  load(lv, pid);
  renderStats();
  window.__pips = function () { return state; }; // used by our automated browser tests
})();
