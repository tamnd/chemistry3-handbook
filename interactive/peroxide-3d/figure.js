/* P2, chapter 7: hydrogen peroxide as balls and sticks that turn. The places are those of the record in structures/. */
chbFigure("peroxide-3d", (function () {
  var S = chbSpace, W = 400, H = 220;
  var MOL = { atoms: [["O", 0.7375, -0.0528, 0], ["O", -0.7375, -0.0528, 0], ["H", 0.817, 0.422, 0.819], ["H", -0.817, 0.422, -0.819]],
    bonds: [[0, 1, 1], [0, 2, 1], [1, 3, 1]] };
  function seen(v) {
    var d = [[0, 2], [1, 3]].map(function (b) {
      var p = b.map(function (i) { return S.view(MOL.atoms[i].slice(1), v.turn, v.tilt); });
      return Math.atan2(p[1][1] - p[0][1], p[1][0] - p[0][0]) * 180 / Math.PI;
    });
    var a = Math.abs(d[0] - d[1]) % 360;
    return Math.round(100 * (a > 180 ? 360 - a : a)) / 100;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { seen: seen(v), say: Math.abs(v.turn) === 90 && v.tilt === 0 ? "along" : "side" }; },
    draw: function (v, m, t) {
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        S.paint(S.molecule(MOL, { turn: v.turn, tilt: v.tilt, cx: 200, cy: 118, scale: 84 }, t.f2));
    },
  };
})());
