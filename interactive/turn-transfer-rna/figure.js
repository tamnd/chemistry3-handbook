/* B3, chapter 8: the transfer RNA of the entry 1EHZ as a band through its phosphorus atoms, from data/B3/transfer-rna/extract/path.csv, turned in its plane so that
   the word is below. The places are rounded to one angstrom. WORD has the middles of the rings of the units 34 to 36, LOAD the oxygen that holds the amino acid.
   The still twin is figs/B3/b3-08-turn-transfer-rna.py. */
chbFigure("turn-transfer-rna", (function () {
  var S = chbSpace, W = 440, H = 400, HOT = "#BE123C", FOOD = "#B45309";
  var P = [
    [16, 21, 6], [14, 24, 3], [11, 24, -3], [9, 20, -7], [7, 15, -9], [6, 9, -8], [4, 5, -4], [3, 2, 2], [0, -2, 3], [0, -6, 8], [6, -5, 6],
    [9, -4, 2], [9, -2, -4], [4, 0, -8], [-1, 1, -11], [-5, 4, -12], [-11, 4, -13], [-12, 11, -11], [-15, 6, -8], [-17, 2, -3], [-16, -1, 0],
    [-12, -6, -2], [-7, -10, -4], [-3, -14, -6], [1, -17, -5], [4, -19, -1], [5, -20, 5], [1, -22, 9], [-3, -26, 9], [-7, -29, 7], [-10, -32, 2],
    [-9, -36, -2], [-5, -39, -4], [-1, -43, -2], [-1, -40, 3], [2, -35, 5], [4, -30, 2], [5, -27, -3], [3, -24, -7], [-1, -23, -10], [-7, -22, -8],
    [-11, -20, -5], [-13, -17, 0], [-13, -14, 5], [-10, -11, 9], [-7, -6, 10], [-4, -1, 10], [-7, 4, 7], [-1, 6, 2], [-3, 8, 7], [-6, 11, 10],
    [-9, 16, 11], [-13, 20, 9], [-15, 22, 4], [-18, 22, -1], [-22, 19, -2], [-21, 15, 1], [-16, 11, 2], [-11, 7, 1], [-8, 11, -1], [-5, 13, -7],
    [-4, 18, -6], [-2, 23, -4], [1, 24, 1], [4, 23, 5], [8, 19, 8], [11, 14, 9], [14, 10, 7], [17, 7, 3], [20, 8, -2], [23, 11, -6], [25, 16, -8],
    [27, 22, -6], [28, 25, -2], [31, 26, 3], [34, 24, 5]];
  var WORD = [[6, -42, 0], [6, -39, 0], [6, -36, -3]], LOAD = [33, 26, 11];
  function ink(n) {                                          // the four arms, as on paper
    return n < 8 || n > 65 ? "#0F6868" : n > 9 && n < 26 ? "#1D4ED8" : n > 26 && n < 44 ? HOT : n > 48 ? FOOD : "#6B7280";
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 }, a = S.place(WORD[1], o, true), b = S.place(LOAD, o, true), far = Math.hypot(a.x - b.x, a.y - b.y) / 10;
      return { seen: far, say: far > 6.8 ? "far" : far > 3 ? "half" : "near" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 172, scale: 3.3 }, all = [], q;
      function at(p) { return S.place(p, o, true); }
      function piece(a, b, colour, wide) {
        var d = 'x1="' + f2(a.x) + '" y1="' + f2(a.y) + '" x2="' + f2(b.x) + '" y2="' + f2(b.y) + '"';
        all.push({ z: (a.z + b.z) / 2, svg: '<line stroke="#FFFFFF" stroke-width="' + (wide + 2.5) + '" ' + d + '/><line stroke-linecap="round" stroke="' + colour + '" stroke-width="' + wide + '" ' + d + "/>" });
      }
      function curve(k) {                                    // four short pieces from unit k to the next one
        var p = [k - 1, k, k + 1, k + 2].map(function (n) { return P[Math.max(0, Math.min(P.length - 1, n))]; }), out = [];
        for (var s = 0; s <= 4; s++) {
          var u = s / 4;
          out.push(at([0, 1, 2].map(function (i) {
            return 0.5 * (2 * p[1][i] + (p[2][i] - p[0][i]) * u + (2 * p[0][i] - 5 * p[1][i] + 4 * p[2][i] - p[3][i]) * u * u + (3 * p[1][i] - p[0][i] - 3 * p[2][i] + p[3][i]) * u * u * u);
          })));
        }
        return out;
      }
      for (var k = 0; k + 1 < P.length; k++) {
        q = curve(k);
        for (var s = 0; s < 4; s++) piece(q[s], q[s + 1], ink(s < 2 ? k + 1 : k + 2), 6);
      }
      WORD.forEach(function (p, i) {
        var a = at(P[33 + i]), b = at(p);
        piece(a, b, HOT, 2.5);
        all.push({ z: b.z + 1, svg: '<circle cx="' + f2(b.x) + '" cy="' + f2(b.y) + '" r="7" fill="' + HOT + '" stroke="#FFFFFF"/>' });
      });
      q = at(LOAD);
      all.push({ z: q.z + 1, svg: '<circle cx="' + f2(q.x) + '" cy="' + f2(q.y) + '" r="12" fill="' + FOOD + '" stroke="#FFFFFF" stroke-width="1.5"/>' });
      var w = at(WORD[1]), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all) +
        '<line class="axis" x1="' + f2(w.x) + '" y1="' + f2(w.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '" stroke-dasharray="5 4"/>';
      [[HOT, vi ? "ba chữ của anticodon" : "the three letters of the anticodon", 368], [FOOD, vi ? "chỗ gắn amino acid" : "the place of the amino acid", 390]].forEach(function (e) {
        out += '<circle cx="20" cy="' + (e[2] - 5) + '" r="7" fill="' + e[0] + '"/><text class="lab" x="34" y="' + e[2] + '">' + e[1] + "</text>";
      });
      return out + '<line class="axis" x1="362" y1="364" x2="' + f2(362 + 20 * o.scale / 2) + '" y2="364"/><text class="lab" x="378" y="384" text-anchor="middle">1 nm</text>';
    },
  };
})());
