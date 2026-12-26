/* E1, chapter 4: avobenzone that turns; see figure.yaml. The places are those of structures/avobenzone-enol.yaml, a calculated shape. */
chbFigure("filter-turn", (function () {
  var S = chbSpace, W = 420, H = 236, SCALE = 21;
  var MOL = { atoms: [["O", -0.54, 2.789, 0.089], ["C", -0.524, 1.412, -0.022], ["C", -1.861, 0.787, -0.03], ["C", -2.862, 1.268, 0.819], ["C", -4.141,
      0.694, 0.833], ["C", -4.467, -0.379, -0.009], ["C", -3.458, -0.846, -0.872], ["C", -2.18, -0.272, -0.886], ["C", -5.861, -1.032,
      -0.024], ["C", -6.85, -0.414, 0.99], ["C", -6.489, -0.882, -1.426], ["C", -5.735, -2.532, 0.319], ["C", 0.605, 0.683, -0.081],
      ["C", 1.943, 1.33, -0.057], ["O", 2.054, 2.552, -0.129], ["C", 3.151, 0.468, 0.026], ["C", 3.148, -0.778, 0.661], ["C", 4.321,
      -1.537, 0.708], ["C", 5.506, -1.065, 0.137], ["O", 6.573, -1.911, 0.257], ["C", 7.809, -1.47, -0.291], ["C", 5.514, 0.185,
      -0.481], ["C", 4.342, 0.95, -0.532], ["H", 0.389, 3.105, 0.028], ["H", -2.653, 2.105, 1.484], ["H", -4.867, 1.12, 1.52], ["H",
      -3.655, -1.665, -1.56], ["H", -1.447, -0.657, -1.59], ["H", -7.825, -0.915, 0.946], ["H", -7.026, 0.648, 0.787], ["H", -6.485,
      -0.509, 2.019], ["H", -7.498, -1.31, -1.454], ["H", -5.903, -1.391, -2.199], ["H", -6.566, 0.174, -1.713], ["H", -5.136, -3.078,
      -0.419], ["H", -5.262, -2.675, 1.298], ["H", -6.719, -3.014, 0.35], ["H", 0.564, -0.396, -0.153], ["H", 2.259, -1.17, 1.147],
      ["H", 4.316, -2.506, 1.205], ["H", 8.157, -0.557, 0.204], ["H", 7.732, -1.328, -1.374], ["H", 8.553, -2.251, -0.11], ["H", 6.411,
      0.598, -0.93], ["H", 4.365, 1.927, -1.012]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 5, 2], [5, 6, 1], [6, 7, 2], [7, 2, 1], [5, 8, 1], [8, 9, 1], [8, 10, 1], [8, 11, 1],
      [1, 12, 2], [12, 13, 1], [13, 14, 2], [13, 15, 1], [15, 16, 2], [16, 17, 1], [17, 18, 2], [18, 19, 1], [19, 20, 1], [18, 21, 1],
      [21, 22, 2], [22, 15, 1], [0, 23, 1], [3, 24, 1], [4, 25, 1], [6, 26, 1], [7, 27, 1], [9, 28, 1], [9, 29, 1], [9, 30, 1], [10, 31,
      1], [10, 32, 1], [10, 33, 1], [11, 34, 1], [11, 35, 1], [11, 36, 1], [12, 37, 1], [16, 38, 1], [17, 39, 1], [20, 40, 1], [20, 41,
      1], [20, 42, 1], [21, 43, 1], [22, 44, 1]] };
  var MASS = { C: 12.011, H: 1.008, O: 15.999 };                // g/mol
  var ROW = MOL.atoms.map(function (a, i) { return i; }).filter(function (i) {
    return MOL.bonds.some(function (b) { return b[2] > 1 && (b[0] === i || b[1] === i); });
  });

  // Moves the picture, and makes it smaller when that is not enough, so that every ball stays inside. pts has [x, y, z, radius]; box has the left, right, upper and lower border.
  function fit(pts, o, box) {
    var q = pts.map(function (a) { var p = S.place(a, o), r = o.scale * p.f * a[3]; return [p.x - o.cx - r, p.y - o.cy - r, p.x - o.cx + r, p.y - o.cy + r]; });
    function end(k) { return (k < 2 ? Math.min : Math.max).apply(null, q.map(function (b) { return b[k]; })); }
    var s = Math.min(1, (box[1] - box[0]) / (end(2) - end(0)), (box[3] - box[2]) / (end(3) - end(1)));
    o.scale *= s;
    o.cx = Math.min(Math.max(o.cx, box[0] - s * end(0)), box[1] - s * end(2));
    o.cy = Math.min(Math.max(o.cy, box[2] - s * end(1)), box[3] - s * end(3));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var t = Math.abs(v.tilt);
      return { n: MOL.atoms.length, lit: ROW.length, g: MOL.atoms.reduce(function (s, a) { return s + MASS[a[0]]; }, 0),
        say: t <= 20 && Math.abs(v.turn) <= 40 ? "front" : t >= 75 ? "edge" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2 - 14, cy: 126, scale: SCALE }, patch = "";
      fit(MOL.atoms.map(function (a) { return a.slice(1).concat(0.36); }), o, [2, W - 2, 2, H - 2]);
      if (v.row) patch = ROW.map(function (i) {
        var a = MOL.atoms[i], p = S.place([a[1], a[2], a[3]], o);
        return '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(o.scale * 0.8) + '" fill="#F5C518"/>';
      }).join("");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><g opacity="0.4">' + patch + "</g>" + S.paint(S.molecule(MOL, o, t.f2));
    },
  };
})());
