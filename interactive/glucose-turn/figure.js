/* P1, chapter 2: a molecule of glucose that turns. The slider picks one element, and the atoms of the others fade. The
   places are those of structures/beta-d-glucose.yaml, a calculated shape; `chb model beta-d-glucose` prints them. */
chbFigure("glucose-turn", (function () {
  var S = chbSpace, W = 420, H = 230;
  var GLUCOSE = { atoms: [["C", 2.437, 1.103, -0.293], ["C", 1.071, 0.623, 0.218], ["C", 0.758, -0.796, -0.289], ["C", -0.626, -1.223,
      0.203], ["C", -1.67, -0.182, -0.191], ["C", -1.223, 1.205, 0.3], ["O", 0.057, 1.545, -0.211], ["O", -2.162,
      2.158, -0.179], ["O", -2.939, -0.552, 0.369], ["O", -0.95, -2.502, -0.362], ["O", 1.739, -1.737, 0.161], ["O",
      3.509, 0.357, 0.274], ["H", 2.494, 1.031, -1.385], ["H", 2.586, 2.157, -0.038], ["H", 1.113, 0.617, 1.317],
      ["H", 0.773, -0.818, -1.386], ["H", -0.618, -1.373, 1.29], ["H", -1.801, -0.181, -1.28], ["H", -1.228, 1.259,
      1.395], ["H", -1.821, 3.015, 0.132], ["H", -3.532, 0.201, 0.17], ["H", -1.901, -2.633, -0.17], ["H", 1.35,
      -2.617, -0.034], ["H", 3.247, -0.589, 0.242]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [5, 7, 1], [4, 8, 1], [3, 9, 1],
      [2, 10, 1], [0, 11, 1], [0, 12, 1], [0, 13, 1], [1, 14, 1], [2, 15, 1], [3, 16, 1], [4, 17, 1], [5, 18, 1], [7,
      19, 1], [8, 20, 1], [9, 21, 1], [10, 22, 1], [11, 23, 1]] };
  var ELEMENTS = [["C", 12.011], ["H", 1.008], ["O", 15.999]];

  function count(e) { return GLUCOSE.atoms.filter(function (a) { return a[0] === e; }).length; }
  var WHOLE = ELEMENTS.reduce(function (s, e) { return s + e[1] * count(e[0]); }, 0);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = v.pick ? [v.pick - 1] : [0, 1, 2], n = 0, g = 0;
      k.forEach(function (i) { n += count(ELEMENTS[i][0]); g += count(ELEMENTS[i][0]) * ELEMENTS[i][1]; });
      return { n: n, g: g, share: 100 * g / WHOLE, say: ["all", "c", "h", "o"][v.pick] };
    },
    draw: function (v, m, t) {
      var parts = S.molecule(GLUCOSE, { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 34 }, t.f2);
      var first = GLUCOSE.bonds.length;                       // each bond is single, so the atoms begin here
      parts = parts.map(function (p, i) {
        var fade = v.pick && (i < first || GLUCOSE.atoms[i - first][0] !== ELEMENTS[v.pick - 1][0]);
        return fade ? { z: p.z, svg: '<g opacity="0.22">' + p.svg + "</g>" } : p;
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
