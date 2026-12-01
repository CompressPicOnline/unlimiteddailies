/* Lists every valid equation and filters it by the user's clues off the main thread. */
importScripts('/assets/nerdle-core.js' + self.location.search);
var cache = {};
self.onmessage = function (e) {
  var d = e.data, N = self.NerdleCore, all = cache[d.len];
  if (!all) { all = []; for (var l = 3; l <= d.len - 2; l++) all = all.concat(N.allEquations(d.len, l)); cache[d.len] = all; }
  var c = N.filter(all, d.guesses);
  self.postMessage({ id: d.id, total: all.length, count: c.length, list: c.slice(0, 60), best: c.length ? N.bestGuess(c, 900) : '' });
};
