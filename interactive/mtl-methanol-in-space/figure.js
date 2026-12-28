/* T4, chapter 12: two molecules of methanol and the hydrogen bond between them. The places come from pair() in figs/T4/t4-12-methanol-in-space.py. */
chbFigure("mtl-methanol-in-space", (function () {
  var S = chbSpace, W = 440, H = 300, UP = 0.95, DEEP = 0.35, BONDS = [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1]];
  var ONE = { atoms: [["C", -1.861, -1.35, 0], ["O", -1.4, 0, 0], ["H", -2.957, -1.37, 0], ["H", -1.495, -1.87, -0.892], ["H", -1.495, -1.87, 0.892], ["H", -0.444, 0, 0]], bonds: BONDS };
  var TWO = { atoms: [["C", 1.876, -1.165, 0.673], ["O", 1.4, 0, 0], ["H", 1.514, -1.172, 1.707], ["H", 1.514, -2.065, 0.162], ["H", 2.972, -1.172, 0.677], ["H", 1.723, -0.009, -0.9]], bonds: BONDS };
  [ONE, TWO].forEach(function (m) { m.atoms = m.atoms.map(function (a) { return [a[0], a[1], a[2] + UP, a[3] - DEEP]; }); });   /* the middle of the pair comes to the origin */

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = S.view([-1.4, 0, 0], v.turn, v.tilt), q = S.view([1.4, 0, 0], v.turn, v.tilt), seen = Math.hypot(q[0] - p[0], q[1] - p[1]) / 10;
      return { far: 0.28, seen: seen, say: seen > 0.279 ? "side" : seen < 0.06 ? "along" : "turned" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 152, scale: 42 };
      var a = S.place([-0.12, UP, -DEEP], o), b = S.place([0.98, UP, -DEEP], o);
      var parts = S.molecule(ONE, o, t.f2).concat(S.molecule(TWO, o, t.f2));
      parts.push({ z: (a.z + b.z) / 2, svg: S.line([a.x, a.y], [b.x, b.y], "ref", t.f2) });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        '<line class="ref" x1="12" y1="16" x2="36" y2="16"/><text class="lab" x="42" y="20" text-anchor="start">' + (vi ? "liên kết hydrogen" : "hydrogen bond") + "</text>";
    },
  };
})());
