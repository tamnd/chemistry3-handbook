/* E1, chapter 6: a chain of 16 carbon atoms in a coat of hydrogen or of fluorine, which turns. The places are computed from the bonds
   and angles in figs/E1/_e1_06_chain.py, by the same steps; all balls have the radii of van der Waals. See figure.yaml. */
chbFigure("fluorine-coat-turn", (function () {
  var S = chbSpace, W = 420, H = 210, SCALE = 14.5, N = 16, RAD = Math.PI / 180;
  // bond C-C, angle C-C-C, turn from one carbon to the next, bond to the coat, angle in the coat, radius, colour, edge
  var COAT = [{ s: "H", v: [1.53, 112.7, 180, 1.09, 107], r: 1.2, fill: "#FFFFFF", edge: "#8B8F96" },
    { s: "F", v: [1.54, 116, 168, 1.35, 109], r: 1.47, fill: "#B9DF8D", edge: "#4C7A12" }];
  var MASS = { C: 12.011, H: 1.008, F: 18.998 }, made = [];

  function unit(a) { var n = Math.hypot(a[0], a[1], a[2]); return [a[0] / n, a[1] / n, a[2] / n]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }

  function build(k) {
    var v = COAT[k].v, t = v[2] * RAD, far = 2 * v[0] * Math.sin(v[1] * RAD / 2), a = 2 * (1 - Math.cos(t)), b = 2 * (1 - Math.cos(2 * t));
    var r2 = (4 * v[0] * v[0] - far * far) / (4 * a - b), d = Math.sqrt(v[0] * v[0] - a * r2), r = Math.sqrt(r2), row = [], atoms = [], wide = 0, i;
    var up = Math.cos(v[4] * RAD / 2) * v[3], out = Math.sin(v[4] * RAD / 2) * v[3];
    for (i = 0; i < N + 2; i++) row.push([d * (i - (N + 1) / 2), r * Math.cos(i * t), r * Math.sin(i * t)]);
    for (i = 1; i <= N; i++) {
      var p = row[i], q = row[i - 1], n = row[i + 1];
      var away = unit([0, 1, 2].map(function (j) { return 2 * p[j] - q[j] - n[j]; })), side = unit(cross([n[0] - q[0], n[1] - q[1], n[2] - q[2]], away));
      atoms.push(["C", p]);
      [1, -1].forEach(function (s) { atoms.push(["X", [0, 1, 2].map(function (j) { return p[j] + up * away[j] + s * out * side[j]; })]); });
      if (i === 1 || i === N) {
        var e = i === 1 ? q : n, u = unit([e[0] - p[0], e[1] - p[1], e[2] - p[2]]);
        atoms.push(["X", [p[0] + v[3] * u[0], p[1] + v[3] * u[1], p[2] + v[3] * u[2]]]);
      }
    }
    atoms.forEach(function (at) { if (at[0] === "X") wide = Math.max(wide, Math.hypot(at[1][1], at[1][2]) + COAT[k].r); });
    return { atoms: atoms, wide: 2 * wide };
  }

  function chain(k) { return made[k] || (made[k] = build(k)); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var x = 2 * MASS[COAT[v.coat].s], along = S.place([1, 0, 0], { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 }, true);
      return { share: 100 * x / (x + MASS.C), wide: chain(v.coat).wide / 10, say: Math.hypot(along.x, along.y) < 0.5 ? "end" : v.coat ? "fluorine" : "hydrogen" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, c = COAT[v.coat];
      var balls = chain(v.coat).atoms.map(function (a) {
        var p = S.place(a[1], o, true), r = SCALE * (a[0] === "C" ? 1.7 : c.r);
        return { z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" stroke-width="1" stroke="' + (a[0] === "C" ? "#1F2226" : c.edge) + '" fill="' +
          (a[0] === "C" ? "#43474D" : c.fill) + '"/><circle cx="' + t.f2(p.x - 0.3 * r) + '" cy="' + t.f2(p.y - 0.32 * r) + '" r="' + t.f2(0.18 * r) + '" fill="#FFFFFF" fill-opacity="0.55"/>' };
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(balls);
    },
  };
})());
