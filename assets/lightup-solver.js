/* Unlimited Dailies - Light Up solver UI: the user types their own board (solved in a Web Worker) */
(function () {
  'use strict';
  var S = window.LightUpCore, form = document.getElementById('lsolver'), out = document.getElementById('lsolver-out');
  if (!S || !form) return;
  var boardEl = form.querySelector('.lgrid'), padEl = form.querySelector('.kpad'), sizeEl = form.querySelector('[name=size]'), W = S.W;
  // our own 7×7 example (made by our generator, not taken from any publication)
  var EX = { n: 7, cells: [-2,-2,-2,-2,-2,-2,-2,-2,-2,-1,-2,-1,-1,1,-2,-2,-2,3,-2,-2,-2,-2,0,-2,-2,-2,-1,-2,-2,-2,-2,2,-2,-2,-2,-1,-1,-1,-2,3,-2,-2,-2,-2,-2,-2,-2,-2,-2] };
  var b, sel = 0, sol = null, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="lightup-core.js"]').src); } catch (e) { worker = null; }
  function render() {
    var n = b.n, h = '';
    boardEl.style.setProperty('--fn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',minmax(0,1fr))';
    for (var i = 0; i < n * n; i++) {
      var x = b.cells[i], lab = 'Row ' + (Math.floor(i / n) + 1) + ' column ' + (i % n + 1) + ', ';
      h += '<button type="button" class="lcell' + (x !== W ? ' blk' : sol ? ' lit' : '') + (i === sel ? ' sel' : '') + '" data-i="' + i + '" aria-label="' + lab + (x === W ? (sol && sol[i] ? 'bulb' : 'white') : 'black' + (x >= 0 ? ' ' + x : '')) + '">' +
        (x >= 0 ? x : x === W && sol && sol[i] ? '<i class="bulb"></i>' : '') + '</button>';
    }
    boardEl.innerHTML = h;
  }
  function reset(n, d) { b = d ? JSON.parse(JSON.stringify(d)) : { n: n, cells: new Array(n * n).fill(W) }; sel = 0; sol = null; out.innerHTML = ''; render(); }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  function setCell(x) {
    b.cells[sel] = x; sol = null; out.innerHTML = ''; render();
    var el = boardEl.querySelector('[data-i="' + sel + '"]'); if (el && form.contains(document.activeElement)) el.focus();
  }
  padEl.innerHTML = '<button type="button" data-v="-2" aria-label="White square">⬜</button><button type="button" data-v="-1" aria-label="Black square without number">⬛</button>' +
    [0, 1, 2, 3, 4].map(function (x) { return '<button type="button" data-v="' + x + '" aria-label="Black square with ' + x + '">' + x + '</button>'; }).join('');
  boardEl.addEventListener('click', function (e) {
    var t = e.target.closest('[data-i]'); if (!t) return;
    var i = +t.getAttribute('data-i');
    // tapping the selected square again flips white/black for quick entry
    if (i === sel) { setCell(b.cells[i] === W ? -1 : W); return; }
    sel = i; render();
    var el = boardEl.querySelector('[data-i="' + sel + '"]'); if (el) el.focus();
  });
  padEl.addEventListener('click', function (e) { var t = e.target.closest('[data-v]'); if (t) setCell(+t.getAttribute('data-v')); });
  boardEl.addEventListener('keydown', function (e) {
    var n = b.n, k = e.key;
    if (k >= '0' && k <= '4') setCell(+k);
    else if (k === 'b' || k === 'B' || k === ' ') setCell(-1);
    else if (k === 'Backspace' || k === 'Delete' || k === 'w' || k === 'W') setCell(W);
    else if (/^Arrow/.test(k)) {
      var r = Math.floor(sel / n), c = sel % n;
      if (k === 'ArrowUp') r = (r + n - 1) % n; else if (k === 'ArrowDown') r = (r + 1) % n; else if (k === 'ArrowLeft') c = (c + n - 1) % n; else c = (c + 1) % n;
      sel = r * n + c; render(); boardEl.querySelector('[data-i="' + sel + '"]').focus();
    } else return;
    e.preventDefault();
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the board.' : 'No answer: no set of bulbs fits this board. Check the numbers and the black squares.', 'warn');
    sol = r.sol; render();
    msg('Solved – the bulbs are shown on the board. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them. Add any missing number from your puzzle.' : 'This is the only answer.'), 'ok');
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
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '7'; reset(7, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
