/* Unlimited Dailies - Hashi solver UI: the user places their own islands (search runs in a Web Worker) */
(function () {
  'use strict';
  var H = window.HashiCore, form = document.getElementById('hssolver'), out = document.getElementById('hssolver-out');
  if (!H || !form) return;
  var boardEl = form.querySelector('.hgrid'), padEl = form.querySelector('.kpad'), sizeEl = form.querySelector('[name=size]');
  var n = 9, v = [], sel = 0, res = null, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="hashi-core.js"]').src); } catch (e) { worker = null; }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  function islands() { var o = []; for (var i = 0; i < n * n; i++) if (v[i]) o.push({ r: Math.floor(i / n), c: i % n, v: v[i] }); return o; }
  function render() {
    var h = '', svg = '';
    if (res) {
      var isl = islands();
      res.edges.forEach(function (e, j) {
        var k = res.sol[j]; if (!k) return;
        var A = isl[e.a], B = isl[e.b];
        (k === 2 ? [-0.12, 0.12] : [0]).forEach(function (d) {
          svg += '<line x1="' + (A.c + 0.5 + (e.h ? 0 : d)) + '" y1="' + (A.r + 0.5 + (e.h ? d : 0)) + '" x2="' + (B.c + 0.5 + (e.h ? 0 : d)) + '" y2="' + (B.r + 0.5 + (e.h ? d : 0)) + '"/>';
        });
      });
    }
    for (var i = 0; i < n * n; i++) {
      var r = Math.floor(i / n), c = i % n;
      h += '<button type="button" class="' + (v[i] ? 'hisl' : 'hdot') + (i === sel ? ' sel' : '') + '" data-i="' + i + '" style="left:' + (c * 100 / n) + '%;top:' + (r * 100 / n) + '%" aria-label="Row ' + (r + 1) + ' column ' + (c + 1) + (v[i] ? ', island ' + v[i] : ', empty') + '">' + (v[i] || '') + '</button>';
    }
    boardEl.style.setProperty('--hn', n);
    boardEl.innerHTML = '<svg viewBox="0 0 ' + n + ' ' + n + '" aria-hidden="true">' + svg + '</svg>' + h;
  }
  function reset(size, g) {
    n = size; v = new Array(n * n).fill(0); sel = 0; res = null; out.innerHTML = '';
    if (g) g.islands.forEach(function (s) { v[s.r * n + s.c] = s.v; });
    render();
  }
  function put(x) { var f = boardEl.contains(document.activeElement); v[sel] = x; res = null; out.innerHTML = ''; render(); if (f) focusSel(); }
  var p = '';
  for (var x = 1; x <= 8; x++) p += '<button type="button" data-num="' + x + '">' + x + '</button>';
  padEl.innerHTML = p + '<button type="button" data-num="0" aria-label="Clear square">⌫</button>';
  padEl.addEventListener('click', function (e) { var b = e.target.closest('[data-num]'); if (b) put(+b.getAttribute('data-num')); });
  function focusSel() { var el = boardEl.querySelector('[data-i="' + sel + '"]'); if (el) el.focus(); }
  boardEl.addEventListener('click', function (e) { var b = e.target.closest('[data-i]'); if (b) { sel = +b.getAttribute('data-i'); render(); focusSel(); } });
  boardEl.addEventListener('keydown', function (e) {
    var k = e.key, r = Math.floor(sel / n), c = sel % n;
    if (k >= '1' && k <= '8') put(+k);
    else if (k === '0' || k === 'Backspace' || k === 'Delete') put(0);
    else if (/^Arrow/.test(k)) {
      if (k === 'ArrowUp') r = (r + n - 1) % n; else if (k === 'ArrowDown') r = (r + 1) % n; else if (k === 'ArrowLeft') c = (c + n - 1) % n; else c = (c + 1) % n;
      sel = r * n + c; render(); focusSel();
    } else return;
    e.preventDefault();
  });
  function done(r, isl) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the numbers.' : 'No answer: these islands cannot all be joined with their numbers. Check for a typing mistake or a missing island.', 'warn');
    res = { sol: r.sol, edges: H.edgesOf(n, isl) }; render();
    msg('Solved – the bridges are drawn on the grid. ' + (r.count > 1 ? 'Note: this puzzle has more than one answer; this is one of them.' : 'This is the only answer.'), 'ok');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    var isl = islands();
    if (isl.length < 2) return msg('Add at least two islands first.', 'warn');
    if (isl.reduce(function (a, s) { return a + s.v; }, 0) % 2) return msg('The island numbers add up to an odd total, but every bridge counts at two islands – a number is probably typed wrong.', 'warn');
    busy = true; msg('Solving…', '');
    if (!worker) return setTimeout(function () { done(H.solve(n, isl, 6000), isl); }, 20);
    worker.onmessage = function (ev) { done(ev.data.r, isl); };
    worker.onerror = function () { worker = null; done(H.solve(n, isl, 6000), isl); };
    worker.postMessage({ id: 1, n: n, islands: isl });
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '7'; reset(7, H.generate('easy', 1)); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
