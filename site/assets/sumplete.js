/* Unlimited Dailies - Sumplete-style game UI */
(function () {
  'use strict';
  var S = window.SumpleteCore;
  var root = document.getElementById('sgame');
  if (!S || !root) return;
  var boardEl = root.querySelector('.sgrid'), msgEl = root.querySelector('.game-msg'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 11, 4); // Sumplete-style daily #1
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_sp_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_sp_' + k, JSON.stringify(v)); } catch (e) {} }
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
    var g = S.generate(level, level === 'daily' ? 700000 + id : id), n = g.grid.length, mark = [];
    for (var i = 0; i < n; i++) { mark.push([]); for (var j = 0; j < n; j++) mark[i].push(0); }
    state = { level: level, id: id, g: g, n: n, mark: mark, hist: [], start: 0, doneAt: 0, hints: 0 };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id : S.LEVELS[level].label + ' #' + id;
    setMsg('Tap a number to cross it out (tap again to circle it as kept). Make every row and column match its total.');
    clearInterval(tick); timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    render();
  }
  function sums() {
    var n = state.n, g = state.g, rs = [], cs = [];
    for (var i = 0; i < n; i++) { rs.push(0); cs.push(0); }
    for (i = 0; i < n; i++) for (var j = 0; j < n; j++) if (state.mark[i][j] !== 1) { rs[i] += g.grid[i][j]; cs[j] += g.grid[i][j]; }
    return { rs: rs, cs: cs };
  }
  function render() {
    var n = state.n, g = state.g, s = sums(), h = '';
    boardEl.style.gridTemplateColumns = 'repeat(' + (n + 1) + ',1fr)';
    boardEl.style.maxWidth = Math.min(64 * (n + 1), 460) + 'px';
    for (var i = 0; i < n; i++) {
      for (var j = 0; j < n; j++) {
        var m = state.mark[i][j];
        h += '<button type="button" class="scell' + (m === 1 ? ' del' : m === 2 ? ' keep' : '') + '" data-r="' + i + '" data-c="' + j + '" aria-label="' + g.grid[i][j] + (m === 1 ? ', crossed out' : m === 2 ? ', kept' : '') + '">' + g.grid[i][j] + '</button>';
      }
      h += '<span class="stot' + (s.rs[i] === g.rows[i] ? ' ok' : '') + '" title="Row total">' + g.rows[i] + '</span>';
    }
    for (j = 0; j < n; j++) h += '<span class="stot' + (s.cs[j] === g.cols[j] ? ' ok' : '') + '" title="Column total">' + g.cols[j] + '</span>';
    boardEl.innerHTML = h + '<span></span>';
  }
  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }
  function setMark(i, j, v) {
    state.hist.push([i, j, state.mark[i][j]]);
    state.mark[i][j] = v; render();
    var del = state.mark.map(function (r) { return r.map(function (m) { return m === 1; }); });
    if (S.check(state.g.grid, state.g.rows, state.g.cols, del)) finish();
  }
  function tap(i, j) {
    if (state.doneAt) return;
    startClock();
    setMark(i, j, (state.mark[i][j] + 1) % 3);
  }
  function undo() {
    if (state.doneAt || !state.hist.length) return;
    var h = state.hist.pop(); state.mark[h[0]][h[1]] = h[2]; render(); setMsg('Step undone.');
  }
  function hint() {
    if (state.doneAt) return;
    startClock();
    var n = state.n, k = state.g.keep, best = null;
    for (var i = 0; i < n && !best; i++) for (var j = 0; j < n; j++) {
      var m = state.mark[i][j];
      if ((m === 1 && k[i][j]) || (m === 2 && !k[i][j])) { best = [i, j, 'wrong']; break; }
    }
    for (i = 0; i < n && !best; i++) for (j = 0; j < n; j++) if (state.mark[i][j] === 0) { best = [i, j, k[i][j] ? 'keep' : 'del']; break; }
    if (!best) return;
    state.hints++;
    var v = state.g.grid[best[0]][best[1]], where = 'row ' + (best[0] + 1) + ', column ' + (best[1] + 1);
    setMark(best[0], best[1], best[2] === 'wrong' ? (k[best[0]][best[1]] ? 2 : 1) : best[2] === 'keep' ? 2 : 1);
    if (!state.doneAt) setMsg('Hint: the ' + v + ' in ' + where + (k[best[0]][best[1]] ? ' stays (circled).' : ' must be crossed out.') + (best[2] === 'wrong' ? ' It was marked the wrong way.' : ''));
  }
  function finish() {
    state.doneAt = Date.now(); clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time);
    setMsg('✅ Every row and column adds up – solved in ' + fmt(time) + '!', 'ok');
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
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { var s = stats[k]; if (s) parts.push(S.LEVELS[k].label + ': ' + s.solved + ' solved' + (s.best ? ', best ' + fmt(s.best) : '')); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }
  function shareText(time) {
    var label = state.level === 'daily' ? 'Daily #' + state.id : S.LEVELS[state.level].label + ' #' + state.id;
    var grid = state.g.keep.map(function (r) { return r.map(function () { return '🟩'; }).join(''); }).join('\n');
    return 'Sumplete Unlimited ' + label + ' ✅ ' + state.n + '×' + state.n + ' in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : '') +
      '\n' + grid + '\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=medium&p=' + ((store.get('last_medium', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'You balanced the ' + state.n + '×' + state.n + ' grid in ' + fmt(time) + (state.hints ? ' with ' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') : '') + '.';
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

  boardEl.addEventListener('click', function (e) { var b = e.target.closest('[data-r]'); if (b) tap(+b.getAttribute('data-r'), +b.getAttribute('data-c')); });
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
    if (!S.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
  }
  load(lv, pid);
  renderStats();
  window.__sumplete = function () { return state; }; // used by our automated browser tests
})();
