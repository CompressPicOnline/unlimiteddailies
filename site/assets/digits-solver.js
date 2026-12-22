/* Unlimited Dailies - Digits-style solver UI (search runs in a Web Worker). */
(function () {
  'use strict';
  var D = window.DigitsCore, form = document.getElementById('dsolver'), out = document.getElementById('dsolver-out');
  if (!D || !form || !out) return;
  var worker = null, seq = 0, hintOnly = false;
  try { worker = new Worker(document.querySelector('script[src*="digits-core.js"]').getAttribute('src')); } catch (e) { worker = null; }
  function esc(s) { return String(s).replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; }); }
  function show(res, target) {
    if (res.exact && !res.steps.length) { out.innerHTML = '<div class="card"><p><strong>' + target + '</strong> is already one of your numbers – no steps needed.</p></div>'; return; }
    if (hintOnly && res.exact && res.steps.length > 1) {
      out.innerHTML = '<div class="card"><p><strong>Hint – first step:</strong> ' + esc(D.fmtStep(res.steps[0])) + '</p><p>The target can be reached in ' + res.steps.length + ' steps from here. Try the rest yourself, or <button class="btn" type="button" data-all>Show all steps</button></p></div>';
      out.querySelector('[data-all]').addEventListener('click', function () { hintOnly = false; show(res, target); });
      return;
    }
    var steps = '<ol>' + res.steps.map(function (s) { return '<li>' + esc(D.fmtStep(s)) + '</li>'; }).join('') + '</ol>';
    out.innerHTML = '<div class="card">' + (res.exact
      ? '<p><strong>Solved in ' + res.steps.length + ' step' + (res.steps.length > 1 ? 's' : '') + '</strong> (the shortest way we found):</p>' + steps
      : '<p><strong>' + target + ' cannot be made exactly</strong> from these numbers' + (res.timedOut ? ' (search stopped after 8 seconds)' : '') + '. Closest: <strong>' + res.closest + '</strong>' + (res.steps.length ? ':' : '.') + '</p>' + (res.steps.length ? steps : '')) + '</div>';
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    hintOnly = !!(e.submitter && e.submitter.hasAttribute('data-hint'));
    var nums = form.nums.value.split(/[^0-9]+/).filter(Boolean).map(Number).filter(function (n) { return n > 0; }), target = parseInt(form.target.value, 10);
    if (nums.length < 2 || nums.length > 6 || nums.some(function (n) { return n > 9999; })) { out.innerHTML = '<p class="game-msg warn">Enter 2 to 6 whole numbers (each up to 9999), separated by spaces or commas.</p>'; return; }
    if (!(target > 0) || target > 99999) { out.innerHTML = '<p class="game-msg warn">Enter a target between 1 and 99999.</p>'; return; }
    out.innerHTML = '<p class="game-msg">Searching…</p>';
    var id = ++seq;
    if (worker) {
      worker.onmessage = function (m) { if (m.data.id === seq) show(m.data.result, target); };
      worker.postMessage({ id: id, nums: nums, target: target });
    } else setTimeout(function () { show(D.solve(nums, target, 2500), target); }, 20);
  });
  form.querySelector('[data-example]').addEventListener('click', function () { form.nums.value = '3 5 9 10 15 20'; form.target.value = '254'; form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event('submit')); });
  form.querySelector('[data-clear]').addEventListener('click', function () { form.reset(); out.innerHTML = ''; });
})();
