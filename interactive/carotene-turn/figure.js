/* O1, chapter 11: beta-carotene that turns, with the row of eleven double bonds; see figure.yaml. `chb model beta-carotene`
   prints the places. */
chbFigure("carotene-turn", (function () {
  var S = chbSpace, W = 440, H = 290;
  var CAROTENE = { atoms: [["C", 11.141, 0.765, -2.504], ["C", 11.863, 0.796, -1.177], ["C", 11.556, 0.016, -0.111],
      ["C", 12.38, 0.025, 1.195], ["C", 13.732, 0.763, 1.001], ["C", 13.575, 2.063, 0.229],
      ["C", 13.003, 1.791, -1.156], ["C", 11.569, 0.731, 2.304], ["C", 12.724, -1.402, 1.682],
      ["C", 10.407, -0.886, -0.129], ["C", 9.134, -0.455, -0.133], ["C", 7.928, -1.288, -0.133],
      ["C", 6.728, -0.668, -0.133], ["C", 5.413, -1.283, -0.133], ["C", 4.279, -0.561, -0.133],
      ["C", 2.907, -1.084, -0.133], ["C", 1.888, -0.197, -0.133], ["C", 0.467, -0.483, -0.133],
      ["C", -0.467, 0.483, -0.133], ["C", -1.888, 0.198, -0.133], ["C", -2.907, 1.084, -0.133],
      ["C", -4.279, 0.561, -0.133], ["C", -5.413, 1.283, -0.133], ["C", -6.728, 0.668, -0.133],
      ["C", -7.928, 1.288, -0.133], ["C", -9.134, 0.455, -0.133], ["C", -10.407, 0.886, -0.129],
      ["C", -11.556, -0.016, -0.111], ["C", -11.863, -0.797, -1.177], ["C", -13.003, -1.792, -1.156],
      ["C", -13.574, -2.063, 0.229], ["C", -13.732, -0.763, 1.001], ["C", -12.38, -0.024, 1.195],
      ["C", -12.724, 1.403, 1.681], ["C", -11.569, -0.731, 2.304], ["C", -11.141, -0.766, -2.504],
      ["C", -8.123, 2.784, -0.135], ["C", -2.739, 2.584, -0.133], ["C", 2.739, -2.584, -0.133],
      ["C", 8.123, -2.784, -0.134]],
    bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [3, 7, 1], [3, 8, 1], [2, 9, 1],
      [9, 10, 2], [10, 11, 1], [11, 12, 2], [12, 13, 1], [13, 14, 2], [14, 15, 1], [15, 16, 2], [16, 17, 1],
      [17, 18, 2], [18, 19, 1], [19, 20, 2], [20, 21, 1], [21, 22, 2], [22, 23, 1], [23, 24, 2], [24, 25, 1],
      [25, 26, 2], [26, 27, 1], [27, 28, 2], [28, 29, 1], [29, 30, 1], [30, 31, 1], [31, 32, 1], [32, 27, 1],
      [32, 33, 1], [32, 34, 1], [28, 35, 1], [24, 36, 1], [20, 37, 1], [15, 38, 1], [11, 39, 1]] };
  // The row: both atoms of each double bond.
  var ROW = CAROTENE.bonds.filter(function (b) { return b[2] === 2; });
  var IN = {}; ROW.forEach(function (b) { IN[b[0]] = IN[b[1]] = true; });
  var FIRST = CAROTENE.atoms[1].slice(1), LAST = CAROTENE.atoms[28].slice(1);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = S.view(FIRST, v.turn, v.tilt), b = S.view(LAST, v.turn, v.tilt), seen = Math.hypot(a[0] - b[0], a[1] - b[1]);
      var side = v.turn % 180 === 0;
      return { shown: v.row ? Object.keys(IN).length : 0, double: ROW.length, seen: seen,
        say: v.row ? "row" : seen < 6 ? "end" : side && v.tilt === 0 ? "front" : side && Math.abs(v.tilt) === 90 ? "edge" : "turning" };
    },
    draw: function (v, m, t) {
      // Without perspective: the rod is as long as the distance of the eye in chbSpace.molecule.
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 13 }, parts = [], f2 = t.f2;
      var at = CAROTENE.atoms.map(function (a) { return S.place(a.slice(1), o, true); });
      CAROTENE.bonds.forEach(function (b) {
        var p = at[b[0]], q = at[b[1]], dx = q.x - p.x, dy = q.y - p.y, n = Math.hypot(dx, dy) || 1;
        (b[2] === 2 ? [-1.9, 1.9] : [0]).forEach(function (s) {
          parts.push({ z: (p.z + q.z) / 2, svg: S.line([p.x - s * dy / n, p.y + s * dx / n], [q.x - s * dy / n, q.y + s * dx / n], "stick", f2) });
        });
      });
      at.forEach(function (p, i) {
        var hex = v.row && IN[i] ? "#E8710A" : S.COLOURS.C[0];
        parts.push({ z: p.z, svg: '<circle class="atom" cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="4.6" fill="' + hex + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
