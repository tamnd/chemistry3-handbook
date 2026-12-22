/* P1, chapter 14: one molecule of ice and its four neighbours, to turn and to build up. The oxygen atoms are 276.7 pm apart
   and stand at the corners of a tetrahedron, as in _p1_14.ice of figs/P1. Lengths are in angstroms. */
chbFigure("ice-lattice", (function () {
  var S = chbSpace, W = 400, H = 280, OO = 2.767, OH = 0.96, K = 1 / Math.sqrt(3);
  var CORNER = [[K, K, K], [-K, -K, K], [K, -K, -K], [-K, K, -K]];
  function at(p, d, s) { return p.map(function (x, k) { return x + s * d[k]; }); }
  function minus(d) { return d.map(function (x) { return -x; }); }
  function water(o, u, v) {
    return { atoms: [["O"].concat(o), ["H"].concat(at(o, u, OH)), ["H"].concat(at(o, v, OH))], bonds: [[0, 1, 1], [0, 2, 1]] };
  }
  // The middle molecule, then two that take its hydrogens, then two that give it one.
  var FIVE = [water([0, 0, 0], CORNER[0], CORNER[1])].concat(CORNER.map(function (d, k) {
    var free = CORNER.filter(function (x, j) { return j !== k; }).map(minus);
    return k < 2 ? water(at([0, 0, 0], d, OO), free[0], free[1]) : water(at([0, 0, 0], d, OO), minus(d), free[0]);
  }));
  function held(k, o, f2) {
    var give = k < 3, h = FIVE[give ? 0 : k].atoms[give ? k : 1].slice(1), q = FIVE[give ? k : 0].atoms[0].slice(1);
    var d = q.map(function (x, i) { return (x - h[i]) / (OO - OH); }), a = S.place(at(h, d, 0.27), o), b = S.place(at(q, d, -0.4), o);
    return { z: (a.z + b.z) / 2, svg: '<path class="force" stroke-dasharray="5 4" d="M' + f2(a.x) + "," + f2(a.y) + " L" + f2(b.x) + "," + f2(b.y) + '"/>' };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { given: Math.min(v.n, 2), taken: Math.max(v.n - 2, 0), say: v.n === 0 ? "none" : v.n < 4 ? "some" : "full" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 36 }, all = [];
      for (var k = 0; k <= v.n; k++) {
        all = all.concat(S.molecule(FIVE[k], o, t.f2));
        if (k) all.push(held(k, o, t.f2));
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
    },
  };
})());
