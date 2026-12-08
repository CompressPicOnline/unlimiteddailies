/* Unlimited Dailies - Kakuro solver UI: the user draws their own board and clues (search runs in a Web Worker) */
(function () {
  'use strict';
  var K = window.KakuroCore, form = document.getElementById('kksolver'), out = document.getElementById('kksolver-out');
  if (!K || !form) return;
  var boardEl = form.querySelector('.kgrid'), sizeEl = form.querySelector('[name=size]'), aEl = form.querySelector('[name=across]'), dEl = form.querySelector('[name=down]'), selEl = form.querySelector('[data-sel]');
  var n = 7, w = [], clue = {}, sel = -1, sol = null, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="kakuro-core.js"]').src); } catch (e) { worker = null; }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  function render() {
    var h = '';
    boardEl.style.setProperty('--kn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',1fr)';
    for (var i = 0; i < n * n; i++) {
      var lab = 'Row ' + (Math.floor(i / n) + 1) + ' column ' + (i % n + 1), s = i === sel ? ' sel' : '';
      if (w[i]) h += '<button type="button" class="kcell' + s + '" data-i="' + i + '" aria-label="' + lab + ', white">' + (sol ? sol[i] : '') + '</button>';
      else { var c = clue[i] || {}; h += '<button type="button" class="kblk clue' + s + '" data-i="' + i + '" aria-label="' + lab + ', black' + (c.d ? ', down ' + c.d : '') + (c.a ? ', across ' + c.a : '') + '">' + (c.a ? '<i class="ka">' + c.a + '</i>' : '') + (c.d ? '<i class="kd">' + c.d + '</i>' : '') + '</button>'; }
    }
    boardEl.innerHTML = h;
    if (sel < 0) selEl.textContent = 'Tap a square to choose it.';
    else selEl.textContent = 'Row ' + (Math.floor(sel / n) + 1) + ', column ' + (sel % n + 1) + ' is ' + (w[sel] ? 'white.' : 'black – type its clues below.');
    form.querySelector('[data-toggle]').textContent = sel >= 0 && !w[sel] ? 'Make it white' : 'Make it black';
  }
  function reset(size, g) {
    n = size; clue = {}; sel = -1; sol = null; out.innerHTML = '';
    w = g ? g.w.slice() : Array.from({ length: n * n }, function (_, i) { return i >= n && i % n ? 1 : 0; });
    if (g) g.runs.forEach(function (rn) { (clue[rn.clue] = clue[rn.clue] || {})[rn.dir] = rn.t; });
    render();
  }
  boardEl.addEventListener('click', function (e) {
    var b = e.target.closest('[data-i]'); if (!b) return;
    sel = +b.getAttribute('data-i'); var c = clue[sel] || {};
    aEl.value = c.a || ''; dEl.value = c.d || ''; render();
    if (!w[sel]) aEl.focus();
  });
  form.querySelector('[data-toggle]').addEventListener('click', function () {
    if (sel < 0) return msg('Tap a square first.', 'warn');
    w[sel] = w[sel] ? 0 : 1; if (w[sel]) delete clue[sel]; sol = null; render();
  });
  form.querySelector('[data-setclue]').addEventListener('click', function () {
    if (sel < 0 || w[sel]) return msg('Tap a black square first, then type its clues.', 'warn');
    var a = parseInt(aEl.value, 10), d = parseInt(dEl.value, 10), c = {};
    if (a) c.a = a; if (d) c.d = d;
    if ((a && (a < 1 || a > 45)) || (d && (d < 1 || d > 45))) return msg('A clue is a total from 1 to 45.', 'warn');
    clue[sel] = c; sol = null; out.innerHTML = ''; render();
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the clues.' : 'No answer: no filling fits all these clues. Check for a typing mistake or a square with the wrong colour.', 'warn');
    sol = r.sol; render();
    msg('Solved – the numbers are shown in the grid. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them.' : 'This is the only answer.'), 'ok');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    var runs = K.runsOf(n, w), miss = null;
    runs.forEach(function (rn) { var t = rn.clue >= 0 && clue[rn.clue] ? clue[rn.clue][rn.dir] : 0; rn.t = t; if (!t && !miss) miss = rn; });
    if (!runs.length) return msg('Make some squares white first.', 'warn');
    if (miss) { sel = miss.clue >= 0 ? miss.clue : -1; render(); return msg('A run has no clue: the black square at row ' + (Math.floor(miss.clue / n) + 1) + ', column ' + (miss.clue % n + 1) + ' needs its ' + (miss.dir === 'a' ? 'across' : 'down') + ' total.', 'warn'); }
    if (runs.some(function (rn) { return rn.cells.length > 9; })) return msg('A run can have at most 9 squares, because digits cannot repeat in a run.', 'warn');
    busy = true; msg('Solving…', '');
    var plain = runs.map(function (rn) { return { cells: rn.cells, t: rn.t }; });
    if (!worker) return setTimeout(function () { done(K.solve(n * n, plain, 6000)); }, 20);
    worker.onmessage = function (ev) { done(ev.data.r); };
    worker.onerror = function () { worker = null; done(K.solve(n * n, plain, 6000)); };
    worker.postMessage({ id: 1, N: n * n, runs: plain });
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '6'; reset(6, K.generate('easy', 1)); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
