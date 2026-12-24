/* O2, chapter 7: the ketone on lysine 229 of aldolase, from the crystal 2QUU (PDB, CC0 1.0). The places are those of
   figs/O2/o2-07-aldolase-turn.py. Along the line to the eye the depth is halved, so that the near end does not grow too large. */
chbFigure("aldolase-turn", (function () {
  var S = chbSpace, W = 440, H = 320, MID = [0.65, 0.5, 0];
  var ATOMS = [["C", -1.292, 0.001, 0.523], ["C", -0.511, 1.301, 0.178], ["C", -1.261, 2.611, -0.081], ["O", -0.349, 3.676, -0.316],
    ["O", -2.611, 0.07, -0.117], ["P", -3.576, -1.247, -0.098], ["O", -4.99, -0.772, -0.193], ["O", -3.199, -2.108, -1.271],
    ["O", -3.335, -1.972, 1.207], ["N", 0.783, 1.312, 0.107], ["C", 1.61, 0.12, 0.332], ["C", 3.089, 0.391, 0.046],
    ["C", 3.923, -0.895, 0.008], ["C", 5.425, -0.611, -0.174], ["C", 6.294, -1.877, -0.151]];
  var BONDS = [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 4, 1], [4, 5, 1], [5, 6, 1], [5, 7, 1], [5, 8, 1], [1, 9, 2], [9, 10, 1], [10, 11, 1],
    [11, 12, 1], [12, 13, 1], [13, 14, 1]];
  var PAIRS = [[1, 9, "double"], [9, 10, "single"], [1, 2, "alpha"]];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = PAIRS[v.pick - 1], a = ATOMS[k[0]], b = ATOMS[k[1]];
      return { length: Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]), say: k[2] };
    },
    draw: function (v, m, t) {
      var flat = { turn: 0, tilt: 0, cx: W / 2, cy: H / 2, scale: 27 }, vi = t.lang === "vi" ? 1 : 0, k = PAIRS[v.pick - 1];
      var atoms = ATOMS.map(function (a) {
        var q = S.view([a[1] - MID[0], a[2] - MID[1], a[3] - MID[2]], v.turn, v.tilt);
        return [a[0], q[0], q[1], q[2] / 2];
      });
      var at = atoms.map(function (a) { return S.place([a[1], a[2], a[3]], flat); });
      function line(i, j, style) {
        return '<line x1="' + t.f2(at[i].x) + '" y1="' + t.f2(at[i].y) + '" x2="' + t.f2(at[j].x) + '" y2="' + t.f2(at[j].y) + '" style="' + style + '"/>';
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += line(1, 9, "stroke:#1D4ED8;stroke-opacity:0.35;stroke-width:22;stroke-linecap:butt");
      out += S.paint(S.molecule({ atoms: atoms, bonds: BONDS }, flat, t.f2));
      out += '<circle cx="' + t.f2(at[2].x) + '" cy="' + t.f2(at[2].y) + '" r="14" style="fill:none;stroke:#B45309;stroke-width:2.4"/>';
      out += line(k[0], k[1], "stroke:#0F6868;stroke-width:3;stroke-dasharray:6 3");
      [[2, ["alpha carbon", "carbon alpha"], 5, -64], [5, ["phosphate", "phosphate"], 50, 0], [12, ["lysine 229", "lysine 229"], 30, 0]].forEach(function (n) {
        var x = Math.max(46, Math.min(W - 46, at[n[0]].x + n[3])), y = Math.max(14, Math.min(H - 6, at[n[0]].y + n[2]));
        out += '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + n[1][vi] + "</text>";
      });
      return out;
    },
  };
})());
