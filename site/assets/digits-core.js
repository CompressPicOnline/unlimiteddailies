/* Unlimited Dailies - Digits-style numbers puzzle: reach the target from six numbers with + − × ÷ (own code). Also runs as a Web Worker for the solver. */
(function (root) {
  'use strict';
  var LEVELS = {
    easy: { label: 'Easy', min: 20, max: 99, steps: 2, big: [10, 15, 20, 25] },
    medium: { label: 'Medium', min: 100, max: 249, steps: 3, big: [10, 11, 15, 20, 25] },
    hard: { label: 'Hard', min: 200, max: 499, steps: 3, big: [11, 12, 13, 15, 20, 25] },
    expert: { label: 'Expert', min: 300, max: 999, steps: 4, big: [12, 13, 15, 17, 19, 25] },
    daily: { label: 'Daily', min: 100, max: 399, steps: 3, big: [10, 11, 12, 15, 20, 25] }
  };
  var OPS = ['+', '-', '*', '/'], SHOW = { '+': '+', '-': '−', '*': '×', '/': '÷' };
  function rng(seed) {
    var a = seed >>> 0;
    return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  // Positive whole results only; null if not allowed.
  function apply(a, op, b) {
    if (op === '+') return a + b;
    if (op === '-') return a > b ? a - b : null;
    if (op === '*') return a * b;
    if (op === '/') return b && a % b === 0 ? a / b : null;
    return null;
  }
  // Shortest list of steps [{a,op,b,r}] that makes target from nums (each number used at most once).
  // Returns { steps, exact, best } – when no exact answer exists (or time runs out) it gives the closest value found.
  function solve(nums, target, ms) {
    var end = Date.now() + (ms || 3000), best = { d: Infinity, v: null, steps: [] }, out = null, seen, timedOut = false, n = 0;
    function look(arr, path) {
      for (var i = 0; i < arr.length; i++) {
        var d = Math.abs(arr[i] - target);
        if (d < best.d || (d === best.d && path.length < best.steps.length)) best = { d: d, v: arr[i], steps: path.slice() };
      }
    }
    function dfs(arr, path, left) {
      if (out || timedOut) return;
      if ((++n & 1023) === 0 && Date.now() > end) { timedOut = true; return; }
      var key = left + ':' + arr.slice().sort(function (x, y) { return x - y; }).join(',');
      if (seen[key]) return; seen[key] = 1;
      for (var i = 0; i < arr.length; i++) for (var j = 0; j < arr.length; j++) {
        if (i === j) continue;
        var a = arr[i], b = arr[j];
        for (var o = 0; o < 4; o++) {
          var op = OPS[o];
          if ((op === '+' || op === '*') && i > j) continue; // same as the swapped pair
          if ((op === '*' || op === '/') && b === 1) continue; // changes nothing
          var r = apply(a, op, b);
          if (r === null) continue;
          var next = []; for (var k = 0; k < arr.length; k++) if (k !== i && k !== j) next.push(arr[k]);
          next.push(r);
          path.push({ a: a, op: op, b: b, r: r });
          if (r === target) { out = path.slice(); path.pop(); return; }
          var d = Math.abs(r - target);
          if (d < best.d) best = { d: d, v: r, steps: path.slice() };
          if (left > 1 && next.length > 1) dfs(next, path, left - 1);
          path.pop();
          if (out || timedOut) return;
        }
      }
    }
    if (nums.indexOf(target) >= 0) return { steps: [], exact: true, timedOut: false };
    look(nums, []);
    for (var depth = 1; depth < nums.length && !out && !timedOut; depth++) { seen = {}; dfs(nums.slice(), [], depth); }
    return out ? { steps: out, exact: true, timedOut: false } : { steps: best.steps, exact: false, closest: best.v, timedOut: timedOut };
  }
  function generate(level, seed) {
    var L = LEVELS[level], r = rng(seed * 7919 + L.min * 13 + 5);
    for (var tries = 0; tries < 2000; tries++) {
      var nums = [];
      while (nums.length < 4) nums.push(1 + Math.floor(r() * 9));
      var bigs = L.big.slice();
      for (var b = 0; b < 2; b++) nums.push(bigs.splice(Math.floor(r() * bigs.length), 1)[0]);
      if (nums.filter(function (x) { return x === 1; }).length > 1) continue;
      // random chain of steps on a copy to propose a target
      var pool = nums.slice(), k = L.steps + Math.floor(r() * 2), v = null;
      for (var s = 0; s < k && pool.length > 1; s++) {
        var i = Math.floor(r() * pool.length), x = pool.splice(i, 1)[0], j = Math.floor(r() * pool.length), y = pool.splice(j, 1)[0];
        var op = OPS[Math.floor(r() * 4)], res = apply(Math.max(x, y), op, Math.min(x, y));
        if (res === null) res = x + y;
        pool.push(res); v = res;
      }
      if (v === null || v < L.min || v > L.max) continue;
      var sol = solve(nums, v, 2000);
      if (!sol.exact || sol.steps.length < L.steps) continue; // too easy
      for (var m = nums.length - 1; m > 0; m--) { var q = Math.floor(r() * (m + 1)), t = nums[m]; nums[m] = nums[q]; nums[q] = t; }
      return { nums: nums, target: v, steps: sol.steps };
    }
    return null;
  }
  function fmtStep(s) { return s.a + ' ' + SHOW[s.op] + ' ' + s.b + ' = ' + s.r; }
  var api = { LEVELS: LEVELS, OPS: OPS, SHOW: SHOW, apply: apply, solve: solve, generate: generate, fmtStep: fmtStep };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.DigitsCore = api;
  // Worker mode: { id, nums, target } → { id, result }
  if (typeof document === 'undefined' && typeof importScripts === 'function') {
    root.onmessage = function (e) { var d = e.data; root.postMessage({ id: d.id, result: d.gen ? generate(d.level, d.seed) : solve(d.nums, d.target, 8000) }); };
  }
})(typeof self !== 'undefined' ? self : this);
