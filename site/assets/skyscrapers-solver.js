/* Unlimited Dailies - Skyscrapers solver UI: the user types their own board (solved in a Web Worker) */
(function () {
  'use strict';
  var S = window.SkyscrapersCore, form = document.getElementById('ssolver'), out = document.getElementById('ssolver-out');
  if (!S || !form) return;
  var boardEl = form.querySelector('.sgrid'), padEl = form.querySelector('.kpad'), sizeEl = form.querySelector('[name=size]');
  // our own 4×4 example (made by our generator, not taken from any publication)
  var EX = { n: 4, giv: new Array(16).fill(0), t: [0, 4, 2, 3], r: [0, 0, 0, 3], b: [0, 1, 2, 2], l: [0, 0, 0, 0] };
  var b, sel = ['giv', 0], sol = null, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="skyscrapers-core.js"]').src); } catch (e) { worker = null; }
  function blank(n) { var z = function (k) { return new Array(k).fill(0); }; return { n: n, giv: z(n * n), t: z(n), r: z(n), b: z(n), l: z(n) }; }
  var NAMES = { t: 'above column ', b: 'below column ', l: 'left of row ', r: 'right of row ' };
  function clue(s, k) {
    var on = sel[0] === s && sel[1] === k;
    return '<button type="button" class="sclue tap' + (on ? ' sel' : '') + '" data-s="' + s + '" data-k="' + k + '" aria-label="Clue ' + NAMES[s] + (k + 1) + ': ' + (b[s][k] || 'none') + '">' + (b[s][k] || '·') + '</button>';
  }
  function render() {
    var n = b.n, h = '<span></span>', r, c;
    boardEl.style.setProperty('--fn', n + 2);
    boardEl.style.gridTemplateColumns = 'repeat(' + (n + 2) + ',minmax(0,1fr))';
    for (c = 0; c < n; c++) h += clue('t', c);
    h += '<span></span>';
    for (r = 0; r < n; r++) {
      h += clue('l', r);
      for (c = 0; c < n; c++) {
        var i = r * n + c, val = b.giv[i] || (sol ? sol[i] : '');
        h += '<button type="button" class="fcell' + (b.giv[i] ? ' given' : sol ? ' found' : '') + (sel[0] === 'giv' && sel[1] === i ? ' sel' : '') + '" data-s="giv" data-k="' + i + '" aria-label="Row ' + (r + 1) + ' column ' + (c + 1) + ', ' + (val || 'empty') + '">' + val + '</button>';
      }
      h += clue('r', r);
    }
    h += '<span></span>';
    for (c = 0; c < n; c++) h += clue('b', c);
    boardEl.innerHTML = h + '<span></span>';
    var p = '';
    for (var x = 1; x <= n; x++) p += '<button type="button" data-num="' + x + '">' + x + '</button>';
    padEl.innerHTML = p + '<button type="button" data-num="0" aria-label="Clear">⌫</button>';
  }
  function reset(n, d) { b = d ? JSON.parse(JSON.stringify(d)) : blank(n); sel = ['t', 0]; sol = null; out.innerHTML = ''; render(); }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  function setNum(x) {
    if (x > b.n) return;
    b[sel[0]][sel[1]] = x; sol = null; out.innerHTML = ''; render();
    var el = boardEl.querySelector('[data-s="' + sel[0] + '"][data-k="' + sel[1] + '"]'); if (el && form.contains(document.activeElement)) el.focus();
  }
  boardEl.addEventListener('click', function (e) {
    var t = e.target.closest('[data-s]'); if (!t) return;
    sel = [t.getAttribute('data-s'), +t.getAttribute('data-k')]; render();
    var el = boardEl.querySelector('[data-s="' + sel[0] + '"][data-k="' + sel[1] + '"]'); if (el) el.focus();
  });
  padEl.addEventListener('click', function (e) { var t = e.target.closest('[data-num]'); if (t) setNum(+t.getAttribute('data-num')); });
  boardEl.addEventListener('keydown', function (e) {
    if (e.key >= '0' && e.key <= '9') { setNum(+e.key); e.preventDefault(); }
    else if (e.key === 'Backspace' || e.key === 'Delete') { setNum(0); e.preventDefault(); }
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the clues.' : 'No answer: no grid fits these clues. Check for a clue on the wrong side or a repeated number.', 'warn');
    sol = r.sol; render();
    msg('Solved – the heights are shown in blue. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them. Add any missing clue or number from your puzzle.' : 'This is the only answer.'), 'ok');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    busy = true; msg('Solving…', '');
    if (!worker) { setTimeout(function () { done(S.solve(b, 6000)); }, 20); return; }
    worker.onmessage = function (ev) { done(ev.data.r); };
    worker.onerror = function () { worker = null; done(S.solve(b, 6000)); };
    worker.postMessage({ id: 1, b: b });
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '4'; reset(4, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
