/* Unlimited Dailies - Suguru game UI (boards are built in a Web Worker) */
(function () {
  'use strict';
  var K = window.SuguruCore;
  var root = document.getElementById('kgame');
  if (!K || !root) return;
  var boardEl = root.querySelector('.kgrid'), padEl = root.querySelector('.kpad'), msgEl = root.querySelector('.game-msg'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 11, 23); // Suguru daily #1
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_sg_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_sg_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var state = null, tick = null, worker = null, reqId = 0;
  try { worker = new Worker(document.querySelector('script[src*="suguru-core.js"]').src); } catch (e) { worker = null; }
  function build(level, seed, cb) {
    var id = ++reqId;
    if (!worker) { setTimeout(function () { cb(K.generate(level, seed)); }, 20); return; }
    worker.onmessage = function (e) { if (e.data.id === reqId) cb(e.data.g); };
    worker.onerror = function () { worker = null; build(level, seed, cb); };
    worker.postMessage({ id: id, level: level, seed: seed });
  }

  function dayKey(t) { return new Date(t).toISOString().slice(0, 10); }
  function dailyNumber() { var d = new Date(); return Math.floor((Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) - EPOCH) / 86400000) + 1; }
  function fmt(ms) { var s = Math.floor(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function setMsg(t, kind) { msgEl.textContent = t; msgEl.className = 'game-msg' + (kind ? ' ' + kind : ''); }
  function query() { return state.level === 'daily' ? '?daily=' + state.id : '?level=' + state.level + '&p=' + state.id; }

  function load(level, id) {
    var today = dailyNumber();
    if (level === 'daily' && !(id > 0 && id <= today)) id = today;
    clearInterval(tick); setMsg('Building puzzle…');
    build(level, level === 'daily' ? 900000 + id : id, function (g) { show(level, id, g); });
  }
  function show(level, id, g) {
    var n = g.n, size = {}, i;
    for (i = 0; i < n * n; i++) size[g.reg[i]] = (size[g.reg[i]] || 0) + 1;
    state = { level: level, id: id, g: g, n: n, size: size, v: g.giv.slice(), sel: g.giv.indexOf(0), hist: [], start: 0, doneAt: 0, hints: 0 };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id : K.LEVELS[level].label + ' #' + id;
    setMsg('Tap a square, then a number. A region of 4 squares holds 1–4, and equal numbers never touch – not even corner to corner.');
    timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    var p = '', mx = 0;
    for (var k in size) mx = Math.max(mx, size[k]);
    for (var x = 1; x <= mx; x++) p += '<button type="button" data-num="' + x + '">' + x + '</button>';
    padEl.innerHTML = p + '<button type="button" data-num="0" aria-label="Clear square">⌫</button>';
    render();
  }
  function render() {
    var n = state.n, reg = state.g.reg, giv = state.g.giv, v = state.v, b = K.clashes(n, n, reg, v), h = '';
    boardEl.style.setProperty('--kn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',1fr)';
    for (var i = 0; i < n * n; i++) {
      var r = Math.floor(i / n), c = i % n, cls = 'kcell';
      if (r > 0 && reg[i - n] !== reg[i]) cls += ' kt';
      if (c > 0 && reg[i - 1] !== reg[i]) cls += ' kl';
      if (giv[i]) cls += ' given';
      if (i === state.sel) cls += ' sel';
      if (b[i]) cls += ' bad';
      h += '<button type="button" class="' + cls + '" data-i="' + i + '" aria-label="Row ' + (r + 1) + ' column ' + (c + 1) + ', region of ' + state.size[reg[i]] + (v[i] ? ', ' + v[i] : ', empty') + (giv[i] ? ', given' : '') + '">' + (v[i] || '') + '</button>';
    }
    boardEl.innerHTML = h;
  }
  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }
  function put(i, x) {
    if (state.doneAt || i < 0 || state.g.giv[i] || state.v[i] === x) return;
    startClock();
    state.hist.push([i, state.v[i]]); state.v[i] = x; render();
    if (state.v.indexOf(0) < 0 && K.check(state.n, state.n, state.g.reg, state.v)) finish();
  }
  function undo() {
    if (!state || state.doneAt || !state.hist.length) return;
    var h = state.hist.pop(); state.v[h[0]] = h[1]; state.sel = h[0]; render(); setMsg('Step undone.');
  }
  function hint() {
    if (!state || state.doneAt) return;
    var v = state.v, s = state.g.sol, i, pick = -1, wrong = false;
    for (i = 0; i < v.length; i++) if (v[i] && v[i] !== s[i]) { pick = i; wrong = true; break; }
    if (pick < 0) { // empty square in the smallest region that is not finished
      var best = 1e9;
      for (i = 0; i < v.length; i++) if (!v[i] && state.size[state.g.reg[i]] < best) { best = state.size[state.g.reg[i]]; pick = i; }
    }
    if (pick < 0) return;
    state.hints++; state.sel = pick; put(pick, s[pick]);
    if (!state.doneAt) setMsg('Hint: row ' + (Math.floor(pick / state.n) + 1) + ', column ' + (pick % state.n + 1) + ' is ' + s[pick] + '.' + (wrong ? ' It had a wrong number.' : ''));
  }
  function finish() {
    state.doneAt = Date.now(); clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time);
    setMsg('✅ Every region is full and no equal numbers touch – solved in ' + fmt(time) + '!', 'ok');
    record(time);
    setTimeout(function () { showWin(time); }, 600);
  }
  function record(time) {
    var stats = store.get('stats', {}), s = stats[state.level] || { solved: 0, best: 0 };
    s.solved++; if (!s.best || time < s.best) s.best = time;
    stats[state.level] = s; store.set('stats', stats);
    if (state.level === 'daily' && state.id === dailyNumber()) {
      var last = store.get('daily_last', ''), today = dayKey(Date.now()), st = store.get('streak', 0);
      if (last !== today) st = last === dayKey(Date.now() - 86400000) ? st + 1 : 1;
      store.set('streak', st); store.set('daily_last', today);
    }
    renderStats();
  }
  function renderStats() {
    var el = root.querySelector('[data-stats]'), stats = store.get('stats', {}), parts = [];
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { var s = stats[k]; if (s) parts.push(K.LEVELS[k].label + ': ' + s.solved + ' solved' + (s.best ? ', best ' + fmt(s.best) : '')); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }
  function shareText(time) {
    var label = state.level === 'daily' ? 'Daily #' + state.id : K.LEVELS[state.level].label + ' #' + state.id, rows = [];
    for (var i = 0; i < state.n; i++) rows.push(new Array(state.n + 1).join('🟩'));
    return 'Suguru Unlimited ' + label + ' ✅ ' + state.n + '×' + state.n + ' in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : '') +
      '\n' + rows.join('\n') + '\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=medium&p=' + ((store.get('last_medium', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'You solved the ' + state.n + '×' + state.n + ' grid in ' + fmt(time) + (state.hints ? ' with ' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') : '') + '.';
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

  boardEl.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b && state) { state.sel = +b.getAttribute('data-i'); render(); } });
  padEl.addEventListener('click', function (e) { var b = e.target.closest('[data-num]'); if (b && state) put(state.sel, +b.getAttribute('data-num')); });
  document.addEventListener('keydown', function (e) {
    if (!state || state.doneAt || e.ctrlKey || e.metaKey || e.altKey || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
    var n = state.n, s = state.sel, k = e.key;
    if (k >= '1' && k <= '9') put(s, +k);
    else if (k === '0' || k === 'Backspace' || k === 'Delete') put(s, 0);
    else if (/^Arrow/.test(k)) {
      var r = Math.floor(s / n), c = s % n;
      if (k === 'ArrowUp') r = (r + n - 1) % n; else if (k === 'ArrowDown') r = (r + 1) % n; else if (k === 'ArrowLeft') c = (c + n - 1) % n; else c = (c + 1) % n;
      state.sel = r * n + c; render();
      var el = boardEl.querySelector('[data-i="' + state.sel + '"]'); if (el && root.contains(document.activeElement)) el.focus();
    } else return;
    e.preventDefault();
  });
  root.querySelectorAll('[data-level-btn]').forEach(function (b) {
    b.addEventListener('click', function () {
      var lv = b.getAttribute('data-level-btn');
      b.blur();
      load(lv, lv === 'daily' ? 0 : (store.get('last_' + lv, 0) || 0) + (state && state.level === lv ? 1 : 0) || 1);
    });
  });
  root.querySelector('[data-action="undo"]').addEventListener('click', undo);
  root.querySelector('[data-action="restart"]').addEventListener('click', function () { if (state) show(state.level, state.id, state.g); });
  root.querySelector('[data-action="hint"]').addEventListener('click', hint);
  root.querySelector('[data-action="new"]').addEventListener('click', function () {
    hideWin(); if (!state) return;
    if (state.level === 'daily') load('medium', (store.get('last_medium', 0) || 0) + 1); else load(state.level, state.id + 1);
  });
  if (modal) {
    modal.querySelector('[data-close]').addEventListener('click', hideWin);
    modal.addEventListener('click', function (e) { if (e.target === modal) hideWin(); });
  }

  var q = new URLSearchParams(location.search), lv = q.get('level'), pid = parseInt(q.get('p'), 10), dn = parseInt(q.get('daily'), 10);
  if (dn > 0) { lv = 'daily'; pid = dn; }
  else {
    if (!K.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
  }
  load(lv, pid);
  renderStats();
  window.__suguru = function () { return state; }; // used by our automated browser tests
})();
