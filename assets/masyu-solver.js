/* Unlimited Dailies - Masyu solver UI: the user taps in their own pearls (solved in a Web Worker) */
(function () {
  'use strict';
  var S = window.MasyuCore, form = document.getElementById('msolver'), out = document.getElementById('msolver-out');
  if (!S || !form) return;
  var boardEl = form.querySelector('.slgrid'), sizeEl = form.querySelector('[name=size]');
  // our own 6×6 example (made by our generator, not taken from any publication)
  var EX = [0,2,0,0,0,0, 0,0,0,0,0,1, 0,0,0,1,2,0, 0,0,1,0,0,0, 1,0,0,0,0,0, 0,1,0,2,0,2];
  var n = 6, c = [], sol = null, shown = null, step = false, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="masyu-core.js"]').src); } catch (e) { worker = null; }
  function render() { var G = S.geo(n); S.draw(boardEl, n, c, shown || sol || new Array(G.E).fill(0), null); }
  // reveal one more piece of the loop: next to a pearl first, then next to a piece already shown
  function reveal() {
    var G = S.geo(n), best = -1, k;
    if (!shown) shown = new Array(G.E).fill(0);
    for (var e = 0; e < G.E && best < 0; e++) if (sol[e] && !shown[e] && (c[G.ea[e]] || c[G.eb[e]])) best = e;
    for (e = 0; e < G.E && best < 0; e++) if (sol[e] && !shown[e]) { for (k = 0; k < G.E; k++) if (shown[k] && (G.ea[k] === G.ea[e] || G.eb[k] === G.eb[e] || G.ea[k] === G.eb[e] || G.eb[k] === G.ea[e])) { best = e; break; } }
    for (e = 0; e < G.E && best < 0; e++) if (sol[e] && !shown[e]) best = e;
    if (best >= 0) shown[best] = 1;
    render();
    var left = sol.filter(function (x, i) { return x && !shown[i]; }).length;
    msg(left ? 'One piece of the loop is shown (' + left + ' left). Press the button again for the next one.' : 'That was the last piece – the whole loop is shown.', 'ok');
  }
  function reset(size, d) { n = size; c = d ? d.slice() : new Array(n * n).fill(0); sol = null; shown = null; out.innerHTML = ''; render(); }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  boardEl.addEventListener('click', function (e) {
    var t = e.target.closest('[data-c]'); if (!t || busy) return;
    var i = +t.getAttribute('data-c'); c[i] = (c[i] + 1) % 3; sol = null; shown = null; out.innerHTML = ''; render();
  });
  function done(r) {
    busy = false;
    if (!r.count) return msg(r.timedOut ? 'The search took too long – check the pearls.' : 'No answer: no single loop passes every pearl by the rules. Check the colour and square of each pearl.', 'warn');
    sol = r.sol;
    if (step) { shown = null; reveal(); if (r.count > 1) out.innerHTML += '<p class="game-msg warn">Note: this grid has more than one answer – check your pearls.</p>'; return; }
    shown = null; render();
    msg('Solved – the blue line is the loop. ' + (r.count > 1 ? 'Note: this grid has more than one answer (or is too open to prove one); this is one of them. Check that every pearl matches your puzzle.' : 'This is the only answer.'), 'ok');
  }
  form.querySelector('[data-step]').addEventListener('click', function () {
    if (busy) return;
    if (sol) { if (!shown) shown = new Array(S.geo(n).E).fill(0); reveal(); return; }
    step = true; form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event('submit', { cancelable: true }));
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    if (e.submitter) step = false;
    if (!c.some(function (x) { return x; })) return msg('Tap the squares of your puzzle to add its pearls first.', 'warn');
    var b = { n: n, c: c.slice() };
    busy = true; msg('Solving…', '');
    if (!worker) { setTimeout(function () { done(S.solve(b, 60000)); }, 20); return; }
    worker.onmessage = function (ev) { done(ev.data.r); };
    worker.onerror = function () { worker = null; done(S.solve(b, 60000)); };
    worker.postMessage({ id: 1, b: b });
  });
  sizeEl.addEventListener('change', function () { reset(+sizeEl.value); });
  form.querySelector('[data-example]').addEventListener('click', function () { sizeEl.value = '6'; reset(6, EX); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(+sizeEl.value); });
  reset(+sizeEl.value);
})();
