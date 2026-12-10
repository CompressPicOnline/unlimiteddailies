/* Unlimited Dailies - Futoshiki solver UI: the user types their own board (solved in a Web Worker) */
(function () {
  'use strict';
  var F = window.FutoshikiCore, form = document.getElementById('fsolver'), out = document.getElementById('fsolver-out');
  if (!F || !form) return;
  var boardEl = form.querySelector('.fgrid'), padEl = form.querySelector('.kpad'), sizeEl = form.querySelector('[name=size]');
  // our own 4×4 example (made by our generator, not taken from any publication)
  var EX = { n: 4, giv: new Array(16).fill(0), h: [2, 2, 2, 1, 0, 0, 0, 1, 0, 0, 0, 1], v: [0, 0, 2, 0, 2, 0, 0, 0, 1, 0, 0, 0] };
  var b, sel = 0, sol = null, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="futoshiki-core.js"]').src); } catch (e) { worker = null; }
  function blank(n) { return { n: n, giv: new Array(n * n).fill(0), h: new Array(n * (n - 1)).fill(0), v: new Array(n * (n - 1)).fill(0) }; }
  function render() {
    var n = b.n, h = '', r, c;
    boardEl.style.setProperty('--fn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + (n - 1) + ',minmax(0,1fr) var(--fg)) minmax(0,1fr)';
    for (r = 0; r < n; r++) {
      for (c = 0; c < n; c++) {
        var i = r * n + c, val = b.giv[i] || (sol ? sol[i] : '');
        h += '<button type="button" class="fcell' + (b.giv[i] ? ' given' : sol ? ' found' : '') + (i === sel ? ' sel' : '') + '" data-i="' + i + '" aria-label="Row ' + (r + 1) + ' column ' + (c + 1) + ', ' + (val || 'empty') + '">' + val + '</button>';
        if (c < n - 1) { var s = b.h[r * (n - 1) + c]; h += '<button type="button" class="fs tap" data-h="' + (r * (n - 1) + c) + '" aria-label="Sign between row ' + (r + 1) + ' columns ' + (c + 1) + ' and ' + (c + 2) + ': ' + (s === 1 ? 'less than' : s === 2 ? 'greater than' : 'none') + '">' + (s === 1 ? '&lt;' : s === 2 ? '&gt;' : '·') + '</button>'; }
      }
      if (r < n - 1) for (c = 0; c < n; c++) {
        var sv = b.v[r * n + c];
        h += '<button type="button" class="fs fv tap" data-v="' + (r * n + c) + '" aria-label="Sign between column ' + (c + 1) + ' rows ' + (r + 1) + ' and ' + (r + 2) + ': ' + (sv === 1 ? 'top smaller' : sv === 2 ? 'top bigger' : 'none') + '">' + (sv === 1 ? '∧' : sv === 2 ? '∨' : '·') + '</button>';
        if (c < n - 1) h += '<span></span>';
      }
    }
    boardEl.innerHTML = h;
    var p = '';
    for (var x = 1; x <= n; x++) p += '<button type="button" data-num="' + x + '">' + x + '</button>';
    padEl.innerHTML = p + '<button type="button" data-num="0" aria-label="Clear square">⌫</button>';
  }
  function reset(n, d) { b = d ? JSON.parse(JSON.stringify(d)) : blank(n); sel = 0; sol = null; out.innerHTML = ''; render(); }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  function setNum(x) { if (x > b.n) return; b.giv[sel] = x; sol = null; out.innerHTML = ''; render(); }
  boardEl.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    sol = null; out.innerHTML = '';
    if (t.hasAttribute('data-i')) sel = +t.getAttribute('data-i');
    else if (t.hasAttribute('data-h')) { var k = +t.getAttribute('data-h'); b.h[k] = (b.h[k] + 1) % 3; }
    else if (t.hasAttribute('data-v')) { k = +t.getAttribute('data-v'); b.v[k] = (b.v[k] + 1) % 3; }
    render();
  });
  padEl.addEventListener('click', function (e) { var t = e.target.closest('[data-num]'); if (t) setNum(+t.getAttribute('data-num')); });
  boardEl.addEventListener('keydown', function (e) {
    if (e.key >= '0' && e.key <= '9') { setNum(+e.key); e.preventDefault(); var el = boardEl.querySelector('[data-i="' + sel + '"]'); if (el) el.focus(); }
    else if (e.key === 'Backspace' || e.key === 'Delete') { setNum(0); e.preventDefault(); }
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the numbers and signs.' : 'No answer: no grid fits these numbers and signs. Check for a repeated number or a sign pointing the wrong way.', 'warn');
    sol = r.sol; render();
    msg('Solved – the missing numbers are shown in blue. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them. Add any missing sign or number from your puzzle.' : 'This is the only answer.'), 'ok');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    busy = true; msg('Solving…', '');
    if (!worker) { setTimeout(function () { done(F.solve(b, 6000)); }, 20); return; }
    worker.onmessage = function (ev) { done(ev.data.r); };
    worker.onerror = function () { worker = null; done(F.solve(b, 6000)); };
    worker.postMessage({ id: 1, b: b });
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '4'; reset(4, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
