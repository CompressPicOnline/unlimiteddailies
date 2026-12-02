/* Unlimited Dailies - Mathler-style target-number game UI */
(function () {
  'use strict';
  var N = window.MathlerCore;
  var root = document.getElementById('mgame');
  if (!N || !root) return;

  var boardEl = root.querySelector('.nboard'), keysEl = root.querySelector('.nkeys');
  var msgEl = root.querySelector('.game-msg'), targetEl = root.querySelector('[data-target]'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 11, 2); // Mathler-style daily #1
  var SHOW = { '*': '×', '/': '÷' }, KEYS = '1234567890+-*/';
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_m_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_m_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var state = null, tick = null;

  function show(c) { return SHOW[c] || c; }
  function dayKey(t) { return new Date(t).toISOString().slice(0, 10); }
  function dailyNumber() { var d = new Date(); return Math.floor((Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) - EPOCH) / 86400000) + 1; }
  function fmt(ms) { var s = Math.floor(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function setMsg(t, kind) { msgEl.textContent = t; msgEl.className = 'game-msg' + (kind ? ' ' + kind : ''); }
  function query() { return state.level === 'daily' ? '?daily=' + state.id : '?level=' + state.level + '&p=' + state.id; }

  function load(level, id) {
    var today = dailyNumber();
    if (level === 'daily' && !(id > 0 && id <= today)) id = today;
    var len = N.LEVELS[level].len, g = N.generate(level, level === 'daily' ? 700000 + id : id);
    state = { level: level, id: id, len: len, answer: g.expr, target: g.target, rows: [], cur: '', start: 0, doneAt: 0, won: false, hints: 0, known: {} };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id + ' · 6 squares' : N.LEVELS[level].label + ' · ' + len + ' squares #' + id;
    root.style.setProperty('--nl', len);
    targetEl.textContent = state.target;
    setMsg('Type a sum of ' + len + ' squares that equals ' + state.target + ' and press Enter.');
    clearInterval(tick); timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    render();
  }

  function render() {
    var html = '', colors = {};
    for (var r = 0; r < N.TRIES; r++) {
      var row = state.rows[r], txt = row ? row.eq : r === state.rows.length ? state.cur : '';
      html += '<div class="nrow" role="row">';
      for (var i = 0; i < state.len; i++) {
        var ch = txt[i] || '', cls = 'ncell', inner = show(ch);
        if (row) cls += ' f' + row.fb[i];
        else if (ch) cls += ' typed';
        else if (r === state.rows.length && !state.doneAt && state.known[i] !== undefined) { cls += ' known'; inner = '<small>' + show(state.known[i]) + '</small>'; }
        html += '<span class="' + cls + '" role="gridcell">' + inner + '</span>';
        if (row) colors[row.eq[i]] = Math.max(colors[row.eq[i]] === undefined ? -1 : colors[row.eq[i]], row.fb[i]);
      }
      html += '</div>';
    }
    boardEl.innerHTML = html;
    keysEl.querySelectorAll('[data-k]').forEach(function (b) { var c = colors[b.getAttribute('data-k')]; b.className = c === undefined ? '' : 'f' + c; });
  }

  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }

  function press(k) {
    if (state.doneAt) return;
    if (k === 'Enter') return submit();
    if (k === 'Backspace') { state.cur = state.cur.slice(0, -1); return render(); }
    if (KEYS.indexOf(k) < 0 || state.cur.length >= state.len) return;
    startClock(); state.cur += k; render();
  }

  function submit() {
    var w = N.why(state.cur, state.len, state.target);
    if (w) { setMsg(w, 'warn'); boardEl.children[state.rows.length].classList.add('shake'); return; }
    var win = N.solved(state.cur, state.answer, state.target), fb = win ? state.cur.split('').map(function () { return 2; }) : N.feedback(state.cur, state.answer);
    state.rows.push({ eq: state.cur, fb: fb }); state.cur = '';
    if (win) return finish(true);
    if (state.rows.length >= N.TRIES) return finish(false);
    render();
    setMsg((N.TRIES - state.rows.length) + ' guesses left. Green = right square, orange = in the answer but elsewhere, grey = not in it.');
  }

  function finish(won) {
    state.doneAt = Date.now(); state.won = won; clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time); render();
    setMsg(won ? 'Solved in ' + state.rows.length + '/' + N.TRIES + '! 🎉' : 'Out of guesses – the answer was ' + state.answer.replace(/[*\/]/g, show), won ? 'ok' : 'warn');
    record(won, time);
    setTimeout(function () { showWin(time); }, 600);
  }

  function record(won, time) {
    var stats = store.get('stats', {}), s = stats[state.level] || { played: 0, solved: 0, best: 0 };
    s.played++; if (won) { s.solved++; if (!s.best || time < s.best) s.best = time; }
    stats[state.level] = s; store.set('stats', stats);
    if (state.level === 'daily' && state.id === dailyNumber()) {
      var last = store.get('daily_last', ''), today = dayKey(Date.now()), st = store.get('streak', 0);
      if (last !== today) st = won ? (last === dayKey(Date.now() - 86400000) ? st + 1 : 1) : 0;
      store.set('streak', st); store.set('daily_last', today);
    }
    renderStats();
  }
  function renderStats() {
    var el = root.querySelector('[data-stats]'), stats = store.get('stats', {}), parts = [];
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { var s = stats[k]; if (s) parts.push(N.LEVELS[k].label + ': ' + s.solved + '/' + s.played + ' solved' + (s.best ? ', best ' + fmt(s.best) : '')); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }

  function shareText(time) {
    var label = (state.level === 'daily' ? 'Daily #' + state.id : N.LEVELS[state.level].label + ' #' + state.id) + ' (target ' + state.target + ')';
    var grid = state.rows.map(function (r) { return r.fb.map(function (v) { return ['⬛', '🟧', '🟩'][v]; }).join(''); }).join('\n');
    return 'Mathler Unlimited ' + label + ' ' + (state.won ? state.rows.length : 'X') + '/' + N.TRIES + ' in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : '') +
      '\n' + grid + '\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=hard&p=' + ((store.get('last_hard', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('#win-title').textContent = state.won ? '🎯 Target hit!' : '🧮 So close!';
    modal.querySelector('[data-win-text]').textContent = state.won ? 'Solved in ' + state.rows.length + ' of ' + N.TRIES + ' guesses, ' + fmt(time) + '.' : 'The answer was ' + state.answer.replace(/[*\/]/g, show) + '. Try another one!';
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

  function hint() {
    if (state.doneAt) return;
    var green = {};
    state.rows.forEach(function (r) { r.fb.forEach(function (v, i) { if (v === 2) green[i] = 1; }); });
    for (var i = 0; i < state.len; i++) if (!green[i] && state.known[i] === undefined) {
      startClock(); state.hints++; state.known[i] = state.answer[i]; render();
      setMsg('Hint: square ' + (i + 1) + ' is ' + show(state.answer[i]) + ' (shown small in your current row).');
      return;
    }
    setMsg('Every square is already known – just type them in!');
  }
  function restart() { load(state.level, state.id); }

  keysEl.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) press(b.getAttribute('data-k') || b.getAttribute('data-key')); });
  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey || (modal && !modal.hidden) || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
    var k = e.key === 'x' || e.key === 'X' ? '*' : e.key === ':' ? '/' : e.key;
    if (k === 'Enter' || k === 'Backspace' || KEYS.indexOf(k) >= 0) { e.preventDefault(); press(k); }
  });
  root.querySelectorAll('[data-level-btn]').forEach(function (b) {
    b.addEventListener('click', function () {
      var lv = b.getAttribute('data-level-btn');
      b.blur();
      load(lv, lv === 'daily' ? 0 : (store.get('last_' + lv, 0) || 0) + (state && state.level === lv ? 1 : 0) || 1);
    });
  });
  root.querySelector('[data-action="restart"]').addEventListener('click', restart);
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
    if (!N.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
    if (lv === 'daily') pid = 0;
  }
  load(lv, pid);
  renderStats();
  window.__mathler = function () { return state; }; // used by our automated browser tests
})();
