/* Unlimited Dailies - nonogram game UI */
(function () {
  'use strict';
  var N = window.NonogramCore;
  var root = document.getElementById('ngame');
  if (!N || !root) return;
  var boardEl = root.querySelector('.ngrid'), msgEl = root.querySelector('.game-msg'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modeBtn = root.querySelector('[data-action="mode"]'), modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 11, 5); // our daily nonogram #1
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_ng_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_ng_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var state = null, tick = null, mode = 1, paint = null, stroke = null;

  function dayKey(t) { return new Date(t).toISOString().slice(0, 10); }
  function dailyNumber() { var d = new Date(); return Math.floor((Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) - EPOCH) / 86400000) + 1; }
  function fmt(ms) { var s = Math.floor(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function setMsg(t, kind) { msgEl.textContent = t; msgEl.className = 'game-msg' + (kind ? ' ' + kind : ''); }
  function query() { return state.level === 'daily' ? '?daily=' + state.id : '?level=' + state.level + '&p=' + state.id; }

  function load(level, id) {
    var today = dailyNumber();
    if (level === 'daily' && !(id > 0 && id <= today)) id = today;
    var g = N.generate(level, level === 'daily' ? 700000 + id : id), n = g.sol.length, mark = [];
    for (var i = 0; i < n; i++) { mark.push([]); for (var j = 0; j < n; j++) mark[i].push(0); }
    state = { level: level, id: id, g: g, n: n, mark: mark, hist: [], start: 0, doneAt: 0, hints: 0 };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id : N.LEVELS[level].label + ' #' + id;
    setMsg('Fill squares so each row and column matches its numbers. Drag to paint several squares; switch to ✕ to mark squares you know are empty.');
    clearInterval(tick); timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    boardEl.classList.remove('solved');
    build();
  }
  function build() {
    var n = state.n, g = state.g, h = '<span class="ncorner"></span>', maxR = 1;
    g.rows.forEach(function (c) { maxR = Math.max(maxR, c.join(' ').length); });
    var avail = Math.min(root.clientWidth || 360, 520), clueW = maxR * 8 + 12, cs = Math.max(16, Math.min(40, Math.floor((avail - clueW - 4) / n)));
    boardEl.style.gridTemplateColumns = 'auto repeat(' + n + ',' + cs + 'px)';
    boardEl.style.setProperty('--cs', cs + 'px');
    for (var j = 0; j < n; j++) h += '<span class="nclue col" data-cc="' + j + '">' + g.cols[j].join('<br>') + '</span>';
    for (var i = 0; i < n; i++) {
      h += '<span class="nclue row" data-rc="' + i + '">' + g.rows[i].join(' ') + '</span>';
      for (j = 0; j < n; j++) h += '<button type="button" class="ncell' + (n >= 10 && j % 5 === 4 && j < n - 1 ? ' br5' : '') + (n >= 10 && i % 5 === 4 && i < n - 1 ? ' bb5' : '') + '" data-r="' + i + '" data-c="' + j + '" aria-label="Row ' + (i + 1) + ' column ' + (j + 1) + '"></button>';
    }
    boardEl.innerHTML = h;
    for (i = 0; i < n; i++) { paintCell(i, 0, true); updClues(i, 0); }
  }
  function cellEl(i, j) { return boardEl.querySelector('[data-r="' + i + '"][data-c="' + j + '"]'); }
  function paintCell(i, j, row) {
    if (row) { for (var c = 0; c < state.n; c++) paintCell(i, c); return; }
    var e = cellEl(i, j), v = state.mark[i][j];
    e.className = e.className.replace(/ (on|x)\b/g, '') + (v === 1 ? ' on' : v === 2 ? ' x' : '');
  }
  function lineOk(isRow, k) {
    var a = [];
    for (var x = 0; x < state.n; x++) a.push(isRow ? state.mark[k][x] : state.mark[x][k]);
    return JSON.stringify(N.lineClue(a)) === JSON.stringify(isRow ? state.g.rows[k] : state.g.cols[k]);
  }
  function updClues(i, j) {
    boardEl.querySelector('[data-rc="' + i + '"]').classList.toggle('ok', lineOk(true, i));
    boardEl.querySelector('[data-cc="' + j + '"]').classList.toggle('ok', lineOk(false, j));
  }
  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }
  function set(i, j, v) {
    if (state.mark[i][j] === v) return;
    if (stroke) stroke.push([i, j, state.mark[i][j]]); else state.hist.push([[i, j, state.mark[i][j]]]);
    state.mark[i][j] = v; paintCell(i, j); updClues(i, j);
  }
  function solvedNow() { if (!state.doneAt && N.check(state.g.rows, state.g.cols, state.mark)) finish(); }
  function down(i, j) {
    if (state.doneAt) return;
    startClock();
    var cur = state.mark[i][j];
    paint = cur === mode ? 0 : mode;
    stroke = [];
    set(i, j, paint);
  }
  function up() {
    if (stroke && stroke.length) state.hist.push(stroke);
    stroke = null; paint = null;
    solvedNow();
  }
  function undo() {
    if (state.doneAt || !state.hist.length) return;
    var s = state.hist.pop();
    for (var k = s.length - 1; k >= 0; k--) { state.mark[s[k][0]][s[k][1]] = s[k][2]; paintCell(s[k][0], s[k][1]); updClues(s[k][0], s[k][1]); }
    setMsg('Step undone.');
  }
  function hint() {
    if (state.doneAt) return;
    startClock();
    var n = state.n, sol = state.g.sol, i, j;
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) {
      var m = state.mark[i][j];
      if ((m === 1 && !sol[i][j]) || (m === 2 && sol[i][j])) {
        state.hints++; set(i, j, sol[i][j] ? 1 : 2);
        setMsg('Hint: row ' + (i + 1) + ', column ' + (j + 1) + (sol[i][j] ? ' must be filled.' : ' must stay empty.') + ' It was marked the wrong way.');
        return solvedNow();
      }
    }
    // no mistakes: find a square that one row or column already forces
    var known = state.mark.map(function (r) { return r.map(function (v) { return v === 1 ? 1 : v === 2 ? 0 : -1; }); });
    for (var pass = 0; pass < 2; pass++) for (var k = 0; k < n; k++) {
      var isRow = pass === 0, line = [];
      for (var x = 0; x < n; x++) line.push(isRow ? known[k][x] : known[x][k]);
      var res = N.solveLine(isRow ? state.g.rows[k] : state.g.cols[k], line);
      if (!res) continue;
      for (x = 0; x < n; x++) if (line[x] === -1 && res[x] !== -1) {
        i = isRow ? k : x; j = isRow ? x : k;
        state.hints++; set(i, j, res[x] ? 1 : 2);
        setMsg('Hint: look at ' + (isRow ? 'row ' + (k + 1) : 'column ' + (k + 1)) + ' (' + ((isRow ? state.g.rows : state.g.cols)[k].join(' ') || '0') + ') – square ' + (x + 1) + ' can only be ' + (res[x] ? 'filled.' : 'empty.'));
        return solvedNow();
      }
    }
  }
  function finish() {
    state.doneAt = Date.now(); clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time);
    boardEl.classList.add('solved');
    setMsg('✅ Every row and column matches – picture solved in ' + fmt(time) + '!', 'ok');
    record(time);
    setTimeout(function () { showWin(time); }, 700);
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
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { var s = stats[k]; if (s) parts.push(N.LEVELS[k].label + ': ' + s.solved + ' solved' + (s.best ? ', best ' + fmt(s.best) : '')); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }
  function shareText(time) {
    var label = state.level === 'daily' ? 'Daily #' + state.id : N.LEVELS[state.level].label + ' #' + state.id;
    return 'Nonogram Unlimited ' + label + ' ✅ ' + state.n + '×' + state.n + ' in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : ' 🧩 no hints') +
      '\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=medium&p=' + ((store.get('last_medium', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'You uncovered the ' + state.n + '×' + state.n + ' picture in ' + fmt(time) + (state.hints ? ' with ' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') : '') + '.';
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
  function setMode(m) { mode = m; modeBtn.textContent = m === 1 ? 'Mode: ■ Fill' : 'Mode: ✕ Empty'; modeBtn.setAttribute('aria-pressed', m === 2 ? 'true' : 'false'); }

  boardEl.addEventListener('pointerdown', function (e) {
    var b = e.target.closest('[data-r]'); if (!b) return;
    e.preventDefault();
    if (e.button === 2) { var keep = mode; mode = 2; down(+b.dataset.r, +b.dataset.c); mode = keep; } else down(+b.dataset.r, +b.dataset.c);
  });
  boardEl.addEventListener('pointermove', function (e) {
    if (paint === null || state.doneAt) return;
    var t = document.elementFromPoint(e.clientX, e.clientY), b = t && t.closest && t.closest('.ngrid [data-r]');
    if (b) set(+b.dataset.r, +b.dataset.c, paint);
  });
  document.addEventListener('pointerup', function () { if (paint !== null) up(); });
  document.addEventListener('pointercancel', function () { if (paint !== null) up(); });
  boardEl.addEventListener('contextmenu', function (e) { e.preventDefault(); });
  boardEl.addEventListener('click', function (e) { // keyboard (Enter/Space) only; pointer input is handled above
    if (e.detail !== 0) return;
    var b = e.target.closest('[data-r]'); if (!b) return;
    down(+b.dataset.r, +b.dataset.c); up();
  });
  root.querySelectorAll('[data-level-btn]').forEach(function (b) {
    b.addEventListener('click', function () {
      var lv = b.getAttribute('data-level-btn');
      b.blur();
      load(lv, lv === 'daily' ? 0 : (store.get('last_' + lv, 0) || 0) + (state && state.level === lv ? 1 : 0) || 1);
    });
  });
  modeBtn.addEventListener('click', function () { setMode(mode === 1 ? 2 : 1); });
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
    if (!N.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
  }
  setMode(1);
  load(lv, pid);
  renderStats();
  window.__nonogram = function () { return state; }; // used by our automated browser tests
})();
