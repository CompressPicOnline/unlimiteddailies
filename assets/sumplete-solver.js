/* Unlimited Dailies - Sumplete-style solver UI: the user types their own board */
(function () {
  'use strict';
  var S = window.SumpleteCore, form = document.getElementById('spsolver'), out = document.getElementById('spsolver-out');
  if (!S || !form) return;
  var boardEl = form.querySelector('.sgrid'), sizeEl = form.querySelector('[name=size]');
  var EX = { grid: [[1, 5, 3, 8], [3, 6, 3, 7], [9, 3, 5, 6], [8, 8, 4, 4]], rows: [6, 13, 23, 16], cols: [13, 16, 12, 17] };
  function inp(cls, v, label) { return '<input class="' + cls + '" inputmode="numeric" maxlength="3" aria-label="' + label + '" value="' + (v === undefined ? '' : v) + '">'; }
  function build(n, d) {
    var h = '';
    boardEl.style.gridTemplateColumns = 'repeat(' + (n + 1) + ',1fr)';
    boardEl.style.maxWidth = Math.min(58 * (n + 1), 480) + 'px';
    for (var i = 0; i < n; i++) {
      for (var j = 0; j < n; j++) h += inp('scell', d && d.grid[i][j], 'Row ' + (i + 1) + ' column ' + (j + 1));
      h += inp('stot', d && d.rows[i], 'Row ' + (i + 1) + ' total');
    }
    for (j = 0; j < n; j++) h += inp('stot', d && d.cols[j], 'Column ' + (j + 1) + ' total');
    boardEl.innerHTML = h + '<span></span>'; out.innerHTML = '';
  }
  function read() {
    var n = +sizeEl.value, cells = boardEl.querySelectorAll('input'), vals = [], k = 0, grid = [], rows = [], cols = [];
    for (var x = 0; x < cells.length; x++) { var v = parseInt(cells[x].value, 10); if (!(v >= 1 && v <= 999)) return null; vals.push(v); }
    for (var i = 0; i < n; i++) { grid.push([]); for (var j = 0; j < n; j++) grid[i].push(vals[k++]); rows.push(vals[k++]); }
    for (j = 0; j < n; j++) cols.push(vals[k++]);
    return { grid: grid, rows: rows, cols: cols };
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = read();
    if (!d) { out.innerHTML = '<p class="game-msg warn">Fill every square and every total with a whole number from 1 to 999.</p>'; return; }
    var r = S.solve(d.grid, d.rows, d.cols, 4000);
    if (!r.count) { out.innerHTML = '<p class="game-msg warn">' + (r.timedOut ? 'The search took too long – check the numbers.' : 'No answer: no set of crossed-out numbers matches all these totals. Check for a typing mistake.') + '</p>'; return; }
    var cells = boardEl.querySelectorAll('.scell'), k = 0, del = [];
    for (var i = 0; i < d.grid.length; i++) for (var j = 0; j < d.grid.length; j++, k++) {
      cells[k].classList.toggle('del', !r.keep[i][j]); cells[k].classList.toggle('keep', r.keep[i][j]);
      if (!r.keep[i][j]) del.push(d.grid[i][j] + ' (row ' + (i + 1) + ', col ' + (j + 1) + ')');
    }
    out.innerHTML = '<p class="game-msg ok">Solved: cross out ' + del.length + ' number' + (del.length > 1 ? 's' : '') + ', shown struck through above.' + (r.count > 1 ? ' Note: this board has more than one answer; this is one of them.' : ' This is the only answer.') + '</p><p>Cross out: ' + del.join(', ') + '.</p>';
  });
  boardEl.addEventListener('input', function (e) { e.target.classList.remove('del', 'keep'); });
  sizeEl.addEventListener('change', function () { build(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '4'; build(4, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { build(+sizeEl.value); });
  build(+sizeEl.value);
})();
