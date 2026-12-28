/* I3, chapter 5: HMn(CO)5 from a crystal, COD record 4343805 (neutrons), to turn. The hydrogen atom is on y, the places are in angstroms with manganese at zero. See figure.yaml. */
chbFigure("hydride-on-manganese", (function () {
  var S = chbSpace, W = 440, H = 320, METAL = ["#CBD2DA", "#1F2328"], R = 0.55;
  var ATOMS = [["H", 0, 1.6, 0], ["C", 0.002, -1.823, -0.04], ["O", 0.047, -2.964, -0.083], ["C", 1.818, 0.25, 0], ["O", 2.935, 0.46, 0.017], ["C", -0.021, 0.205, 1.83],
    ["O", 0.005, 0.37, 2.947], ["C", -1.827, 0.261, -0.028], ["O", -2.951, 0.45, -0.056], ["C", -0.019, 0.201, -1.878], ["O", -0.03, 0.43, -2.956]];
  var BONDS = [];                                               // from each carbon atom to its oxygen atom
  for (var b = 1; b < 11; b += 2) BONDS.push([b, b + 1, 1]);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.acos(Math.min(1, Math.abs(S.view([0, 1, 0], v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { angle: a, say: a <= 20 ? "end" : a >= 75 ? "side" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 - 12, scale: 38 }, out = S.molecule({ atoms: ATOMS, bonds: BONDS }, o, t.f2), zero = S.place([0, 0, 0], o), r = R * o.scale * zero.f;
      [0, 1, 3, 5, 7, 9].forEach(function (k) {
        var q = ATOMS[k].slice(1), d = Math.hypot(q[0], q[1], q[2]), e = [R / d, 1 - (k ? 0.36 : 0.26) / d].map(function (s) { return S.place(q.map(function (u) { return s * u; }), o); });
        out.push({ z: S.place(q, o).z / 2 + zero.z / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) + '"' +
          (k ? "" : ' style="stroke:#B45309"') + "/>" });
      });
      out.push({ z: zero.z, svg: '<circle class="atom" cx="' + t.f2(zero.x) + '" cy="' + t.f2(zero.y) + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + t.f2(zero.x) +
        '" y="' + t.f2(zero.y + 0.33 * r) + '" font-size="' + t.f2(0.9 * r) + '" fill="' + METAL[1] + '" text-anchor="middle">Mn</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
