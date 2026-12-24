/* B1, chapter 6: the haem of myoglobin with its two histidines and its guest, from 1MBO (data/B1/haemoglobin-two-shapes), in angstroms with the
   iron at the origin. y goes up from the ring to the side of the guest. The first number of an atom says to what it belongs: 0 haem, 1 the
   histidine below, 2 the second histidine, 3 the guest. The still picture is figs/B1/b1-06-myoglobin-pocket.py. */
chbFigure("pocket-of-the-guest", (function () {
  var S = chbSpace, W = 440, H = 300, RING = "#9F1239", STICK = "#4B5563", IRON = "#C2410C", MARK = "#B45309";
  var BALL = { C: null, N: "#1D4ED8", O: "#C81E1E", Fe: IRON };
  var ATOMS = [
    [0, "C", 3.51, -0.18, -0.42], [0, "C", -0.42, -0.05, -3.39], [0, "C", -3.37, 0.45, 0.43], [0, "C", 0.61, 0.22, 3.29], [0, "C", 2.66, -0.09, -1.57],
    [0, "C", 3.09, -0.32, -2.91], [0, "C", 1.97, -0.31, -3.73], [0, "C", 0.79, -0.06, -2.89], [0, "C", 1.98, -0.61, -5.2], [0, "C", 4.53, -0.64, -3.25],
    [0, "C", 4.84, -2.12, -3.58], [0, "C", 4.44, -3.07, -2.43], [0, "O", 5.23, -3.37, -1.52], [0, "O", 3.54, -3.8, -2.78], [0, "C", -1.53, 0.07, -2.6],
    [0, "C", -2.88, 0.23, -3.14], [0, "C", -3.71, 0.48, -2.04], [0, "C", -2.87, 0.37, -0.86], [0, "C", -3.26, 0.21, -4.65], [0, "C", -5.18, 0.84, -1.99],
    [0, "C", -5.81, 1.55, -3.06], [0, "C", -2.53, 0.46, 1.54], [0, "C", -3.02, 0.77, 2.85], [0, "C", -1.88, 0.83, 3.71], [0, "C", -0.74, 0.41, 2.84],
    [0, "C", -4.51, 0.98, 3.14], [0, "C", -1.79, 1.2, 5.2], [0, "C", -2.92, 1.53, 6.06], [0, "C", 1.71, 0.11, 2.48], [0, "C", 3.03, 0.13, 3.01],
    [0, "C", 3.84, 0.07, 1.97], [0, "C", 2.98, -0.04, 0.82], [0, "C", 3.3, 0.26, 4.47], [0, "C", 5.36, 0.14, 2], [0, "C", 5.76, 1.61, 1.96],
    [0, "C", 7.28, 1.78, 2.07], [0, "O", 7.89, 1.37, 3.05], [0, "O", 7.85, 1.96, 1.03], [0, "N", 1.21, 0.28, -1.57], [0, "N", -1.49, 0.09, -1.17],
    [0, "N", -1.15, 0.28, 1.51], [0, "N", 1.62, 0.09, 1.17], [0, "Fe", 0, 0, 0], [1, "C", -1.15, -5.45, 1.32], [1, "C", -0.62, -4.18, 0.63],
    [1, "N", 0.25, -4.26, -0.48], [1, "C", -0.87, -2.85, 0.96], [1, "C", 0.56, -2.88, -0.81], [1, "N", -0.14, -2.06, 0.11], [2, "C", 4.22, 6.95, -0.89],
    [2, "C", 3.53, 5.62, -0.62], [2, "N", 4.03, 4.47, -1.15], [2, "C", 2.38, 5.37, 0.08], [2, "C", 3.11, 3.46, -0.73], [2, "N", 2.13, 3.98, 0],
    [3, "O", 0.18, 1.8, -0.26], [3, "O", -0.09, 2.5, 0.7]];
  var BONDS = [[0, 4], [0, 31], [1, 7], [1, 14], [2, 17], [2, 21], [3, 24], [3, 28], [4, 5], [4, 38], [5, 6], [5, 9], [6, 7], [6, 8], [7, 38], [9, 10],
    [10, 11], [11, 12], [11, 13], [14, 15], [14, 39], [15, 16], [15, 18], [16, 17], [16, 19], [17, 39], [19, 20], [21, 22], [21, 40], [22, 23], [22, 25], [23, 24],
    [23, 26], [24, 40], [26, 27], [28, 29], [28, 41], [29, 30], [29, 32], [30, 31], [30, 33], [31, 41], [33, 34], [34, 35], [35, 36], [35, 37], [38, 42], [39, 42],
    [40, 42], [41, 42], [42, 48], [42, 55], [43, 44], [44, 45], [44, 46], [45, 47], [46, 48], [47, 48], [49, 50], [50, 51], [50, 52], [51, 53], [52, 54], [53, 54],
    [55, 56]];
  var MARKS = [[42, 48], [42, 55], [55, 56], [56, 54]];
  function far(i, j) { return Math.hypot(ATOMS[i][2] - ATOMS[j][2], ATOMS[i][3] - ATOMS[j][3], ATOMS[i][4] - ATOMS[j][4]); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = MARKS[Math.round(v.mark) - 1];
      return { length: far(k[0], k[1]), say: v.tilt >= 60 ? "above" : ["hold", "seat", "guest", "bridge"][Math.round(v.mark) - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 165, cy: 160, scale: 20 }, f2 = t.f2, vi = t.lang === "vi", k = MARKS[Math.round(v.mark) - 1], all = [];
      var at = ATOMS.map(function (a) { return S.place([a[2], a[3], a[4]], o, true); });
      function stick(i, j, colour, width, more) {
        all.push({ z: (at[i].z + at[j].z) / 2 - 0.02, svg: '<line x1="' + f2(at[i].x) + '" y1="' + f2(at[i].y) + '" x2="' + f2(at[j].x) + '" y2="' + f2(at[j].y) + '" stroke-linecap="round" stroke="' + colour + '" stroke-width="' + width + '"' + (more || "") + "/>" });
      }
      BONDS.forEach(function (b) {
        var iron = ATOMS[b[0]][1] === "Fe" || ATOMS[b[1]][1] === "Fe", kind = ATOMS[b[1]][0];
        stick(b[0], b[1], iron ? "#9AA1AB" : kind === 0 ? RING : kind === 3 ? BALL.O : STICK, iron ? 2.2 : 3.8);
      });
      stick(k[0], k[1], MARK, 5, ' stroke-dasharray="2 8"');
      ATOMS.forEach(function (a, i) {
        if (!BALL[a[1]]) return;
        all.push({ z: at[i].z, svg: '<circle cx="' + f2(at[i].x) + '" cy="' + f2(at[i].y) + '" r="' + (a[1] === "Fe" ? 8 : a[0] === 3 ? 7 : 4.5) + '" fill="' + BALL[a[1]] + '" stroke="#fff" stroke-width="1"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[IRON, vi ? "sắt" : "iron"], [BALL.O, "oxygen"], [BALL.N, vi ? "nitơ" : "nitrogen"], [RING, vi ? "vòng haem" : "haem ring"], [STICK, "histidine"]].forEach(function (r, i) {
        out += '<circle cx="350" cy="' + (22 + 22 * i) + '" r="6" fill="' + r[0] + '"/><text class="lab" x="363" y="' + (26 + 22 * i) + '">' + r[1] + "</text>";
      });
      return out + '<text class="lab" x="12" y="290" style="fill:' + MARK + '">' + t.num(m.length, 2) + " Å</text>";
    },
  };
})());
