/* A2, chapter 13: aquatolide with the structure of 2012, to turn; see figure.yaml. The places are the ones of SPACE in
   figs/A2/_a2_13.py, in angstroms: the corners 2 and 10 of the square lie on x. */
chbFigure("aquatolide-in-space", (function () {
  var S = chbSpace, W = 420, H = 310, TEAL = "#0F6868";
  var CAGE = { atoms: [["C", -1.776, -3.399, 2.138],
    ["C", -1.187, -2.72, 0.937],
    ["C", -1.7, -2.844, -0.302],
    ["C", -1.212, -2.322, -1.63],
    ["C", 0.115, -1.57, -1.654],
    ["C", -0.02, -0.149, -1.107],
    ["C", -0.361, 0.919, -2.229],
    ["O", -0.259, 0.856, -3.443],
    ["O", -0.862, 2.019, -1.579],
    ["C", -0.68, 1.779, -0.179],
    ["C", -1, 0.275, 0.042],
    ["C", -0.01, -0.401, 1.022],
    ["C", 0.045, -1.93, 1.231],
    ["O", 1.029, -2.522, 1.682],
    ["C", 1.03, 0.275, 0.042],
    ["C", 0.832, 1.8, 0.179],
    ["C", 1.765, 2.553, -0.778],
    ["C", 1.097, 2.314, 1.599],
    ["H", -2.044, -0.03, -0.002],
    ["H", 2.041, -0.132, 0.014]],
    bonds: [[10, 5, 1], [5, 14, 1], [14, 11, 1], [11, 10, 1], [9, 10, 1], [9, 15, 1], [14, 15, 1], [15, 16, 1], [15, 17, 1], [5, 6, 1], [6, 7, 2], [6, 8, 1], [8,
      9, 1], [5, 4, 1], [4, 3, 1], [3, 2, 1], [2, 1, 2], [1, 0, 1], [1, 12, 1], [12, 13, 2], [12, 11, 1], [10, 18, 1], [14, 19, 1]] };
  var SQUARE = [[10, "2"], [5, "3"], [14, "10"], [11, "9"]], BRIDGE = [[9, "1"], [15, "11"]];
  var STICK = 'stroke="' + TEAL + '" style="stroke:color-mix(in srgb, ' + TEAL + ' 82%, var(--ink, #1a1a1a))"';

  function at(i) { return CAGE.atoms[i].slice(1); }
  function angle(v) { return Math.acos(Math.min(1, Math.abs(S.view([1, 0, 0], v.turn, v.tilt)[2]))) * 180 / Math.PI; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = angle(v);
      return { angle: a, say: v.tilt >= 60 ? "above" : v.tilt <= -60 ? "below" : a <= 25 ? "front" : a >= 65 ? "side" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2 - 4, cy: 146, scale: 31 }, parts = S.molecule(CAGE, o, t.f2);
      SQUARE.forEach(function (c, k) {
        var a = at(c[0]), b = at(SQUARE[(k + 1) % 4][0]), d = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
        var ends = [0.36 / d, 1 - 0.36 / d].map(function (s) { return S.place([0, 1, 2].map(function (j) { return a[j] + s * (b[j] - a[j]); }), o); });
        parts.push({ z: (ends[0].z + ends[1].z) / 2 + 0.01, svg: '<line stroke-width="6" ' + STICK + ' x1="' + t.f2(ends[0].x) + '" y1="' + t.f2(ends[0].y) + '" x2="' +
          t.f2(ends[1].x) + '" y2="' + t.f2(ends[1].y) + '"/>' });
      });
      function number(c, ground, letter) {
        var p = S.place(at(c[0]), o), r = 0.36 * o.scale * p.f;
        parts.push({ z: p.z + 0.02, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="' + ground + '" stroke="' + TEAL + '" stroke-width="1.5"/>' +
          '<text x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 0.36 * r) + '" font-size="' + t.f2(1.05 * r) + '" fill="' + letter + '" text-anchor="middle">' + c[1] + "</text>" });
      }
      SQUARE.forEach(function (c) { number(c, "#CFE1E1", "#1F2328"); });
      BRIDGE.forEach(function (c) { number(c, "#43474D", "#FFFFFF"); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
