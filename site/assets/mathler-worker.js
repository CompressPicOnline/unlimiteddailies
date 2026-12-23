/* Lists every expression that hits the target and filters it by the user's clues off the main thread. */
importScripts('/assets/nerdle-core.js' + self.location.search, '/assets/mathler-core.js' + self.location.search);
var cache = {};
self.onmessage = function (e) {
  var d = e.data, M = self.MathlerCore, key = d.len + ':' + d.target, all = cache[key] || (cache[key] = M.allExprs(d.len, d.target));
  var c = M.filter(all, d.guesses);
  self.postMessage({ id: d.id, total: all.length, count: c.length, list: c.slice(0, 60), best: c.length ? M.bestGuess(c, 900) : '', hint: c.length > 1 ? hints(c, d.guesses) : null });
};
// Spoiler-free hints over ALL remaining candidates: signs every answer uses, squares that are certain.
function hints(c, gs) {
  var fixed = c[0].split(''), all = null, any = {};
  c.forEach(function (s) {
    for (var i = 0; i < fixed.length; i++) if (fixed[i] !== s[i]) fixed[i] = null;
    var o = {}; s.replace(/[+\-*\/]/g, function (k) { o[k] = any[k] = 1; });
    all = all ? all.filter(function (k) { return o[k]; }) : Object.keys(o);
  });
  var f = [];
  fixed.forEach(function (ch, i) { if (ch && !gs.some(function (g) { return g.fb[i] === 2; })) f.push([i + 1, ch]); });
  return { all: all, any: Object.keys(any), fixed: f };
}
