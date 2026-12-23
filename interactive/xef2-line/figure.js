/* I1, chapter 12: xenon difluoride with its three lone pairs, to turn. See figure.yaml. */
chbFigure("xef2-line", (function () {
  var S = chbSpace, W = 420, H = 260, LONG = 1.977, MOLECULE = { atoms: [["Xe", 0, 0, 0], ["F", LONG, 0, 0], ["F", -LONG, 0, 0]], bonds: [[0, 1, 1], [0, 2, 1]] };
  var BELT = [90, 210, 330].map(function (a) { return [0, Math.sin(a * Math.PI / 180), Math.cos(a * Math.PI / 180)]; });
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = S.view([1, 0, 0], v.turn, v.tilt), share = Math.hypot(p[0], p[1]);
      return { seen: 200 * LONG * share, angle: 180, say: share > 0.85 ? "side" : share < 0.3 ? "end" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 66 };
      var parts = S.molecule(MOLECULE, o, t.f2).concat(BELT.map(function (d) { return S.lobe([0.3 * d[0], 0.3 * d[1], 0.3 * d[2]], d, o, t.f2, 2); }));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
