/* I2, chapter 13: gadolinium with its nine neighbours, to turn. The places are measured (Crystallography Open Database, entry 7049067) and turned so that the water
   stands on top; without hydrogen atoms. The numbers come from figs/I2/_i2_13.py. In space y is the way up, lengths in angstroms. */
chbFigure("nine-neighbours-turn", (function () {
  var S = chbSpace, W = 440, H = 300, WATER = "#0E7490", O = "#C2410C", N = "#1D4ED8";
  var PALE = { "#0E7490": "#BCD9E0", "#C2410C": "#F3D0C3", "#1D4ED8": "#C6D2F5", "#64748B": "#94A3B8", "#475569": "#CBD5E1" };
  /* first the water, then the four oxygens and the four nitrogens at the metal, then the rest of the ligand */
  var ATOMS = [["O", 0.0, 2.4551, -0.0], ["O", -0.0995, 0.6329, 2.2815], ["O", -2.272, 0.6751, -0.1212], ["O", 0.1109, 0.8432, -2.2194], ["O", 2.2451, 0.7003, 0.2425], ["N", 1.2444, -1.7113, 1.6509],
    ["N", 1.7226, -1.5463, -1.2816], ["N", -1.1997, -1.5494, -1.7994], ["N", -1.6856, -1.6854, 1.1469], ["C", 0.7752, 0.2728, 3.1249], ["C", 3.2238, 0.2488, -0.4137], ["C", -3.1927, 0.2622, 0.6493],
    ["C", -0.6125, 0.4549, -3.1923], ["C", -1.6344, -0.6341, -2.8891], ["C", 2.9155, -0.7048, -1.5655], ["C", 1.6794, -0.9108, 2.8041], ["C", -2.8811, -0.9094, 1.5651], ["C", -2.0779, -2.76, 0.1822],
    ["C", 1.1479, -2.0465, -2.5584], ["C", -1.0871, -2.3118, 2.3543], ["C", -2.3774, -2.2277, -1.2121], ["C", 2.1296, -2.7144, -0.4524], ["C", -0.2696, -2.5676, -2.3657], ["C", 2.4307, -2.3394, 0.9853],
    ["C", 0.3276, -2.8042, 2.096], ["O", 0.9765, 0.8655, 4.2095], ["O", -4.3224, 0.7942, 0.7384], ["O", 4.4293, 0.5379, -0.1967]];
  var BONDS = [[4, 10], [1, 9], [2, 11], [3, 12], [8, 16], [8, 17], [8, 19], [6, 14], [6, 18], [6, 21], [7, 13], [7, 20], [7, 22], [5, 15], [5, 23], [5, 24], [9, 15], [9, 25], [10, 14], [10, 27], [11, 16], [11, 26], [12, 13], [17, 20], [18, 22], [19, 24], [21, 23]];
  function wide(i) { return (ATOMS[i][0] === "C" ? 3.5 : 10) / 26; }
  function size(p) { return Math.hypot(p[1], p[2], p[3]); }
  function hue(i) { return i === 0 ? WATER : ATOMS[i][0] === "O" ? O : ATOMS[i][0] === "N" ? N : "#64748B"; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = ATOMS[v.at - 1], w = ATOMS[0], c = (p[1] * w[1] + p[2] * w[2] + p[3] * w[3]) / size(p) / size(w);
      return { far: 100 * size(p), angle: Math.acos(Math.max(-1, Math.min(1, c))) * 180 / Math.PI, say: v.at === 1 ? "water" : v.at < 6 ? "arm" : "ring" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 160, scale: 26 }, all = [], at = ATOMS.map(function (a) { return S.place([a[1], a[2], a[3]], o); }), mid = S.place([0, 0, 0], o);
      function line(p, r, q, s, stroke, w) {                                /* from the edge of one ball to the edge of the other, r and s are their sizes */
        var d = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        function on(u) { return S.place([p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1]), p[2] + u * (q[2] - p[2])], o); }
        var a = on(r / d), b = on(1 - s / d);
        all.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + stroke + '" stroke-width="' + w + '" stroke-linecap="round"/>' });
      }
      function ball(a, r, color, word, strong) {
        all.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * a.f) + '" fill="' + (strong ? color : PALE[color]) + '" stroke="' + color + '" stroke-width="1.4"/>' +
          (word ? '<text x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 4) + '" text-anchor="middle" font-size="12" fill="' + (strong ? "#FFFFFF" : "#1F2328") + '">' + word + "</text>" : "") });
      }
      BONDS.forEach(function (b) { line(ATOMS[b[0]].slice(1), wide(b[0]), ATOMS[b[1]].slice(1), wide(b[1]), "#8593A6", 3); });
      at.forEach(function (a, i) {
        if (i < 9) line([0, 0, 0], 16 / 26, ATOMS[i].slice(1), wide(i), i === v.at - 1 ? hue(i) : "currentColor", i === v.at - 1 ? 3.4 : 1.2);
        ball(a, ATOMS[i][0] === "C" ? 3.5 : 10, hue(i), ATOMS[i][0] === "C" ? "" : ATOMS[i][0], i === v.at - 1);
      });
      ball(mid, 16, "#475569", "Gd", false);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all) + '<text class="num" x="12" y="20" fill="' + hue(v.at - 1) + '">Gd-' + ATOMS[v.at - 1][0] + " " + t.num(m.far, 1) + " pm</text>";
    },
  };
})());
