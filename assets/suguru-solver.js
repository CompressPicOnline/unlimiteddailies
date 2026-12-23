/* Unlimited Dailies - Suguru solver UI: the user draws regions and types the given numbers (solver runs in a Web Worker) */
(function () {
  'use strict';
  var K = window.SuguruCore, form = document.getElementById('sgsolver'), out = document.getElementById('sgsolver-out');
  if (!K || !form) return;
  var boardEl = form.querySelector('.kgrid'), wEl = form.querySelector('[name=w]'), hEl = form.querySelector('[name=h]'), padEl = form.querySelector('.kpad');
  // example: our own 5×5 board (Easy #1 layout with the fewest givens)
  var EX = { w: 5, h: 5, reg: [0, 0, 0, 0, 0, 1, 2, 2, 2, 2, 1, 1, 1, 3, 2, 4, 4, 3, 3, 3, 4, 4, 4, 3, 5], giv: [4, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 2, 0, 0] };
  var w = 5, h = 5, reg = [], giv = [], sel = [], cur = -1, sol = null, mode = 'reg', next = 0, worker = null, busy = false;
  try { worker = new Worker(document.querySelector('script[src*="suguru-core.js"]').src); } catch (e) { worker = null; }
  function run(cb) {
    var d = { id: 1, w: w, h: h, reg: reg, giv: giv };
    if (!worker) { setTimeout(function () { cb(K.solve(w, h, reg, giv, 2, 3000000)); }, 20); return; }
    worker.onmessage = function (e) { cb(e.data.r); };
    worker.onerror = function () { worker = null; run(cb); };
    worker.postMessage(d);
  }
  function sizes() { var s = {}; reg.forEach(function (x) { if (x >= 0) s[x] = (s[x] || 0) + 1; }); return s; }
  function render() {
    var s = sizes(), html = '', bad = sol || reg.indexOf(-1) >= 0 ? {} : K.clashes(w, h, reg, giv);
    boardEl.style.setProperty('--kn', Math.max(w, h));
    boardEl.style.gridTemplateColumns = 'repeat(' + w + ',1fr)';
    boardEl.style.maxWidth = Math.round(440 * w / Math.max(w, h)) + 'px';
    for (var i = 0; i < w * h; i++) {
      var r = Math.floor(i / w), c = i % w, cls = 'kcell', x = sol ? sol[i] : giv[i];
      if (r > 0 && (reg[i - w] !== reg[i] || reg[i] < 0)) cls += ' kt';
      if (c > 0 && (reg[i - 1] !== reg[i] || reg[i] < 0)) cls += ' kl';
      if (reg[i] < 0) cls += ' free';
      if (giv[i]) cls += ' given';
      if (sel.indexOf(i) >= 0 || i === cur) cls += ' sel';
      if (bad[i]) cls += ' bad';
      html += '<button type="button" class="' + cls + '" data-i="' + i + '" aria-label="Row ' + (r + 1) + ' column ' + (c + 1) + (reg[i] >= 0 ? ', region of ' + s[reg[i]] : ', no region yet') + (x ? ', ' + x : '') + '">' + (x || '') + '</button>';
    }
    boardEl.innerHTML = html;
    var left = reg.filter(function (x) { return x < 0; }).length;
    form.querySelector('[data-left]').textContent = mode === 'reg'
      ? (left ? left + ' square' + (left > 1 ? 's' : '') + ' still without a region. Tap squares, then press Add region.' : 'Every square is in a region – switch to Numbers to type the givens, or press Solve.')
      : 'Tap a square, then a number (Backspace or ⌫ clears it).';
  }
  function reset(d) {
    w = d ? d.w : +wEl.value; h = d ? d.h : +hEl.value;
    reg = d ? d.reg.slice() : new Array(w * h).fill(-1); giv = d ? d.giv.slice() : new Array(w * h).fill(0);
    next = d ? Math.max.apply(null, reg) + 1 : 0; sel = []; cur = -1; sol = null; out.innerHTML = ''; render();
  }
  function msg(t, kind) { out.innerHTML = '<p class="game-msg ' + kind + '">' + t + '</p>'; }
  function setMode(m) {
    mode = m; sel = []; cur = -1;
    form.querySelectorAll('[data-mode]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-mode') === m ? 'true' : 'false'); });
    form.querySelector('[data-add]').hidden = m !== 'reg'; padEl.hidden = m !== 'num';
    render();
  }
  function type(x) {
    if (cur < 0) return msg('Tap a square first.', 'warn');
    sol = null; giv[cur] = x; out.innerHTML = ''; render();
  }
  boardEl.addEventListener('click', function (e) {
    var b = e.target.closest('[data-i]'); if (!b || busy) return;
    var i = +b.getAttribute('data-i'); sol = null;
    if (mode === 'num') { cur = i; render(); return; }
    if (reg[i] >= 0) { var id = reg[i]; reg = reg.map(function (x) { return x === id ? -1 : x; }); msg('Region removed – select its squares again to redraw it.', ''); }
    else { var k = sel.indexOf(i); if (k >= 0) sel.splice(k, 1); else sel.push(i); }
    render();
  });
  form.querySelector('[data-add]').addEventListener('click', function () {
    if (!sel.length) return msg('Tap the squares of one region first.', 'warn');
    if (sel.length > 9) return msg('A region can have at most 9 squares.', 'warn');
    sel.forEach(function (i) { reg[i] = next; }); next++; sel = []; out.innerHTML = ''; render();
  });
  padEl.addEventListener('click', function (e) { var b = e.target.closest('[data-num]'); if (b) type(+b.getAttribute('data-num')); });
  document.addEventListener('keydown', function (e) {
    if (mode !== 'num' || cur < 0 || e.ctrlKey || e.metaKey || e.altKey || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key >= '1' && e.key <= '9') type(+e.key); else if (e.key === 'Backspace' || e.key === 'Delete' || e.key === '0') type(0); else return;
    e.preventDefault();
  });
  form.querySelectorAll('[data-mode]').forEach(function (b) { b.addEventListener('click', function () { setMode(b.getAttribute('data-mode')); }); });
  function solveThen(cb) {
    if (reg.indexOf(-1) >= 0) return msg('Put every square into a region first (a single square can be its own region).', 'warn');
    busy = true; msg('Solving…', '');
    run(function (r) {
      busy = false;
      if (!r.count) return msg(r.aborted ? 'The search took too long – check the regions and numbers.' : 'No answer: no filling fits these regions and numbers. Check for a typing mistake or two regions that were joined by accident.', 'warn');
      cb(r);
    });
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    solveThen(function (r) {
      sol = r.sol; cur = -1; render();
      msg('Solved – the numbers are shown in the grid. ' + (r.count > 1 ? 'Note: this board has more than one answer; this is one of them.' : 'This is the only answer.'), 'ok');
    });
  });
  form.querySelector('[data-hint]').addEventListener('click', function () {
    solveThen(function (r) {
      var s = sizes(), pick = -1, best = 99;
      for (var i = 0; i < w * h; i++) if (!giv[i] && s[reg[i]] < best) { best = s[reg[i]]; pick = i; }
      if (pick < 0) return msg('Every square already has a number.', 'ok');
      msg('Hint: row ' + (Math.floor(pick / w) + 1) + ', column ' + (pick % w + 1) + ' is ' + r.sol[pick] + '. The rest stays hidden – press Solve to see everything.', 'ok');
    });
  });
  wEl.addEventListener('change', function () { reset(); });
  hEl.addEventListener('change', function () { reset(); });
  form.querySelector('[data-example]').addEventListener('click', function () { wEl.value = '5'; hEl.value = '5'; reset(EX); setMode('num'); });
  form.querySelector('[data-clear]').addEventListener('click', function () { reset(); setMode('reg'); });
  var p = ''; for (var x = 1; x <= 9; x++) p += '<button type="button" data-num="' + x + '">' + x + '</button>';
  padEl.innerHTML = p + '<button type="button" data-num="0" aria-label="Clear square">⌫</button>';
  reset(); setMode('reg');
})();
