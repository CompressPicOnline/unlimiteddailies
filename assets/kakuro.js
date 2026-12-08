/* Unlimited Dailies - Kakuro game UI (boards are built in a Web Worker) */
(function () {
  'use strict';
  var K = window.KakuroCore;
  var root = document.getElementById('kgame');
  if (!K || !root) return;
  var boardEl = root.querySelector('.kgrid'), padEl = root.querySelector('.kpad'), msgEl = root.querySelector('.game-msg'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 11, 8); // Kakuro daily #1
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_kk_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_kk_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var state = null, tick = null, worker = null, reqId = 0;
  try { worker = new Worker(document.querySelector('script[src*="kakuro-core.js"]').src); } catch (e) { worker = null; }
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
    var n = g.n;
    state = { level: level, id: id, g: g, n: n, v: new Array(n * n).fill(0), sel: g.w.indexOf(1), hist: [], start: 0, doneAt: 0, hints: 0 };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id : K.LEVELS[level].label + ' #' + id;
    setMsg('Tap a white square, then a number. Each run of white squares must add up to its clue, with no number used twice in a run.');
    clearInterval(tick); timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    var p = '';
    for (var x = 1; x <= 9; x++) p += '<button type="button" data-num="' + x + '">' + x + '</button>';
    padEl.innerHTML = p + '<button type="button" data-num="0" aria-label="Clear square">⌫</button>';
    render();
  }
  function bad() {
    var v = state.v, b = {};
    state.g.runs.forEach(function (rn) {
      var vals = rn.cells.map(function (x) { return v[x]; }), sum = 0, seen = {};
      rn.cells.forEach(function (x) { if (v[x]) { sum += v[x]; if (seen[v[x]] !== undefined) { b[x] = 1; b[seen[v[x]]] = 1; } seen[v[x]] = x; } });
      if (vals.indexOf(0) < 0 ? sum !== rn.t : sum >= rn.t) rn.cells.forEach(function (x) { b[x] = 1; });
    });
    return b;
  }
  function render() {
    var n = state.n, v = state.v, b = bad(), h = '', cl = clues();
    boardEl.style.setProperty('--kn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',1fr)';
    for (var i = 0; i < n * n; i++) {
      var r = Math.floor(i / n), c = i % n, rc = 'Row ' + (r + 1) + ' column ' + (c + 1);
      if (!state.g.w[i]) { h += blackCell(cl[i]); continue; }
      h += '<button type="button" class="kcell' + (i === state.sel ? ' sel' : '') + (b[i] ? ' bad' : '') + '" data-i="' + i + '" aria-label="' + rc + (v[i] ? ', ' + v[i] : ', empty') + '">' + (v[i] || '') + '</button>';
    }
    boardEl.innerHTML = h;
  }
  function clues() { var cl = {}; state.g.runs.forEach(function (rn) { (cl[rn.clue] = cl[rn.clue] || {})[rn.dir] = rn.t; }); return cl; }
  function blackCell(c) {
    if (!c) return '<span class="kblk" aria-hidden="true"></span>';
    return '<span class="kblk clue" aria-label="' + (c.d ? 'down ' + c.d : '') + (c.d && c.a ? ', ' : '') + (c.a ? 'across ' + c.a : '') + '">' + (c.a ? '<i class="ka">' + c.a + '</i>' : '') + (c.d ? '<i class="kd">' + c.d + '</i>' : '') + '</span>';
  }
  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }
  function put(i, x) {
    if (state.doneAt || state.v[i] === x) return;
    startClock();
    state.hist.push([i, state.v[i]]); state.v[i] = x; render();
    if (K.check(state.g.runs, state.v)) finish();
  }
  function undo() {
    if (state.doneAt || !state.hist.length) return;
    var h = state.hist.pop(); state.v[h[0]] = h[1]; state.sel = h[0]; render(); setMsg('Step undone.');
  }
  function hint() {
    if (state.doneAt) return;
    var v = state.v, s = state.g.sol, i, pick = -1, wrong = false;
    for (i = 0; i < v.length; i++) if (v[i] && v[i] !== s[i]) { pick = i; wrong = true; break; }
    if (pick < 0) { // empty square in the shortest unfinished run
      var best = 1e9;
      state.g.runs.forEach(function (rn) { var e = rn.cells.filter(function (x) { return !v[x]; }); if (e.length && e.length < best) { best = e.length; pick = e[0]; } });
    }
    if (pick < 0) return;
    state.hints++; state.sel = pick; put(pick, s[pick]);
    if (!state.doneAt) setMsg('Hint: row ' + (Math.floor(pick / state.n) + 1) + ', column ' + (pick % state.n + 1) + ' is ' + s[pick] + '.' + (wrong ? ' It had a wrong number.' : ''));
  }
  function finish() {
    state.doneAt = Date.now(); clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time);
    setMsg('✅ Every run adds up – solved in ' + fmt(time) + '!', 'ok');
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
    for (var i = 0; i < state.n; i++) rows.push(state.g.w.slice(i * state.n, i * state.n + state.n).map(function (x) { return x ? '🟩' : '⬛'; }).join(''));
    return 'Kakuro Unlimited ' + label + ' ✅ ' + state.n + '×' + state.n + ' in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : '') +
      '\n' + rows.join('\n') + '\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=medium&p=' + ((store.get('last_medium', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'You solved the ' + state.n + '×' + state.n + ' kakuro in ' + fmt(time) + (state.hints ? ' with ' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') : '') + '.';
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

  boardEl.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b) { state.sel = +b.getAttribute('data-i'); render(); } });
  padEl.addEventListener('click', function (e) { var b = e.target.closest('[data-num]'); if (b) put(state.sel, +b.getAttribute('data-num')); });
  document.addEventListener('keydown', function (e) {
    if (!state || state.doneAt || e.ctrlKey || e.metaKey || e.altKey || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
    var n = state.n, s = state.sel, k = e.key;
    if (k >= '1' && k <= '9') put(s, +k);
    else if (k === '0' || k === 'Backspace' || k === 'Delete') put(s, 0);
    else if (/^Arrow/.test(k)) {
      var r = Math.floor(s / n), c = s % n;
      var j = 0;
      do { if (k === 'ArrowUp') r = (r + n - 1) % n; else if (k === 'ArrowDown') r = (r + 1) % n; else if (k === 'ArrowLeft') c = (c + n - 1) % n; else c = (c + 1) % n; } while (!state.g.w[r * n + c] && ++j < n);
      if (!state.g.w[r * n + c]) return;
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
  root.querySelector('[data-action="restart"]').addEventListener('click', function () { load(state.level, state.id); });
  root.querySelector('[data-action="hint"]').addEventListener('click', hint);
  root.querySelector('[data-action="new"]').addEventListener('click', function () {
    hideWin();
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
  window.__kakuro = function () { return state; }; // used by our automated browser tests
})();
