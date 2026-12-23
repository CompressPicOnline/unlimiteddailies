/* Unlimited Dailies - Mathler-style solver UI (the user types their own guesses and colours) */
(function () {
  'use strict';
  var N = window.MathlerCore, form = document.getElementById('msolver');
  if (!N || !form) return;
  var out = document.getElementById('msolver-out'), rowsEl = form.querySelector('.nsrows'), input = form.elements.guess;
  var EXAMPLE = [{ eq: '21+4*5', fb: [1, 1, 1, 0, 1, 2] }];
  var SHOW = { '*': '×', '/': '÷' }, guesses = [], worker = null, reqId = 0, lastHint = null;
  try { worker = new Worker('/assets/mathler-worker.js' + (document.currentScript ? document.currentScript.src.replace(/^[^?]*/, '') : '')); } catch (e) { worker = null; }
  function show(s) { return s.replace(/[*\/]/g, function (c) { return SHOW[c]; }); }
  function len() { return +form.elements.len.value; }
  function target() { return parseInt(form.elements.target.value, 10); }
  function norm(s) { return s.replace(/\s/g, '').replace(/[x×X]/g, '*').replace(/[÷:]/g, '/'); }

  function draw() {
    form.style.setProperty('--nl', len());
    rowsEl.innerHTML = guesses.map(function (g, r) {
      return '<div class="nrow">' + g.eq.split('').map(function (c, i) {
        return '<button type="button" class="ncell f' + g.fb[i] + '" data-r="' + r + '" data-i="' + i + '" aria-label="Square ' + (i + 1) + ' ' + show(c) + ': ' + ['grey', 'orange', 'green'][g.fb[i]] + '">' + show(c) + '</button>';
      }).join('') + '<button type="button" class="nsdel" data-del="' + r + '" aria-label="Remove guess">✕</button></div>';
    }).join('');
  }
  function add(eq) {
    eq = norm(eq);
    if (!(target() > 0)) { out.innerHTML = '<p class="warn">First type the target number from your game.</p>'; return; }
    var w = N.why(eq, len(), target());
    if (w) { out.innerHTML = '<p class="warn">' + w + '</p>'; return; }
    if (guesses.length >= 6) { out.innerHTML = '<p class="warn">Six guesses is the maximum.</p>'; return; }
    guesses.push({ eq: eq, fb: eq.split('').map(function () { return 0; }) });
    input.value = ''; out.innerHTML = '<p>Now tap each square until its colour matches your game, then press <strong>Find the answer</strong>.</p>'; draw();
  }
  function solve() {
    if (!(target() > 0)) { out.innerHTML = '<p class="warn">First type the target number from your game.</p>'; return; }
    if (!worker) { out.innerHTML = '<p class="warn">Your browser blocked the solver worker.</p>'; return; }
    out.innerHTML = '<p>Checking every possible answer…</p>';
    var id = ++reqId;
    worker.onmessage = function (e) {
      var d = e.data; if (d.id !== id) return;
      if (!d.count) { out.innerHTML = '<p class="warn">No answer fits these colours. Check that every square has the same colour as in your game.</p>'; return; }
      var h = '<div class="card"><p><strong>' + d.count + '</strong> of ' + d.total + ' possible answers still fit.</p>';
      if (d.count === 1) h += '<p class="ok" style="font-size:1.4rem;font-weight:800">Answer: ' + show(d.best) + '</p>';
      else h += '<p>Best next guess: <strong style="font-size:1.2rem">' + show(d.best) + '</strong> <button type="button" class="btn" data-use="' + d.best + '">Use it</button></p>' +
        '<p><button type="button" class="btn" data-hint>Just a hint, please</button></p><ol class="nshints"></ol>' +
        '<details><summary>Show the possible answers' + (d.count > 60 ? ' (first 60)' : '') + '</summary><p class="nslist">' + d.list.map(show).join(' · ') + '</p></details>';
      out.innerHTML = h + '</div>'; lastHint = d.hint;
    };
    worker.postMessage({ id: id, len: len(), target: target(), guesses: guesses });
  }

  form.addEventListener('submit', function (e) { e.preventDefault(); if (input.value.trim()) add(input.value); else solve(); });
  form.querySelector('[data-solve]').addEventListener('click', solve);
  form.querySelector('[data-clear]').addEventListener('click', function () { guesses = []; draw(); out.innerHTML = ''; });
  form.elements.len.addEventListener('change', function () { guesses = []; draw(); out.innerHTML = ''; input.maxLength = len() + 4; });
  form.querySelector('[data-example]').addEventListener('click', function () {
    form.elements.len.value = '6'; form.elements.target.value = '41';
    guesses = EXAMPLE.map(function (g) { return { eq: g.eq, fb: g.fb.slice() }; });
    draw(); solve();
  });
  rowsEl.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.hasAttribute('data-del')) { guesses.splice(+b.getAttribute('data-del'), 1); draw(); return; }
    var g = guesses[+b.getAttribute('data-r')], i = +b.getAttribute('data-i');
    g.fb[i] = (g.fb[i] + 1) % 3; draw();
  });
  function hintText(k) {
    var h = lastHint;
    if (k === 0) return h.all.length ? 'The answer uses ' + h.all.map(show).join(' and ') + (h.any.length > h.all.length ? ' (and maybe another sign).' : '.') : 'The answer uses one or more of these signs: ' + h.any.map(show).join(', ') + '.';
    if (k - 1 < h.fixed.length) return 'Square ' + h.fixed[k - 1][0] + ' is ' + show(h.fixed[k - 1][1]) + '.';
    return 'No more safe hints – play the best next guess above, or open the list of possible answers.';
  }
  out.addEventListener('click', function (e) {
    var b = e.target.closest('[data-use]'); if (b) { add(b.getAttribute('data-use')); return; }
    if (e.target.closest('[data-hint]') && lastHint) {
      var ol = out.querySelector('.nshints'), k = ol.children.length, li = document.createElement('li');
      li.textContent = hintText(k); ol.appendChild(li);
      if (k - 1 >= lastHint.fixed.length) e.target.closest('[data-hint]').disabled = true;
    }
  });
})();
