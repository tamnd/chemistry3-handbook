/* F4, chapter 10: caffeine and theobromine that turn. The two lie on each other by their nine ring atoms, so a move of the
   first slider changes only the place that has another number of carbon atoms. The places are those of structures/caffeine.yaml
   and structures/theobromine.yaml, calculated shapes; each molecule is turned as a whole. */
chbFigure("caffeine-models", (function () {
  var S = chbSpace, W = 420, H = 230, SCALE = 25;
  var CAFFEINE = { atoms: [["C", 2.083, 2.442, 0.0], ["N", 1.573, 1.094, 0.0], ["C", 2.32, -0.054, 0.0], ["N", 1.559, -1.129, 0.0],
      ["C", 0.286, -0.644, 0.0], ["C", 0.26, 0.718, 0.0], ["C", -0.943, 1.474, 0.0], ["O", -0.955, 2.701,
      0.0], ["N", -2.087, 0.671, 0.0], ["C", -3.381, 1.325, 0.0], ["C", -2.102, -0.74, 0.0], ["O", -3.167,
      -1.363, 0.0], ["N", -0.867, -1.39, 0.0], ["C", -0.795, -2.84, 0.0], ["H", 1.726, 2.949, -0.9], ["H",
      3.176, 2.418, 0.0], ["H", 1.726, 2.949, 0.9], ["H", 3.403, -0.051, 0.0], ["H", -3.938, 1.009, -0.888],
      ["H", -3.938, 1.009, 0.888], ["H", -3.302, 2.415, 0.0], ["H", -1.788, -3.298, 0.0], ["H", -0.258,
      -3.172, -0.894], ["H", -0.258, -3.172, 0.894]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 5, 2], [5, 1, 1], [5, 6, 1], [6, 7, 2], [6, 8, 1], [8, 9,
      1], [8, 10, 1], [10, 11, 2], [10, 12, 1], [12, 4, 1], [12, 13, 1], [0, 14, 1], [0, 15, 1], [0, 16, 1],
      [2, 17, 1], [9, 18, 1], [9, 19, 1], [9, 20, 1], [13, 21, 1], [13, 22, 1], [13, 23, 1]] };
  var THEOBROMINE = { atoms: [["C", 2.077, 2.445, 0.0], ["N", 1.57, 1.097, 0.0], ["C", 2.317, -0.051, 0.0], ["N", 1.556, -1.129, 0.0],
      ["C", 0.284, -0.645, 0.0], ["C", 0.259, 0.72, 0.0], ["C", -0.949, 1.467, 0.0], ["O", -1.02, 2.69,
      0.0], ["N", -2.063, 0.658, 0.0], ["C", -2.097, -0.726, 0.0], ["O", -3.191, -1.291, 0.0], ["N", -0.876,
      -1.391, 0.0], ["C", -0.819, -2.84, 0.0], ["H", 1.718, 2.952, -0.899], ["H", 3.17, 2.424, 0.0], ["H",
      1.718, 2.952, 0.899], ["H", 3.4, -0.048, 0.0], ["H", -2.959, 1.12, 0.0], ["H", -0.285, -3.177,
      -0.894], ["H", -0.285, -3.177, 0.894], ["H", -1.819, -3.282, 0.0]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 5, 2], [5, 1, 1], [5, 6, 1], [6, 7, 2], [6, 8, 1], [8, 9,
      1], [9, 10, 2], [9, 11, 1], [11, 4, 1], [11, 12, 1], [0, 13, 1], [0, 14, 1], [0, 15, 1], [2, 16, 1],
      [8, 17, 1], [12, 18, 1], [12, 19, 1], [12, 20, 1]] };
  var NEW = { 1: [9, 18, 19, 20], 2: [17] };                  // what sits on the nitrogen at place 1
  var MASS = { C: 12.011, H: 1.008, N: 14.007, O: 15.999 };     // g/mol

  function pick(v) { return v.pick === 1 ? CAFFEINE : THEOBROMINE; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = pick(v).atoms;
      return {
        n: a.length,
        g: a.reduce(function (s, b) { return s + MASS[b[0]]; }, 0),
        out: a.filter(function (b) { return Math.abs(b[3]) > 0.5; }).length,
        say: v.pick === 1 ? "caffeine" : "theobromine",
      };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE };
      var patch = NEW[v.pick].map(function (i) {
        var a = pick(v).atoms[i], p = S.place([a[1], a[2], a[3]], o);
        return '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(SCALE * (a[0] === "H" ? 0.55 : 0.75)) + '" fill="#F5C518"/>';
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><g opacity="0.4">' + patch.join("") + "</g>" + S.paint(S.molecule(pick(v), o, t.f2));
    },
  };
})());
