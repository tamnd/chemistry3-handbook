/* I3, chapter 14: the heart of methylcobalamin from a crystal, COD record 4321144, to turn. The places are in angstroms. See figure.yaml. */
chbFigure("methylcobalamin-in-space", (function () {
  var S = chbSpace, W = 440, H = 320, R = 0.5, COBALT = [0, 2.2, 0], METHYL = 23;
  var ATOMS = [["N", -1.87, 2.16, 0.1], ["N", -0.12, 2.28, -1.92], ["N", 1.91, 2.16, 0.1], ["N", -0.12, 2.28, 1.87], ["C", -2.47, 1.91, 1.46], ["C", -3.91, 2.54, 1.31],
    ["C", -4.19, 2.34, -0.22], ["C", -2.77, 2.45, -0.77], ["C", -2.5, 2.79, -2.14], ["C", -1.25, 2.66, -2.66], ["C", -0.8, 2.99, -4.09], ["C", 0.53, 2.21, -4.17],
    ["C", 0.95, 2.21, -2.72], ["C", 2.26, 2.13, -2.3], ["C", 2.73, 2.16, -0.98], ["C", 4.18, 2.3, -0.62], ["C", 4.15, 1.98, 0.9], ["C", 2.68, 2.17, 1.25],
    ["C", 2.2, 2.24, 2.54], ["C", 0.78, 2.33, 2.81], ["C", 0.12, 2.62, 4.2], ["C", -1.36, 2.3, 3.86], ["C", -1.46, 2.63, 2.38], ["C", 0.06, 4.18, -0.04],
    ["N", 0.85, -2.0, 0.45], ["C", 0.9, -0.67, 0.7], ["N", 0.11, 0.04, -0.07], ["C", -1.53, -0.75, -1.84], ["C", -1.99, -1.86, -2.52], ["C", -1.48, -3.16, -2.23],
    ["C", -0.51, -3.33, -1.21], ["C", -0.08, -2.18, -0.55], ["C", -0.54, -0.91, -0.88], ["C", -3.05, -1.7, -3.59], ["C", -1.94, -4.36, -3.0]];
  var BONDS = [[0, 4, 1], [0, 7, 1], [1, 9, 1], [1, 12, 1], [2, 14, 1], [2, 17, 1], [3, 19, 1], [3, 22, 1], [4, 5, 1], [4, 22, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1], [9, 10, 1], [10, 11, 1], [11, 12, 1], [12, 13, 1], [13, 14, 1], [14, 15, 1], [15, 16, 1], [16, 17, 1], [17, 18, 1], [18, 19, 1], [19, 20, 1], [20, 21, 1], [21, 22, 1], [24, 25, 1], [24, 31, 1], [25, 26, 1], [26, 32, 1], [27, 28, 1], [27, 32, 1], [28, 29, 1], [28, 33, 1], [29, 30, 1], [29, 34, 1], [30, 31, 1], [31, 32, 1]];
  var ARMS = [0, 1, 2, 3, 26, 23];                                               // the neighbours of cobalt
  var UP = [0.030283, 0.999337, -0.020189];                                                 // from cobalt to the methyl group

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.acos(Math.max(-1, Math.min(1, S.view(UP, v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { angle: a, say: a <= 35 ? "above" : a >= 145 ? "below" : a >= 65 && a <= 115 ? "side" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 26 }, out = S.molecule({ atoms: ATOMS, bonds: BONDS }, o, t.f2), a = S.place(COBALT, o), r = R * o.scale * a.f;
      ARMS.forEach(function (k) {
        var q = ATOMS[k].slice(1), d = Math.hypot(q[0] - COBALT[0], q[1] - COBALT[1], q[2] - COBALT[2]), red = k === METHYL;
        var e = [R / d, 1 - 0.36 / d].map(function (s) { return S.place([0, 1, 2].map(function (i) { return COBALT[i] + s * (q[i] - COBALT[i]); }), o); });
        out.push({ z: (a.z + S.place(q, o).z) / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) + '"' +
          (red ? ' style="stroke:#BE123C;stroke-width:6"' : "") + "/>" });
      });
      out.push({ z: a.z, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="#CBD2DA"/><text class="symbol" x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 0.36 * r) +
        '" font-size="' + t.f2(r) + '" fill="#1F2328" text-anchor="middle">Co</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
