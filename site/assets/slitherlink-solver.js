/* Unlimited Dailies - Slitherlink solver UI: the user types their own clues (solved in a Web Worker) */
(function () {
  'use strict';
  var S = window.SlitherCore, form = document.getElementById('ssolver'), out = document.getElementById('ssolver-out');
  if (!S || !form) return;
  var boardEl = form.querySelector('.slgrid'), padEl = form.querySelector('.kpad'), sizeEl = form.querySelector('[name=size]');
  // our own 5×5 example (made by our generator, not taken from any publication)
  var EX = { n: 5, cells: [2, 2, -1, 0, 0, -1, 0, -1, -1, -1, 1, -1, -1, 3, -1, -1, 3, -1, 2, -1, 3, 1, 1, 0, -1] };
  var b, sel = 0, sol = null, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="slitherlink-core.js"]').src); } catch (e) { worker = null; }
  function render() {
    S.draw(boardEl, b.n, b.cells, sol || [], {}, { cells: true, sel: sel, label: 'Your Slitherlink puzzle: tap a square, then choose a number' });
  }
  function reset(n, d) { b = d ? JSON.parse(JSON.stringify(d)) : { n: n, cells: new Array(n * n).fill(-1) }; sel = 0; sol = null; out.innerHTML = ''; render(); }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  function setCell(x) { b.cells[sel] = x; sol = null; out.innerHTML = ''; render(); }
  padEl.innerHTML = [0, 1, 2, 3].map(function (x) { return '<button type="button" data-v="' + x + '" aria-label="Clue ' + x + '">' + x + '</button>'; }).join('') +
    '<button type="button" data-v="-1" aria-label="No clue">⌫</button>';
  boardEl.addEventListener('click', function (e) {
    var t = e.target.closest('[data-c]'); if (!t) return;
    sel = +t.getAttribute('data-c'); render(); boardEl.focus();
  });
  padEl.addEventListener('click', function (e) { var t = e.target.closest('[data-v]'); if (t) setCell(+t.getAttribute('data-v')); });
  boardEl.addEventListener('keydown', function (e) {
    var n = b.n, k = e.key;
    if (k >= '0' && k <= '3') setCell(+k);
    else if (k === 'Backspace' || k === 'Delete' || k === ' ') setCell(-1);
    else if (/^Arrow/.test(k)) {
      var r = Math.floor(sel / n), c = sel % n;
      if (k === 'ArrowUp') r = (r + n - 1) % n; else if (k === 'ArrowDown') r = (r + 1) % n; else if (k === 'ArrowLeft') c = (c + n - 1) % n; else c = (c + 1) % n;
      sel = r * n + c; render();
    } else return;
    e.preventDefault();
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the clues.' : 'No answer: no single loop fits these clues. Check the numbers.', 'warn');
    sol = r.sol; render();
    msg('Solved – the loop is drawn on the board. ' + (r.count > 1 ? 'Note: these clues allow more than one loop; this is one of them. Add any missing clue from your puzzle.' : 'This is the only answer.'), 'ok');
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
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '5'; reset(5, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
