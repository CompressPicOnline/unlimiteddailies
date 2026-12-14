/* Unlimited Dailies - Tents solver UI: the user enters their own trees and counts (solved in a Web Worker) */
(function () {
  'use strict';
  var S = window.TentsCore, form = document.getElementById('tsolver'), out = document.getElementById('tsolver-out');
  if (!S || !form) return;
  var boardEl = form.querySelector('.tgrid'), sizeEl = form.querySelector('[name=size]');
  // our own 6×6 example (made by our generator, not taken from any publication)
  var EX = { n: 6, trees: [0,0,0,0,1,0, 0,0,1,0,0,0, 1,0,0,0,0,0, 0,0,0,0,0,1, 0,0,1,1,0,0, 0,0,1,0,0,0], rows: [1,1,0,2,1,2], cols: [1,2,1,2,0,1] };
  var n = 6, trees = [], worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="tents-core.js"]').src); } catch (e) { worker = null; }
  function reset(size, d) {
    n = size; trees = d ? d.trees.slice() : new Array(n * n).fill(0); out.innerHTML = '';
    var h = '<span class="tclue"></span>', i, k;
    for (k = 0; k < n; k++) h += '<input class="tclue" inputmode="numeric" maxlength="2" data-c="' + k + '" aria-label="Tents in column ' + (k + 1) + '" value="' + (d ? d.cols[k] : '') + '">';
    for (i = 0; i < n * n; i++) {
      if (i % n === 0) h += '<input class="tclue" inputmode="numeric" maxlength="2" data-r="' + (i / n) + '" aria-label="Tents in row ' + (i / n + 1) + '" value="' + (d ? d.rows[i / n] : '') + '">';
      h += '<button type="button" class="tcell" data-i="' + i + '"></button>';
    }
    boardEl.style.setProperty('--fn', n + 1);
    boardEl.style.gridTemplateColumns = 'repeat(' + (n + 1) + ',minmax(0,1fr))';
    boardEl.innerHTML = h;
    paint(null);
  }
  function paint(sol) {
    boardEl.querySelectorAll('[data-i]').forEach(function (b) {
      var i = +b.getAttribute('data-i'), lab = 'Row ' + (Math.floor(i / n) + 1) + ' column ' + (i % n + 1) + ', ';
      b.className = 'tcell' + (trees[i] ? ' tree' : '');
      b.textContent = trees[i] ? '🌳' : sol && sol[i] === 1 ? '⛺' : '';
      b.setAttribute('aria-label', lab + (trees[i] ? 'tree' : sol && sol[i] === 1 ? 'tent' : 'empty'));
    });
  }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  boardEl.addEventListener('click', function (e) {
    var t = e.target.closest('[data-i]'); if (!t) return;
    var i = +t.getAttribute('data-i'); trees[i] = trees[i] ? 0 : 1; out.innerHTML = ''; paint(null);
  });
  function counts(attr) {
    var a = [];
    boardEl.querySelectorAll('[data-' + attr + ']').forEach(function (el) { var v = el.value.trim(); a.push(v === '' ? NaN : +v); });
    return a;
  }
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the board.' : 'No answer: no way to place the tents fits these trees and numbers. Check the counts and the trees.', 'warn');
    paint(r.sol);
    msg('Solved – the tents are shown on the board. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them. Check that every tree and number matches your puzzle.' : 'This is the only answer.'), 'ok');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    var rows = counts('r'), cols = counts('c'), bad = rows.concat(cols).some(function (x) { return !(x >= 0 && x <= n && x === Math.floor(x)); });
    if (bad) return msg('Type a number from 0 to ' + n + ' in every row and column box.', 'warn');
    var nt = trees.reduce(function (a, b) { return a + b; }, 0), sr = rows.reduce(function (a, b) { return a + b; }, 0), sc = cols.reduce(function (a, b) { return a + b; }, 0);
    if (sr !== nt || sc !== nt) return msg('The counts do not add up: you have ' + nt + ' trees, the row numbers add up to ' + sr + ' and the column numbers to ' + sc + '. All three must be equal.', 'warn');
    var b = { n: n, trees: trees, rows: rows, cols: cols };
    busy = true; msg('Solving…', '');
    if (!worker) { setTimeout(function () { done(S.solve(b, 6000)); }, 20); return; }
    worker.onmessage = function (ev) { done(ev.data.r); };
    worker.onerror = function () { worker = null; done(S.solve(b, 6000)); };
    worker.postMessage({ id: 1, b: b });
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '6'; reset(6, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
