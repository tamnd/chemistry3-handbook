/* E1, chapter 1: the stearate ion of soap, which turns. The places are those of structures/octadecanoate.yaml, a calculated
   shape with a stretched chain. The still picture is figs/E1/e1-01-soap-turn.py. */
chbFigure("soap-turn", (function () {
  var S = chbSpace, W = 420, H = 210, SCALE = 15;
  var SOAP = { atoms: [["C", -10.832, 0.343, 0], ["C", -9.569, -0.503, 0], ["C", -8.312, 0.368, 0], ["C", -7.043, -0.487, 0], ["C",
      -5.786, 0.383, 0], ["C", -4.517, -0.471, 0], ["C", -3.26, 0.399, 0], ["C", -1.991, -0.456, 0], ["C", -0.734,
      0.415, 0], ["C", 0.535, -0.44, 0], ["C", 1.793, 0.431, 0], ["C", 3.061, -0.424, 0], ["C", 4.319, 0.447, 0],
      ["C", 5.587, -0.408, 0], ["C", 6.845, 0.463, 0], ["C", 8.113, -0.392, 0], ["C", 9.369, 0.474, 0], ["C", 10.694,
      -0.295, 0], ["O", 11.718, 0.446, 0], ["O", 10.617, -1.554, 0], ["H", -10.877, 0.983, 0.887], ["H", -10.877,
      0.983, -0.887], ["H", -11.718, -0.299, 0], ["H", -9.572, -1.153, 0.882], ["H", -9.572, -1.153, -0.882], ["H",
      -8.316, 1.019, 0.882], ["H", -8.316, 1.019, -0.882], ["H", -7.039, -1.138, 0.883], ["H", -7.039, -1.138,
      -0.883], ["H", -5.79, 1.035, -0.883], ["H", -5.79, 1.035, 0.883], ["H", -4.513, -1.123, 0.883], ["H", -4.513,
      -1.123, -0.883], ["H", -3.264, 1.051, 0.883], ["H", -3.264, 1.051, -0.883], ["H", -1.987, -1.107, 0.883], ["H",
      -1.987, -1.107, -0.883], ["H", -0.738, 1.066, -0.883], ["H", -0.738, 1.066, 0.883], ["H", 0.539, -1.091, 0.883],
      ["H", 0.539, -1.091, -0.883], ["H", 1.788, 1.082, 0.883], ["H", 1.788, 1.082, -0.883], ["H", 3.065, -1.075,
      0.883], ["H", 3.065, -1.075, -0.883], ["H", 4.314, 1.098, 0.883], ["H", 4.314, 1.098, -0.883], ["H", 5.591,
      -1.059, 0.883], ["H", 5.591, -1.059, -0.883], ["H", 6.84, 1.114, -0.883], ["H", 6.84, 1.114, 0.883], ["H",
      8.114, -1.046, -0.881], ["H", 8.114, -1.046, 0.881], ["H", 9.364, 1.125, -0.884], ["H", 9.364, 1.125, 0.884]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1], [9, 10, 1],
      [10, 11, 1], [11, 12, 1], [12, 13, 1], [13, 14, 1], [14, 15, 1], [15, 16, 1], [16, 17, 1], [17, 18, 2], [17, 19,
      1], [0, 20, 1], [0, 21, 1], [0, 22, 1], [1, 23, 1], [1, 24, 1], [2, 25, 1], [2, 26, 1], [3, 27, 1], [3, 28, 1],
      [4, 29, 1], [4, 30, 1], [5, 31, 1], [5, 32, 1], [6, 33, 1], [6, 34, 1], [7, 35, 1], [7, 36, 1], [8, 37, 1], [8,
      38, 1], [9, 39, 1], [9, 40, 1], [10, 41, 1], [10, 42, 1], [11, 43, 1], [11, 44, 1], [12, 45, 1], [12, 46, 1],
      [13, 47, 1], [13, 48, 1], [14, 49, 1], [14, 50, 1], [15, 51, 1], [15, 52, 1], [16, 53, 1], [16, 54, 1]] };
  var HEAD = [17, 18, 19];                                      // the carbon and the two oxygen atoms with the charge
  var BALL = { H: ["#FFFFFF", 0.25], C: ["#43474D", 0.36], O: ["#C30503", 0.36] };       // colour, and radius in angstrom

  // The ion is 22 angstrom long, too long for the near eye of S.molecule: seen from far away here, without perspective.
  function at(i, o) { return S.place(SOAP.atoms[i].slice(1), o, true); }

  function pieces(o, f2) {
    var out = [];
    SOAP.bonds.forEach(function (b) {
      var p = at(b[0], o), q = at(b[1], o), dx = q.x - p.x, dy = q.y - p.y, n = Math.hypot(dx, dy) || 1, k, s;
      for (k = 0; k < b[2]; k++) {
        s = (2 * k - b[2] + 1) * 0.12 * o.scale / n;
        out.push({ z: (p.z + q.z) / 2, svg: '<line class="stick" x1="' + f2(p.x - s * dy) + '" y1="' + f2(p.y + s * dx) +
          '" x2="' + f2(q.x - s * dy) + '" y2="' + f2(q.y + s * dx) + '"/>' });
      }
    });
    SOAP.atoms.forEach(function (a, i) {
      var p = at(i, o);
      out.push({ z: p.z, svg: '<circle class="atom" cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="' +
        f2(BALL[a[0]][1] * o.scale) + '" fill="' + BALL[a[0]][0] + '"/>' });
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var count = SOAP.atoms.reduce(function (n, a) { n[a[0]] += 1; return n; }, { C: 0, H: 0, O: 0 });
      var x = S.place([1, 0, 0], { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 }, true), across = Math.hypot(x.x, x.y);
      return { c: count.C, h: count.H, o: count.O, say: across > 0.5 ? "side" : "end" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 100, scale: SCALE }, vi = t.lang === "vi";
      var patch = HEAD.map(function (i) {
        var p = at(i, o);
        return '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(SCALE * 1.05) + '" fill="#1D4ED8"/>';
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><g opacity="0.25">' + patch.join("") + "</g>" + S.paint(pieces(o, t.f2)) +
        '<circle cx="16" cy="196" r="6" fill="#1D4ED8" fill-opacity="0.35"/><text class="lab" x="27" y="200">' + (vi ? "đầu, mang điện tích âm" : "the head, with the minus") + "</text>";
    },
  };
})());
