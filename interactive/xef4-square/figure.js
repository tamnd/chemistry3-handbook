/* I1, chapter 12: xenon tetrafluoride, to turn. See figure.yaml. */
chbFigure("xef4-square", (function () {
  var S = chbSpace, W = 420, H = 280, LONG = 1.95, Q = Math.SQRT1_2 * LONG;
  var MOLECULE = { atoms: [["Xe", 0, 0, 0], ["F", Q, 0, Q], ["F", Q, 0, -Q], ["F", -Q, 0, -Q], ["F", -Q, 0, Q]], bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var high = Math.abs(Math.sin(v.tilt * Math.PI / 180));
      return { high: 100 * high, angle: 90, say: high > 0.85 ? "above" : high < 0.3 ? "side" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 52 }, parts = S.molecule(MOLECULE, o, t.f2);
      if (v.pairs) [1, -1].forEach(function (s) { parts.push(S.lobe([0, 0.3 * s, 0], [0, s, 0], o, t.f2, 2)); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
