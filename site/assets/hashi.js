/* Unlimited Dailies - Hashi game UI (boards are built in a Web Worker) */
(function () {
  'use strict';
  var H = window.HashiCore;
  var root = document.getElementById('hgame');
  if (!H || !root) return;
  var boardEl = root.querySelector('.hgrid'), msgEl = root.querySelector('.game-msg'), timerEl = root.querySelector('[data-timer]'), titleEl = root.querySelector('[data-puzzle-title]');
  var modal = document.getElementById('win-modal');
  var EPOCH = Date.UTC(2026, 11, 9); // Hashi daily #1
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('ud_hs_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('ud_hs_' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var state = null, tick = null, worker = null, reqId = 0;
  try { worker = new Worker(document.querySelector('script[src*="hashi-core.js"]').src); } catch (e) { worker = null; }
  function build(level, seed, cb) {
    var id = ++reqId;
    if (!worker) { setTimeout(function () { cb(H.generate(level, seed)); }, 20); return; }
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
    state = { level: level, id: id, g: g, n: g.n, b: new Array(g.edges.length).fill(0), sel: -1, hist: [], start: 0, doneAt: 0, hints: 0 };
    if (level !== 'daily') store.set('last_' + level, id);
    root.querySelectorAll('[data-level-btn]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-level-btn') === level ? 'true' : 'false'); });
    titleEl.textContent = level === 'daily' ? 'Daily #' + id : H.LEVELS[level].label + ' #' + id;
    setMsg('Tap an island, then a neighbouring island in the same row or column to add a bridge. Tap again for a double bridge, a third time to remove it.');
    clearInterval(tick); timerEl.textContent = '0:00';
    if (history.replaceState) history.replaceState(null, '', location.pathname + query());
    render();
  }
  function totals() { var t = new Array(state.g.islands.length).fill(0); state.g.edges.forEach(function (e, j) { t[e.a] += state.b[j]; t[e.b] += state.b[j]; }); return t; }
  function render() {
    var n = state.n, g = state.g, t = totals(), svg = '', h = '';
    g.edges.forEach(function (e, j) {
      var k = state.b[j]; if (!k) return;
      var A = g.islands[e.a], B = g.islands[e.b], o = k === 2 ? [-0.12, 0.12] : [0];
      o.forEach(function (d) {
        svg += '<line x1="' + (A.c + 0.5 + (e.h ? 0 : d)) + '" y1="' + (A.r + 0.5 + (e.h ? d : 0)) + '" x2="' + (B.c + 0.5 + (e.h ? 0 : d)) + '" y2="' + (B.r + 0.5 + (e.h ? d : 0)) + '"/>';
      });
    });
    g.islands.forEach(function (s, i) {
      var cls = t[i] === s.v ? ' ok' : t[i] > s.v ? ' bad' : '';
      h += '<button type="button" class="hisl' + cls + (i === state.sel ? ' sel' : '') + '" data-i="' + i + '" style="left:' + (s.c * 100 / n) + '%;top:' + (s.r * 100 / n) + '%" aria-label="Island ' + s.v + ', row ' + (s.r + 1) + ' column ' + (s.c + 1) + ', ' + t[i] + ' bridges">' + s.v + '</button>';
    });
    boardEl.style.setProperty('--hn', n);
    boardEl.innerHTML = '<svg viewBox="0 0 ' + n + ' ' + n + '" aria-hidden="true">' + svg + '</svg>' + h;
  }
  function edgeBetween(a, b) { var es = state.g.edges; for (var j = 0; j < es.length; j++) if ((es[j].a === a && es[j].b === b) || (es[j].a === b && es[j].b === a)) return j; return -1; }
  function cycle(j) {
    if (state.doneAt) return;
    var nv = (state.b[j] + 1) % 3;
    if (nv && state.g.edges[j].x.some(function (f) { return state.b[f]; })) return setMsg('Bridges cannot cross. Remove the crossing bridge first.', 'warn');
    startClock();
    state.hist.push([j, state.b[j]]); state.b[j] = nv; render();
    setMsg(nv === 2 ? 'Double bridge.' : nv ? 'Bridge added.' : 'Bridge removed.');
    if (H.check(state.n, state.g.islands, state.g.edges, state.b)) finish();
  }
  function tap(i) {
    if (state.doneAt) return;
    if (state.sel < 0 || state.sel === i) { state.sel = state.sel === i ? -1 : i; render(); return; }
    var j = edgeBetween(state.sel, i);
    if (j < 0) { state.sel = i; render(); return setMsg('Those islands are not neighbours in a straight line. Island selected – now tap a neighbour.'); }
    state.sel = -1; cycle(j);
  }
  function startClock() {
    if (state.start) return;
    state.start = Date.now();
    tick = setInterval(function () { if (!state.doneAt) timerEl.textContent = fmt(Date.now() - state.start); }, 500);
  }
  function undo() {
    if (state.doneAt || !state.hist.length) return;
    var h = state.hist.pop(); state.b[h[0]] = h[1]; render(); setMsg('Step undone.');
  }
  function hint() {
    if (state.doneAt) return;
    var b = state.b, s = state.g.sol, j, pick = -1;
    for (j = 0; j < b.length; j++) if (b[j] > s[j]) { pick = j; break; }
    if (pick < 0) for (j = 0; j < b.length; j++) if (b[j] < s[j]) { pick = j; break; }
    if (pick < 0) return;
    var e = state.g.edges[pick], A = state.g.islands[e.a], B = state.g.islands[e.b], wrong = b[pick] > s[pick];
    startClock(); state.hints++;
    state.g.edges[pick].x.forEach(function (f) { if (b[f] && !s[f]) { state.hist.push([f, b[f]]); b[f] = 0; } });
    state.hist.push([pick, b[pick]]); b[pick] = s[pick]; state.sel = -1; render();
    if (H.check(state.n, state.g.islands, state.g.edges, b)) return finish();
    setMsg('Hint: the ' + A.v + ' at row ' + (A.r + 1) + ', column ' + (A.c + 1) + ' and the ' + B.v + ' at row ' + (B.r + 1) + ', column ' + (B.c + 1) + ' need ' + (s[pick] === 2 ? 'a double bridge' : s[pick] ? 'one bridge' : 'no bridge') + '.' + (wrong ? ' You had too many there.' : ''));
  }
  function finish() {
    state.doneAt = Date.now(); clearInterval(tick);
    var time = state.doneAt - (state.start || state.doneAt);
    timerEl.textContent = fmt(time);
    setMsg('✅ All islands joined – solved in ' + fmt(time) + '!', 'ok');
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
    ['easy', 'medium', 'hard', 'expert', 'daily'].forEach(function (k) { var s = stats[k]; if (s) parts.push(H.LEVELS[k].label + ': ' + s.solved + ' solved' + (s.best ? ', best ' + fmt(s.best) : '')); });
    var st = store.get('streak', 0); if (st) parts.push('Daily streak: ' + st);
    el.textContent = parts.length ? parts.join(' · ') : 'Solve a puzzle to start your stats.';
  }
  function shareText(time) {
    var label = state.level === 'daily' ? 'Daily #' + state.id : H.LEVELS[state.level].label + ' #' + state.id;
    return 'Hashi Unlimited ' + label + ' ✅ ' + state.g.islands.length + ' islands in ' + fmt(time) + (state.hints ? ' (' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') + ')' : '') +
      '\n🏝️🌉🏝️\n' + location.origin + location.pathname + query();
  }
  function nextUrl() {
    if (state.level === 'daily') return location.pathname + '?level=medium&p=' + ((store.get('last_medium', 0) || 0) + 1);
    return location.pathname + '?level=' + state.level + '&p=' + (state.id + 1);
  }
  function showWin(time) {
    if (!modal) return;
    modal.querySelector('[data-win-text]').textContent = 'You joined all ' + state.g.islands.length + ' islands in ' + fmt(time) + (state.hints ? ' with ' + state.hints + ' hint' + (state.hints > 1 ? 's' : '') : '') + '.';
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

  boardEl.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b) tap(+b.getAttribute('data-i')); });
  document.addEventListener('keydown', function (e) {
    if (!state || state.doneAt || state.sel < 0 || e.ctrlKey || e.metaKey || e.altKey || !/^Arrow/.test(e.key)) return;
    var s = state.g.islands[state.sel], dir = { ArrowRight: [0, 1], ArrowLeft: [0, -1], ArrowDown: [1, 0], ArrowUp: [-1, 0] }[e.key];
    for (var j = 0; j < state.g.edges.length; j++) {
      var ed = state.g.edges[j], o = ed.a === state.sel ? ed.b : ed.b === state.sel ? ed.a : -1; if (o < 0) continue;
      var t = state.g.islands[o];
      if (Math.sign(t.r - s.r) === dir[0] && Math.sign(t.c - s.c) === dir[1]) { var keep = state.sel; cycle(j); state.sel = keep; render(); var el = boardEl.querySelector('[data-i="' + keep + '"]'); if (el) el.focus(); e.preventDefault(); return; }
    }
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
    if (!H.LEVELS[lv] || lv === 'daily') lv = root.getAttribute('data-default') || 'easy';
    if (!(pid > 0)) pid = (store.get('last_' + lv, 0) || 0) + 1;
  }
  load(lv, pid);
  renderStats();
  window.__hashi = function () { return state; }; // used by our automated browser tests
})();
