/* I3, chapter 4: Pt2Cl4(C2H4)2 from a crystal, COD record 2216761, to turn. The two metals are on x, the squares lie in the plane of x and y, and the places are in
   angstroms. The hydrogen atoms were not measured and are left out. See figure.yaml. */
chbFigure("pair-of-platinum", (function () {
  var S = chbSpace, W = 440, H = 320, METAL = ["#CBD2DA", "#1F2328"], R = 0.5;
  var METALS = [[-1.727, 0, 0], [1.727, 0, 0]];
  var ATOMS = [["Cl", -3.27, -1.647, -0.004], ["Cl", 0.025, -1.59, 0], ["Cl", -0.025, 1.59, 0], ["C", -3.146, 1.376, -0.72], ["C", -3.161, 1.462, 0.682],
    ["Cl", 3.27, 1.647, 0.004], ["C", 3.146, -1.376, 0.72], ["C", 3.161, -1.462, -0.682]];
  var HELD = [[0, 1, 2, 3, 4], [1, 2, 5, 6, 7]];                // the neighbours of each metal

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.asin(Math.min(1, Math.abs(S.view([0, 0, 1], v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { angle: a, say: a <= 15 ? "plane" : a >= 75 ? "top" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 37 }, out = S.molecule({ atoms: ATOMS, bonds: [[3, 4, 1], [6, 7, 1]] }, o, t.f2);
      function stick(p, q, ra, rb) {
        var d = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        var e = [ra / d, 1 - rb / d].map(function (s) { return S.place([0, 1, 2].map(function (k) { return p[k] + s * (q[k] - p[k]); }), o); });
        out.push({ z: (S.place(p, o).z + S.place(q, o).z) / 2, svg: S.line([e[0].x, e[0].y], [e[1].x, e[1].y], "stick", t.f2) });
      }
      METALS.forEach(function (p, i) {
        var a = S.place(p, o), r = R * o.scale * a.f;
        HELD[i].forEach(function (k) { stick(p, ATOMS[k].slice(1), R, 0.36); });
        out.push({ z: a.z, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + t.f2(a.x) +
          '" y="' + t.f2(a.y + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="' + METAL[1] + '" text-anchor="middle">Pt</text>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
