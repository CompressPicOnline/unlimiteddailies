/* Lists every valid equation and filters it by the user's clues off the main thread. */
importScripts('/assets/nerdle-core.js' + self.location.search);
var cache = {};
self.onmessage = function (e) {
  var d = e.data, N = self.NerdleCore, all = cache[d.len];
  if (!all) { all = []; for (var l = 3; l <= d.len - 2; l++) all = all.concat(N.allEquations(d.len, l)); cache[d.len] = all; }
  var c = N.filter(all, d.guesses);
  self.postMessage({ id: d.id, total: all.length, count: c.length, list: c.slice(0, 60), best: c.length ? N.bestGuess(c, 900) : '', hint: c.length > 1 ? hints(c, d.guesses) : null });
};
// Spoiler-free hints over ALL remaining candidates: where = can be, signs every answer uses, squares that are certain.
function hints(c, gs) {
  var eq = {}, fixed = c[0].split(''), all = null, any = {};
  c.forEach(function (s) {
    eq[s.indexOf('=') + 1] = 1;
    for (var i = 0; i < fixed.length; i++) if (fixed[i] !== s[i]) fixed[i] = null;
    var o = {}; s.replace(/[+\-*\/]/g, function (k) { o[k] = any[k] = 1; });
    all = all ? all.filter(function (k) { return o[k]; }) : Object.keys(o);
  });
  var f = [];
  fixed.forEach(function (ch, i) { if (ch && !gs.some(function (g) { return g.fb[i] === 2; })) f.push([i + 1, ch]); });
  return { eq: Object.keys(eq).map(Number).sort(), all: all, any: Object.keys(any), fixed: f };
}
