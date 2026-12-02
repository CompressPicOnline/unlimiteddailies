/* Lists every expression that hits the target and filters it by the user's clues off the main thread. */
importScripts('/assets/nerdle-core.js' + self.location.search, '/assets/mathler-core.js' + self.location.search);
var cache = {};
self.onmessage = function (e) {
  var d = e.data, M = self.MathlerCore, key = d.len + ':' + d.target, all = cache[key] || (cache[key] = M.allExprs(d.len, d.target));
  var c = M.filter(all, d.guesses);
  self.postMessage({ id: d.id, total: all.length, count: c.length, list: c.slice(0, 60), best: c.length ? M.bestGuess(c, 900) : '' });
};
