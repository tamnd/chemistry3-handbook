/* O1, chapter 10: ethene and propene with the cloud of the double bond, to turn. The places are those of structures/ethene.yaml
   and structures/propene.yaml, laid with the double bond along x and the sheet level. Each half of the cloud is an egg of a
   round size; the still twin figs/O1/o1-10-flat-six-atoms-turn.py computes its outline. */
chbFigure("flat-six-atoms-turn", (function () {
  var S = chbSpace, W = 420, H = 250;
  var ETHENE = { atoms: [["C", -0.67, 0, 0], ["C", 0.67, 0, 0], ["H", -1.23, 0, 0.93], ["H", -1.23, 0, -0.93], ["H", 1.23, 0, 0.93], ["H", 1.23, 0, -0.93]],
    bonds: [[0, 1, 2], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]] };
  var PROPENE = { atoms: [["C", 1.51, 0, 1.24], ["C", 0.67, 0, 0], ["C", -0.67, 0, 0], ["H", 2.15, 0.89, 1.25], ["H", 2.15, -0.89, 1.25], ["H", 0.9, 0, 2.15],
      ["H", 1.2, 0, -0.95], ["H", -1.24, 0, 0.92], ["H", -1.22, 0, -0.93]],
    bonds: [[0, 1, 1], [1, 2, 2], [0, 3, 1], [0, 4, 1], [0, 5, 1], [1, 6, 1], [2, 7, 1], [2, 8, 1]] };
  var EGG = [1.2, 0.58, 0.72], UP = 0.62;                       // half axes along x, y, z and the height of the middle, angstroms

  function pick(v) { return v.pick === 1 ? ETHENE : PROPENE; }

  /* the outline of an egg on the page is an ellipse; its matrix is the sum of the squares of the three turned half axes */
  function egg(side, o, f2) {
    var c = S.place([0, side * UP, 0], o), xx = 0, yy = 0, xy = 0, k, q, axis;
    for (k = 0; k < 3; k++) {
      axis = [0, 0, 0]; axis[k] = EGG[k];
      q = S.view(axis, o.turn, o.tilt);
      xx += q[0] * q[0]; yy += q[1] * q[1]; xy -= q[0] * q[1];
    }
    var mean = (xx + yy) / 2, far = Math.hypot((xx - yy) / 2, xy), s = o.scale * c.f, t = 0.5 * Math.atan2(2 * xy, xx - yy) * 180 / Math.PI;
    return { z: 100 * c.z, svg: '<ellipse cx="' + f2(c.x) + '" cy="' + f2(c.y) + '" rx="' + f2(s * Math.sqrt(mean + far)) + '" ry="' + f2(s * Math.sqrt(Math.max(0, mean - far))) +
      '" transform="rotate(' + f2(t) + " " + f2(c.x) + " " + f2(c.y) + ')" fill="#BE123C" fill-opacity="0.3" stroke="#BE123C" stroke-width="1"/>' };
  }

  // How much smaller the picture must be so that every ball stays inside. pts has [x, y, z, radius]; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o), r = o.scale * p.f * a[3], x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, room[0] / Math.max(r - x, 1), room[1] / Math.max(r + x, 1), room[2] / Math.max(r - y, 1), room[3] / Math.max(r + y, 1));
    }, 1);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = pick(v), flat = m.atoms.filter(function (a) { return Math.abs(a[2]) < 0.05; }).length, up = Math.abs(v.tilt);
      return { angle: up, flat: flat, out: m.atoms.length - flat, say: up <= 10 ? "side" : up >= 70 ? "above" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 50 };
      o.scale *= fit(pick(v).atoms.map(function (a) { return a.slice(1).concat(0.36); }), o, [208, 208, 123, 123]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(pick(v), o, t.f2).concat([egg(1, o, t.f2), egg(-1, o, t.f2)]));
    },
  };
})());
