/* Unlimited Dailies - Nurikabe solver UI: the user types their own clue numbers (solved in a Web Worker) */
(function () {
  'use strict';
  var S = window.NurikabeCore, form = document.getElementById('nsolver'), out = document.getElementById('nsolver-out');
  if (!S || !form) return;
  var boardEl = form.querySelector('.tgrid'), sizeEl = form.querySelector('[name=size]');
  // our own 5×5 example (made by our generator, not taken from any publication)
  var EX = { n: 5, g: [0,0,0,1,0, 0,0,0,0,0, 4,0,0,0,0, 0,0,0,0,0, 3,0,0,0,4] };
  var n = 5, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="nurikabe-core.js"]').src); } catch (e) { worker = null; }
  function reset(size, d) {
    n = size; out.innerHTML = '';
    var h = '', i;
    for (i = 0; i < n * n; i++) h += '<input class="tcell" inputmode="numeric" maxlength="2" placeholder="" data-i="' + i + '" aria-label="Row ' + (Math.floor(i / n) + 1) + ' column ' + (i % n + 1) + '" value="' + (d && d.g[i] ? d.g[i] : '') + '">';
    boardEl.style.setProperty('--fn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',minmax(0,1fr))';
    boardEl.innerHTML = h;
  }
  function paint(sol) {
    boardEl.querySelectorAll('[data-i]').forEach(function (el) { el.classList.toggle('shade', !!(sol && sol[+el.getAttribute('data-i')])); });
  }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  boardEl.addEventListener('input', function (e) {
    paint(null); out.innerHTML = '';
    var el = e.target;
    if (el.value.length >= String(n).length && /^\d+$/.test(el.value)) { var nx = boardEl.querySelector('[data-i="' + (+el.getAttribute('data-i') + 1) + '"]'); if (nx) nx.focus(); }
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the numbers.' : 'No answer: no layout gives every number an island of its size with one connected sea and no 2×2 pools. Check the numbers and their squares.', 'warn');
    paint(r.sol);
    msg('Solved – the dark squares are sea, the light squares are islands. ' + (r.count > 1 ? 'Note: this grid has more than one answer; this is one of them. Check that every number matches your puzzle.' : 'This is the only answer.'), 'ok');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    var g = [], bad = false;
    boardEl.querySelectorAll('[data-i]').forEach(function (el) { var t = el.value.trim(), v = +t; if (t && !(v >= 1 && v <= 99 && v === Math.floor(v))) bad = true; g.push(t ? v : 0); });
    if (bad) return msg('Use whole numbers from 1 to 99, and leave squares without a number empty.', 'warn');
    if (!g.some(function (x) { return x; })) return msg('Type the numbers of your puzzle first.', 'warn');
    var b = { n: n, c: g };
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
