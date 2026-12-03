/* Unlimited Dailies - Digits-style numbers game UI */
(function () {
  'use strict';
  var D = window.DigitsCore;
  var root = document.getElementById('dgame');
  if (!D || !root) return;
  var tilesEl = root.querySelector('.dtiles'), opsEl = root.querySelector('.dops'), logEl = root.querySelector('.dlog');
  var msgEl = root.querySelector('.game-msg'), targetEl = root.querySelector('[data-target]'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 11, 3); // Digits-style daily #1
  var EMO = { '+': '➕', '-': '➖', '*': '✖️', '/': '➗' };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_d_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_d_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var state = null, tick = null;

  function dayKey(t) { return new Date(t).toISOString().slice(0, 10); }
  function dailyNumber() { var d = new Date(); return Math.floor((Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) - EPOCH) / 86400000) + 1; }
  function fmt(ms) { var s = Math.floor(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function setMsg(t, kind) { msgEl.textContent = t; msgEl.className = 'game-msg' + (kind ? ' ' + kind : ''); }
  function query() { return state.level === 'daily' ? '?daily=' + state.id : '?level=' + state.level + '&p=' + state.id; }

  function load(level, id) {
    var today = dailyNumber();
    if (level === 'daily' && !(id > 0 && id <= today)) id = today;
    var g = D.generate(level, level === 'daily' ? 900000 + id : id);
    state = { level: level, id: id, nums: g.nums, target: g.target, tiles: g.nums.slice(), hist: [], sel: -1, op: '', start: 0, doneAt: 0, hints: 0 };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id : D.LEVELS[level].label + ' #' + id;
    targetEl.textContent = state.target;
    setMsg('Tap a number, a sign, then another number to combine them. Reach ' + state.target + '.');
    clearInterval(tick); timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    render();
  }

  function render() {
    tilesEl.innerHTML = state.tiles.map(function (v, i) {
      return v === null ? '<span class="dtile empty"></span>' :
        '<button type="button" class="dtile' + (i === state.sel ? ' sel' : '') + (v === state.target ? ' hit' : '') + '" data-i="' + i + '" aria-pressed="' + (i === state.sel) + '">' + v + '</button>';
    }).join('');
    opsEl.querySelectorAll('[data-op]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-op') === state.op ? 'true' : 'false'); });
    logEl.innerHTML = state.hist.map(function (h) { return '<li>' + D.fmtStep(h.step) + '</li>'; }).join('');
  }

  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }

  function tapTile(i) {
    if (state.doneAt) return;
    startClock();
    if (state.sel < 0 || !state.op) { state.sel = state.sel === i ? -1 : i; state.op = ''; return render(); }
    if (i === state.sel) { state.sel = -1; state.op = ''; return render(); }
    var a = state.tiles[state.sel], b = state.tiles[i], r = D.apply(a, state.op, b);
    if (r === null) {
      setMsg(state.op === '-' ? a + ' − ' + b + ' would not be a positive number. Try the other order.' : a + ' ÷ ' + b + ' is not a whole number.', 'warn');
      state.op = ''; return render();
    }
    state.hist.push({ tiles: state.tiles.slice(), step: { a: a, op: state.op, b: b, r: r } });
    state.tiles[i] = r; state.tiles[state.sel] = null; state.sel = -1; state.op = '';
    render();
    if (r === state.target) return finish();
    if (state.tiles.filter(function (v) { return v !== null; }).length === 1) setMsg('No numbers left to combine – press Undo or Restart.', 'warn');
    else setMsg(D.fmtStep(state.hist[state.hist.length - 1].step) + '. Keep going – target ' + state.target + '.');
  }
  function tapOp(op) {
    if (state.doneAt) return;
    if (state.sel < 0) { setMsg('Pick a number first, then the sign.', 'warn'); return; }
    state.op = state.op === op ? '' : op; render();
  }
  function undo() {
    if (state.doneAt || !state.hist.length) return;
    state.tiles = state.hist.pop().tiles; state.sel = -1; state.op = ''; render();
    setMsg('Step undone.');
  }
  function hint() {
    if (state.doneAt) return;
    startClock();
    var left = state.tiles.filter(function (v) { return v !== null; }), sol = D.solve(left, state.target, 1500);
    if (!sol.exact) { setMsg('The target cannot be reached from these numbers any more – press Undo.', 'warn'); return; }
    state.hints++;
    setMsg('Hint: try ' + D.fmtStep(sol.steps[0]) + ' (' + sol.steps.length + ' step' + (sol.steps.length > 1 ? 's' : '') + ' to go).');
  }

  function finish() {
    state.doneAt = Date.now(); clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time);
    setMsg('🎯 ' + state.target + ' reached in ' + state.hist.length + ' step' + (state.hist.length > 1 ? 's' : '') + '!', 'ok');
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
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { var s = stats[k]; if (s) parts.push(D.LEVELS[k].label + ': ' + s.solved + ' solved' + (s.best ? ', best ' + fmt(s.best) : '')); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }
  function shareText(time) {
    var label = state.level === 'daily' ? 'Daily #' + state.id : D.LEVELS[state.level].label + ' #' + state.id;
    return 'Digits Unlimited ' + label + ' 🎯 ' + state.target + ' in ' + state.hist.length + ' steps, ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : '') +
      '\n' + state.hist.map(function (h) { return EMO[h.step.op]; }).join('') + '\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=hard&p=' + ((store.get('last_hard', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'You made ' + state.target + ' in ' + state.hist.length + ' step' + (state.hist.length > 1 ? 's' : '') + ' and ' + fmt(time) + '.';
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

  tilesEl.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b) tapTile(+b.getAttribute('data-i')); });
  opsEl.addEventListener('click', function (e) { var b = e.target.closest('[data-op]'); if (b) tapOp(b.getAttribute('data-op')); });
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
    if (state.level === 'daily') load('hard', (store.get('last_hard', 0) || 0) + 1); else load(state.level, state.id + 1);
  });
  if (modal) {
    modal.querySelector('[data-close]').addEventListener('click', hideWin);
    modal.addEventListener('click', function (e) { if (e.target === modal) hideWin(); });
  }

  var q = new URLSearchParams(location.search), lv = q.get('level'), pid = parseInt(q.get('p'), 10), dn = parseInt(q.get('daily'), 10);
  if (dn > 0) { lv = 'daily'; pid = dn; }
  else {
    if (!D.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
  }
  load(lv, pid);
  renderStats();
  window.__digits = function () { return state; }; // used by our automated browser tests
})();
