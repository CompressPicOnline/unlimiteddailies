/* Unlimited Dailies - nonogram solver UI: the user types the clues of their own puzzle */
(function () {
  'use strict';
  var N = window.NonogramCore, form = document.getElementById('nsolver'), out = document.getElementById('nsolver-out');
  if (!N || !form) return;
  var rowsEl = form.querySelector('[name=rows]'), colsEl = form.querySelector('[name=cols]');
  var EX = { rows: '1 1\n5\n1 1\n5\n1 1', cols: '1 1\n5\n1 1\n5\n1 1' };
  function parse(txt) {
    var lines = txt.replace(/\r/g, '').split('\n').map(function (l) { return l.trim(); });
    while (lines.length && lines[lines.length - 1] === '') lines.pop();
    var res = [];
    for (var i = 0; i < lines.length; i++) {
      var nums = lines[i] === '' ? [] : lines[i].split(/[\s,.\-]+/).map(Number);
      if (nums.some(function (v) { return !(v >= 0 && v <= 25 && v % 1 === 0); })) return { err: 'line ' + (i + 1) };
      res.push(nums.filter(function (v) { return v > 0; }));
    }
    return { list: res };
  }
  function show(rows, cols, g, upto) {
    var h = rows.length, w = cols.length, cs = Math.max(12, Math.min(30, Math.floor(((form.clientWidth || 340) - 70) / w))), t = '';
    t += '<div class="ngrid" style="grid-template-columns:auto repeat(' + w + ',' + cs + 'px);--cs:' + cs + 'px"><span class="ncorner"></span>';
    for (var c = 0; c < w; c++) t += '<span class="nclue col">' + (cols[c].join('<br>') || '0') + '</span>';
    for (var r = 0; r < h; r++) {
      t += '<span class="nclue row">' + (rows[r].join(' ') || '0') + '</span>';
      for (c = 0; c < w; c++) t += '<span class="ncell' + (r < upto && g[r][c] === 1 ? ' on' : r < upto ? ' x' : '') + (c % 5 === 4 && c < w - 1 ? ' br5' : '') + (r % 5 === 4 && r < h - 1 ? ' bb5' : '') + '"></span>';
    }
    return t + '</div>';
  }
  var last = null;
  function render() {
    var L = last, msg = L.res.count > 1 ? ' Note: these clues have more than one answer; this is one of them.' : L.res.logicOnly ? ' This is the only answer, and it can be found by pure logic.' : ' This is the only answer (it needs some trial and error).';
    out.innerHTML = '<p class="game-msg ok">' + (L.upto < L.rows.length ? 'Showing rows 1–' + L.upto + ' of ' + L.rows.length + '.' : 'Solved.' + msg) + '</p>' + show(L.rows, L.cols, L.res.grid, L.upto) +
      (L.upto < L.rows.length ? '<p><button class="btn primary" type="button" data-more>Reveal next row</button> <button class="btn" type="button" data-all>Show all</button></p>' : '');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var R = parse(rowsEl.value), C = parse(colsEl.value);
    if (R.err || C.err) { out.innerHTML = '<p class="game-msg warn">Only whole numbers from 0 to 25, separated by spaces – check ' + (R.err ? 'row clues ' + R.err : 'column clues ' + C.err) + '.</p>'; return; }
    var rows = R.list, cols = C.list;
    if (rows.length < 2 || cols.length < 2 || rows.length > 25 || cols.length > 25) { out.innerHTML = '<p class="game-msg warn">Enter one line per row and one line per column (2 to 25 of each).</p>'; return; }
    var sr = 0, sc = 0;
    rows.forEach(function (c) { c.forEach(function (v) { sr += v; }); }); cols.forEach(function (c) { c.forEach(function (v) { sc += v; }); });
    if (sr !== sc) { out.innerHTML = '<p class="game-msg warn">The row clues add up to ' + sr + ' filled squares but the column clues add up to ' + sc + '. One clue is typed wrong.</p>'; return; }
    var res = N.solve(rows, cols, 4000);
    if (!res.count) { out.innerHTML = '<p class="game-msg warn">' + (res.timedOut ? 'This puzzle took too long to solve here – check the clues.' : 'No picture fits these clues. Check for a typing mistake.') + '</p>'; return; }
    last = { rows: rows, cols: cols, res: res, upto: form.querySelector('[name=step]').checked ? 1 : rows.length };
    render();
  });
  out.addEventListener('click', function (e) {
    if (!last) return;
    if (e.target.closest('[data-more]')) { last.upto++; render(); }
    else if (e.target.closest('[data-all]')) { last.upto = last.rows.length; render(); }
  });
  form.querySelector('[data-example]').addEventListener('click', function () { rowsEl.value = EX.rows; colsEl.value = EX.cols; out.innerHTML = ''; });
  form.querySelector('[data-clear]').addEventListener('click', function () { rowsEl.value = ''; colsEl.value = ''; out.innerHTML = ''; last = null; });
})();
