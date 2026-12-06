/* Unlimited Dailies - Calcudoku solver UI: the user draws their own cages */
(function () {
  'use strict';
  var K = window.CalcudokuCore, form = document.getElementById('ksolver'), out = document.getElementById('ksolver-out');
  if (!K || !form) return;
  var boardEl = form.querySelector('.kgrid'), sizeEl = form.querySelector('[name=size]'), tEl = form.querySelector('[name=target]'), opEl = form.querySelector('[name=op]');
  var EX = { n: 4, cages: [{ cells: [0, 1], op: '÷', t: 3 }, { cells: [2, 6, 7], op: '×', t: 32 }, { cells: [3], op: '=', t: 2 }, { cells: [4, 8], op: '÷', t: 2 }, { cells: [5, 9], op: '×', t: 12 }, { cells: [10, 11, 15], op: '×', t: 9 }, { cells: [12], op: '=', t: 4 }, { cells: [13, 14], op: '−', t: 1 }] };
  var n = 4, cages = [], sel = [], sol = null;
  function own() { var o = new Array(n * n).fill(-1); cages.forEach(function (c, i) { c.cells.forEach(function (x) { o[x] = i; }); }); return o; }
  function render() {
    var o = own(), h = '';
    boardEl.style.setProperty('--kn', n);
    boardEl.style.gridTemplateColumns = 'repeat(' + n + ',1fr)';
    for (var i = 0; i < n * n; i++) {
      var r = Math.floor(i / n), c = i % n, cls = 'kcell', cg = o[i] >= 0 ? cages[o[i]] : null;
      if (r > 0 && (o[i - n] !== o[i] || o[i] < 0)) cls += ' kt';
      if (c > 0 && (o[i - 1] !== o[i] || o[i] < 0)) cls += ' kl';
      if (sel.indexOf(i) >= 0) cls += ' sel';
      if (!cg) cls += ' free';
      var lab = cg && cg.cells[0] === i ? '<span class="klab">' + cg.t + (cg.op === '=' ? '' : cg.op) + '</span>' : '';
      h += '<button type="button" class="' + cls + '" data-i="' + i + '" aria-label="Row ' + (r + 1) + ' column ' + (c + 1) + (cg ? ', in cage ' + cg.t + cg.op : ', no cage yet') + '">' + lab + (sol ? sol[i] : '') + '</button>';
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
    var t = parseInt(tEl.value, 10), op = opEl.value;
    if (!sel.length) return msg('Tap the squares of one cage first.', 'warn');
    if (!(t >= 0 && t <= 999999)) return msg('Type the cage target number.', 'warn');
    if (op === '=' && sel.length !== 1) return msg('A cage with no operation must be a single square.', 'warn');
    if (sel.length > 7) return msg('A cage can have at most 7 squares here.', 'warn');
    cages.push({ cells: sel.slice().sort(function (a, b) { return a - b; }), op: op, t: t });
    sel = []; tEl.value = ''; out.innerHTML = ''; render(); tEl.focus();
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (own().indexOf(-1) >= 0) return msg('Put every square into a cage first (single squares use the "= (none)" operation).', 'warn');
    var r = K.solve(n, cages, 6000);
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the cages and targets.' : 'No answer: no grid fits all these cages. Check for a typing mistake in a target or operation.', 'warn');
    sol = r.sol; render();
    msg('Solved – the numbers are shown in the grid. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them.' : 'This is the only answer.'), 'ok');
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '4'; reset(4, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
