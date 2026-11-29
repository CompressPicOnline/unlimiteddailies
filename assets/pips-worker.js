/* Builds Pips-style boards (and runs the solver) off the main thread so the page never freezes. */
importScripts('/assets/pips-core.js' + self.location.search);
self.onmessage = function (e) {
  var d = e.data, P = self.PipsCore;
  if (d.solve) { self.postMessage({ id: d.id, result: P.solve(d.solve, 2, Date.now() + (d.ms || 8000)) }); return; }
  self.postMessage({ id: d.id, puzzle: P.generate(d.level, d.seed) });
};
