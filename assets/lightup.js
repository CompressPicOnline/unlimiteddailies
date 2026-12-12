/* Unlimited Dailies - Light Up game UI (boards are built in a Web Worker) */
(function () {
  'use strict';
  var F = window.LightUpCore;
  var root = document.getElementById('lgame');
  if (!F || !root) return;
  var boardEl = root.querySelector('.lgrid'), msgEl = root.querySelector('.game-msg'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal'), W = F.W;
  var EPOCH = Date.UTC(2026, 11, 12); // Light Up daily #1
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_lu_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_lu_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var state = null, tick = null, worker = null, reqId = 0;
  try { worker = new Worker(document.querySelector('script[src*="lightup-core.js"]').src); } catch (e) { worker = null; }
  function build(level, seed, cb) {
    var id = ++reqId;
    if (!worker) { setTimeout(function () { cb(F.generate(level, seed)); }, 20); return; }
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
    state = { level: level, id: id, g: g, n: g.n, I: F.info(g.n, g.cells), v: new Array(g.n * g.n).fill(0), hist: [], start: 0, doneAt: 0, hints: 0 };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id : F.LEVELS[level].label + ' #' + id;
    setMsg('Tap a white square to place a bulb, tap again for a dot (no bulb), once more to clear.');
    timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    render();
  }
  function lights() { return state.v.map(function (x) { return x === 1 ? 1 : 0; }); }
  function render() {
    var n = state.n, g = state.g, v = state.v, I = state.I, h = '', i, k;
    var lit = new Array(n * n).fill(0), clash = {};
    for (i = 0; i < n * n; i++) if (v[i] === 1) I.see[i].forEach(function (y) { if (y !== i && v[y] === 1) clash[i] = 1; lit[y] = 1; });
    var numState = {};
    I.nb.forEach(function (q, k) {
      var on = 0, free = 0; q[1].forEach(function (x) { if (v[x] === 1) on++; else if (!v[x]) free++; });
      numState[k] = on > q[0] || on + free < q[0] ? ' bad' : on === q[0] ? ' ok' : '';
    });
    boardEl.style.setProperty('--fn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',minmax(0,1fr))';
    k = 0;
    for (i = 0; i < n * n; i++) {
      var r = Math.floor(i / n) + 1, c = i % n + 1, x = g.cells[i];
      if (x !== W) {
        var cls = x >= 0 ? numState[k++] : '';
        h += '<span class="lcell blk' + cls + '" aria-label="Row ' + r + ' column ' + c + ', black' + (x >= 0 ? ' ' + x : '') + '">' + (x >= 0 ? x : '') + '</span>';
      } else {
        h += '<button type="button" class="lcell' + (lit[i] ? ' lit' : '') + (clash[i] ? ' bad' : '') + '" data-i="' + i + '" aria-label="Row ' + r + ' column ' + c + ', ' + (v[i] === 1 ? 'bulb' : v[i] === 2 ? 'marked empty' : lit[i] ? 'lit' : 'dark') + '">' +
          (v[i] === 1 ? '<i class="bulb"></i>' : v[i] === 2 ? '·' : '') + '</button>';
      }
    }
    boardEl.innerHTML = h;
  }
  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }
  function put(i, x) {
    if (!state || state.doneAt || state.g.cells[i] !== W || state.v[i] === x) return;
    startClock();
    state.hist.push([i, state.v[i]]); state.v[i] = x; render();
    if (F.check(state.g, lights())) finish();
  }
  function undo() {
    if (state.doneAt || !state.hist.length) return;
    var h = state.hist.pop(); state.v[h[0]] = h[1]; render(); setMsg('Step undone.');
  }
  function hint() {
    if (state.doneAt) return;
    var v = state.v, s = state.g.sol, n = state.n, i, pick = -1, wrong = false;
    for (i = 0; i < v.length; i++) if ((v[i] === 1 && !s[i]) || (v[i] === 2 && s[i])) { pick = i; wrong = true; break; }
    if (pick < 0) for (i = 0; i < v.length; i++) if (s[i] && v[i] !== 1) { pick = i; break; }
    if (pick < 0) return;
    state.hints++;
    var where = 'row ' + (Math.floor(pick / n) + 1) + ', column ' + (pick % n + 1);
    if (wrong && v[pick] === 1) { put(pick, 0); setMsg('Hint: the bulb at ' + where + ' is wrong – removed.'); return; }
    put(pick, 1);
    if (!state.doneAt) setMsg('Hint: a bulb belongs at ' + where + '.' + (wrong ? ' You had marked it empty.' : ''));
  }
  function finish() {
    state.doneAt = Date.now(); clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time);
    setMsg('✅ Every square is lit and every number fits – solved in ' + fmt(time) + '!', 'ok');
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
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { var s = stats[k]; if (s) parts.push(F.LEVELS[k].label + ': ' + s.solved + ' solved' + (s.best ? ', best ' + fmt(s.best) : '')); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }
  function shareText(time) {
    var label = state.level === 'daily' ? 'Daily #' + state.id : F.LEVELS[state.level].label + ' #' + state.id, rows = [], n = state.n;
    for (var r = 0; r < n; r++) { var row = ''; for (var c = 0; c < n; c++) row += state.g.cells[r * n + c] === W ? '🟨' : '⬛'; rows.push(row); }
    return 'Light Up Unlimited ' + label + ' ✅ ' + n + '×' + n + ' in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : '') +
      '\n' + rows.join('\n') + '\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=medium&p=' + ((store.get('last_medium', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'You lit the ' + state.n + '×' + state.n + ' grid in ' + fmt(time) + (state.hints ? ' with ' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') : '') + '.';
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

  boardEl.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b && state) { var i = +b.getAttribute('data-i'); put(i, (state.v[i] + 1) % 3); } });
  boardEl.addEventListener('contextmenu', function (e) { var b = e.target.closest('[data-i]'); if (b && state) { e.preventDefault(); var i = +b.getAttribute('data-i'); put(i, state.v[i] === 2 ? 0 : 2); } });
  root.querySelectorAll('[data-level-btn]').forEach(function (b) {
    b.addEventListener('click', function () {
      var lv = b.getAttribute('data-level-btn');
      b.blur();
      load(lv, lv === 'daily' ? 0 : (store.get('last_' + lv, 0) || 0) + (state && state.level === lv ? 1 : 0) || 1);
    });
  });
  root.querySelector('[data-action="undo"]').addEventListener('click', function () { if (state) undo(); });
  root.querySelector('[data-action="restart"]').addEventListener('click', function () { if (state) show(state.level, state.id, state.g); });
  root.querySelector('[data-action="hint"]').addEventListener('click', function () { if (state) hint(); });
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
    if (!F.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
  }
  load(lv, pid);
  renderStats();
  window.__lightup = function () { return state; }; // used by our automated browser tests
})();
