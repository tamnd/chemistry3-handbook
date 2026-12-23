/* S14, chapter 9: two neighbours of pentane, or of 2,2-dimethylpropane, to turn and to tilt. The places in angstroms are those of
   figs/S14/_s14_09_pairs.py: the closest pairs that a search with a simple curve of energy found. A line joins two hydrogen atoms
   of different molecules that are closer than 340 pm. The still picture is figs/S14/s14-09-turn-the-pentanes.py. */
chbFigure("turn-the-pentanes", (function () {
  var S = chbSpace, W = 420, H = 320, CLOSE = 3.4, SYMBOLS = "CCCCCHHHHHHHHHHHH";
  var PAIRS = [
    { // pentane
      bonds: [[0, 1], [1, 2], [2, 3], [3, 4], [0, 5], [0, 6], [0, 7], [1, 8], [1, 9], [2, 10], [2, 11], [3, 12], [3, 13], [4, 14], [4, 15], [4, 16]],
      one: [[-2.52, -1.98, 0.3], [-1.26, -1.9, -0.55], [-0, -2, 0.31], [1.26, -1.92, -0.55], [2.52, -2.02, 0.3], [-2.57, -2.93, 0.84],
        [-3.41, -1.91, -0.33], [-2.55, -1.17, 1.03], [-1.26, -0.95, -1.1], [-1.27, -2.71, -1.29], [-0.01, -2.95, 0.86], [0.01, -1.19, 1.05],
        [1.26, -2.73, -1.29], [1.28, -0.97, -1.1], [3.41, -1.96, -0.33], [2.55, -2.97, 0.84], [2.57, -1.21, 1.03]],
      two: [[-2.51, 2.01, -0.34], [-1.27, 1.93, 0.53], [0, 2, -0.31], [1.25, 1.91, 0.57], [2.52, 1.98, -0.26], [-2.54, 2.95, -0.9],
        [-3.41, 1.96, 0.28], [-2.55, 1.19, -1.06], [-1.29, 0.99, 1.1], [-1.28, 2.75, 1.26], [0.02, 2.93, -0.88], [0.01, 1.18, -1.04],
        [1.25, 2.73, 1.3], [1.24, 0.97, 1.14], [3.4, 1.91, 0.39], [2.58, 2.92, -0.82], [2.57, 1.15, -0.98]] },
    { // 2,2-dimethylpropane
      bonds: [[0, 1], [1, 2], [1, 3], [1, 4], [0, 5], [0, 6], [0, 7], [2, 8], [2, 9], [2, 10], [3, 11], [3, 12], [3, 13], [4, 14], [4, 15], [4, 16]],
      one: [[-1.31, -1.82, 0.2], [0, -2.61, 0], [-0.32, -4.02, -0.49], [0.88, -1.89, -1.04], [0.75, -2.69, 1.34], [-1.11, -0.8, 0.55],
        [-1.95, -2.31, 0.93], [-1.87, -1.75, -0.74], [0.59, -4.61, -0.64], [-0.95, -4.56, 0.23], [-0.86, -4, -1.45], [1.82, -2.43, -1.2],
        [0.36, -1.82, -2], [1.12, -0.87, -0.71], [1.69, -3.24, 1.23], [1, -1.69, 1.71], [0.15, -3.2, 2.1]],
      two: [[-1.33, 2.7, 0.76], [0, 2.61, -0], [0.55, 4.02, -0.26], [1.01, 1.81, 0.84], [-0.22, 1.89, -1.34], [-1.75, 1.71, 0.95],
        [-2.08, 3.27, 0.18], [-1.2, 3.21, 1.72], [1.5, 3.98, -0.8], [-0.15, 4.61, -0.86], [0.72, 4.55, 0.68], [1.97, 1.72, 0.33],
        [1.19, 2.3, 1.81], [0.65, 0.8, 1.04], [0.71, 1.81, -1.91], [-0.62, 0.88, -1.19], [-0.94, 2.44, -1.96]] }
  ];

  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function middle(t) {
    return [0, 1, 2].map(function (k) { return t.reduce(function (s, p) { return s + p[k]; }, 0) / t.length; });
  }
  function molecule(t, b) {
    return {
      atoms: t.map(function (p, i) { return [SYMBOLS[i], p[0], p[1], p[2]]; }),
      bonds: b.map(function (x) { return [x[0], x[1], 1]; }),
    };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var pair = PAIRS[v.kind], lines = [];
      pair.one.forEach(function (p, i) {
        pair.two.forEach(function (q, j) {
          if (SYMBOLS[i] === "H" && SYMBOLS[j] === "H" && far(p, q) < CLOSE) lines.push([p, q]);
        });
      });
      return { lines: lines.length, apart: 100 * far(middle(pair.one), middle(pair.two)), pair: pair, close: lines, say: v.kind ? "cross" : "chain" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 27 };
      var parts = S.molecule(molecule(m.pair.one, m.pair.bonds), o, t.f2).concat(S.molecule(molecule(m.pair.two, m.pair.bonds), o, t.f2));
      m.close.forEach(function (w) {
        var a = S.place(w[0], o), b = S.place(w[1], o);
        parts.push({ z: (a.z + b.z) / 2, svg: '<path class="path" d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(b.x) + " " + t.f2(b.y) + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
