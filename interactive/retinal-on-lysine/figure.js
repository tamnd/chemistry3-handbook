/* O2, chapter 3: retinal on lysine 296 with the end of glutamate 113, from the crystal 1U19 of rhodopsin (PDB, CC0 1.0). The places are those
   of POCKET in figs/O2/_o2_03.py. Along the line to the eye the depth is halved, so that the near end does not grow too large. */
chbFigure("retinal-on-lysine", (function () {
  var S = chbSpace, W = 440, H = 320, MID = [3.225, -2.0955, -0.433];
  var ATOMS = [["C", -1.866, -1.797, -1.897], ["C", -2.779, -1.228, -0.835], ["C", -2.691, 0.022, -0.153], ["C", -3.888, 0.48, 0.798],
    ["C", -4.942, -0.621, 1.07], ["C", -5.189, -1.581, -0.052], ["C", -3.911, -2.216, -0.567], ["C", -4.678, 1.676, 0.204],
    ["C", -3.393, 0.894, 2.224], ["C", -1.475, 0.904, -0.282], ["C", -0.158, 0.613, -0.494], ["C", 1.033, 1.474, -0.518], ["C",
    2.233, 0.815, -0.583], ["C", 3.548, 1.439, -0.536], ["C", 4.719, 0.696, -0.468], ["C", 5.072, -0.53, 0.3], ["C", 6.379,
    -0.862, 0.191], ["C", 7.086, -1.859, 0.929], ["C", 4.077, -1.301, 1.138], ["C", 0.823, 2.982, -0.468], ["N", 8.268, -2.255,
    0.476], ["C", 9.19, -3.369, 0.786], ["C", 8.825, -4.848, 0.764], ["C", 7.388, -5.285, 0.552], ["C", 7.332, -6.763, 0.241],
    ["C", 5.899, -7.173, 0.117], ["C", 11.141, 2.191, -3.09], ["C", 11.639, 1.072, -2.208], ["C", 10.516, 0.234, -1.657], ["O",
    9.563, 0.836, -1.117], ["O", 10.583, -1.016, -1.76]];
  var BONDS = [[0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [3, 7, 1], [3, 8, 1], [2, 9, 1], [9, 10, 2],
    [10, 11, 1], [11, 12, 2], [12, 13, 1], [13, 14, 2], [14, 15, 1], [15, 16, 2], [16, 17, 1], [15, 18, 1], [11, 19, 1], [17,
    20, 2], [20, 21, 1], [21, 22, 1], [22, 23, 1], [23, 24, 1], [24, 25, 1], [26, 27, 1], [27, 28, 1], [28, 29, 2], [28, 30, 1]];
  var PAIRS = [[17, 20, "bond"], [20, 30, "salt"], [2, 17, "chain"]];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = PAIRS[v.pick - 1], a = ATOMS[k[0]], b = ATOMS[k[1]];
      return { length: Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]), say: k[2] };
    },
    draw: function (v, m, t) {
      var flat = { turn: 0, tilt: 0, cx: W / 2, cy: 188, scale: 18.1 };
      var atoms = ATOMS.map(function (a) {
        var q = S.view([a[1] - MID[0], a[2] - MID[1], a[3] - MID[2]], v.turn, v.tilt);
        return [a[0], q[0], q[1], q[2] / 2];
      });
      var at = atoms.map(function (a) { return S.place([a[1], a[2], a[3]], flat); });
      function line(i, j, style) {
        return '<line x1="' + t.f2(at[i].x) + '" y1="' + t.f2(at[i].y) + '" x2="' + t.f2(at[j].x) + '" y2="' + t.f2(at[j].y) + '" style="' + style + '"/>';
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k = PAIRS[v.pick - 1];
      out += line(17, 20, "stroke:#1D4ED8;stroke-opacity:0.35;stroke-width:17;stroke-linecap:butt");
      out += line(20, 30, "stroke:var(--ink, #1a1a1a);stroke-width:1.4;stroke-dasharray:5 4");
      out += S.paint(S.molecule({ atoms: atoms, bonds: BONDS }, flat, t.f2));
      out += line(k[0], k[1], "stroke:#B45309;stroke-width:2.6;stroke-dasharray:7 3");
      [[k[0]], [k[1]]].forEach(function (i) {
        out += '<circle cx="' + t.f2(at[i[0]].x) + '" cy="' + t.f2(at[i[0]].y) + '" r="10" style="fill:none;stroke:#B45309;stroke-width:2"/>';
      });
      [[13, "retinal", -18], [24, "lysine 296", 29], [26, "glutamate 113", -16]].forEach(function (n) {
        var x = Math.max(46, Math.min(W - 48, at[n[0]].x));
        var y = Math.max(12, Math.min(H - 6, at[n[0]].y + n[2]));
        out += '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + n[1] + "</text>";
      });
      return out;
    },
  };
})());
