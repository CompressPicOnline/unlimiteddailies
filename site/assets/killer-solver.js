/* Unlimited Dailies - Killer Sudoku solver UI: the user draws their own cages (search runs in a Web Worker) */
(function () {
  'use strict';
  var K = window.KillerCore, form = document.getElementById('ksolver'), out = document.getElementById('ksolver-out');
  if (!K || !form) return;
  var boardEl = form.querySelector('.kgrid'), sizeEl = form.querySelector('[name=size]'), tEl = form.querySelector('[name=target]');
  var EX = null, n = 6, cages = [], sel = [], sol = null, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="killer-core.js"]').src); } catch (e) { worker = null; }
  function own() { var o = new Array(n * n).fill(-1); cages.forEach(function (c, i) { c.cells.forEach(function (x) { o[x] = i; }); }); return o; }
  function render() {
    var o = own(), h = '';
    boardEl.style.setProperty('--kn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',1fr)';
    for (var i = 0; i < n * n; i++) {
      var r = Math.floor(i / n), c = i % n, cls = 'kcell', cg = o[i] >= 0 ? cages[o[i]] : null;
      var bd = K.boxDims(n);
      if (r > 0 && r % bd[0] === 0) cls += ' bt'; else if (r > 0 && (o[i - n] !== o[i] || o[i] < 0)) cls += ' kt';
      if (c > 0 && c % bd[1] === 0) cls += ' bl'; else if (c > 0 && (o[i - 1] !== o[i] || o[i] < 0)) cls += ' kl';
      if (sel.indexOf(i) >= 0) cls += ' sel';
      if (!cg) cls += ' free';
      var lab = cg && cg.cells[0] === i ? '<span class="klab">' + cg.t + '</span>' : '';
      h += '<button type="button" class="' + cls + '" data-i="' + i + '" aria-label="Row ' + (r + 1) + ' column ' + (c + 1) + (cg ? ', in cage with total ' + cg.t : ', no cage yet') + '">' + lab + (sol ? sol[i] : '') + '</button>';
    }
    boardEl.innerHTML = h;
    var left = o.filter(function (x) { return x < 0; }).length;
    form.querySelector('[data-left]').textContent = left ? left + ' square' + (left > 1 ? 's' : '') + ' still without a cage.' : 'Every square is in a cage – press Solve.';
  }
  function reset(size, d) { n = size; cages = d ? JSON.parse(JSON.stringify(d.cages)) : []; sel = []; sol = null; out.innerHTML = ''; render(); }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  boardEl.addEventListener('click', function (e) {
    var b = e.target.closest('[data-i]'); if (!b) return;
    var i = +b.getAttribute('data-i'), o = own(); sol = null;
    if (o[i] >= 0) { cages.splice(o[i], 1); msg('Cage removed – select its squares again to redraw it.', ''); }
    else { var k = sel.indexOf(i); if (k >= 0) sel.splice(k, 1); else sel.push(i); }
    render();
  });
  form.querySelector('[data-add]').addEventListener('click', function () {
    var t = parseInt(tEl.value, 10);
    if (!sel.length) return msg('Tap the squares of one cage first.', 'warn');
    if (sel.length > n) return msg('A cage can have at most ' + n + ' squares, because numbers cannot repeat in a cage.', 'warn');
    if (!(t >= 1 && t <= 45)) return msg('Type the cage total (1 to 45).', 'warn');
    cages.push({ cells: sel.slice().sort(function (a, b) { return a - b; }), t: t });
    sel = []; tEl.value = ''; out.innerHTML = ''; render(); tEl.focus();
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the cages and totals.' : 'No answer: no grid fits all these cages. Check for a typing mistake in a total or a cage drawn too big or too small.', 'warn');
    sol = r.sol; render();
    msg('Solved – the numbers are shown in the grid. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them.' : 'This is the only answer.'), 'ok');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    if (own().indexOf(-1) >= 0) return msg('Put every square into a cage first (a single square with a given number is a one-square cage).', 'warn');
    var want = n * (n + 1) / 2 * n, got = cages.reduce(function (a, c) { return a + c.t; }, 0);
    if (got !== want) return msg('The cage totals add up to ' + got + ', but a ' + n + '×' + n + ' grid must add up to ' + want + '. One total is probably mistyped.', 'warn');
    busy = true; msg('Solving…', '');
    if (!worker) return setTimeout(function () { done(K.solve(n, cages, 6000)); }, 20);
    worker.onmessage = function (ev) { done(ev.data.r); };
    worker.onerror = function () { worker = null; done(K.solve(n, cages, 6000)); };
    worker.postMessage({ id: 1, n: n, cages: cages });
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () {
    if (!EX) { var g = K.generate('easy', 1); EX = { cages: g.cages }; }
    sizeEl.value = '6'; reset(6, EX);
  });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
