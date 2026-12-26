/* E2, chapter 4: oxygen and ozone to the same scale, to turn; see figure.yaml. The places are those of structures/oxygen.yaml and
   structures/ozone.yaml, from measured lengths and the measured angle. The two bonds of ozone are alike, so each has one full and one dashed line. */
chbFigure("ozone-model", (function () {
  var S = chbSpace, W = 460, H = 250, SCALE = 58, X = 1.0885, Y = 0.6697, DOWN = 0.34;
  var OXYGEN = { atoms: [["O", -0.6038, 0, 0], ["O", 0.6038, 0, 0]], bonds: [[0, 1, 2]] };
  var OZONE = { atoms: [["O", -X, -Y + DOWN, 0], ["O", 0, DOWN, 0], ["O", X, -Y + DOWN, 0]], bonds: [[0, 1, 2], [1, 2, 2]] };
  function text(x, y, s) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function seen(turn, tilt) {                                                              // the angle on the page, seen from far away
    var a = turn * Math.PI / 180, b = tilt * Math.PI / 180, d = X * Math.sin(a) * Math.sin(b), h = -Y * Math.cos(b), x = X * Math.cos(a);
    var p = [-x, h - d], q = [x, h + d];
    return Math.abs(Math.atan2(p[0] * q[1] - p[1] * q[0], p[0] * q[0] + p[1] * q[1])) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = seen(v.turn, v.tilt);
      return { seen: a, say: a > 165 ? "row" : a < 75 ? "behind" : Math.abs(a - 116.8) < 2 ? "face" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 125, cy: 105, scale: SCALE }, vi = t.lang === "vi";
      var left = S.molecule(OXYGEN, o, t.f2), right = S.molecule(OZONE, { turn: v.turn, tilt: v.tilt, cx: 325, cy: 105, scale: SCALE }, t.f2);
      right = right.map(function (p, i) { return i === 1 || i === 3 ? { z: p.z, svg: p.svg.replace("<line ", '<line stroke-dasharray="5 4" ') } : p; });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(left) + S.paint(right) +
        text(125, 216, "oxygen, O₂") + text(325, 216, "ozone, O₃") + text(125, 236, "121 pm") +
        text(325, 236, vi ? "hai lần 128 pm, góc 117°" : "two times 128 pm, angle 117°");
    },
  };
})());
