/* B1, chapter 9: serine 530 of a human cyclooxygenase with the acetyl group of aspirin, and the side chains around it, from the crystal 5F19
   (data/B1/two-medicines), in angstroms with the first carbon of the acetyl group at the origin. The first number of an atom is 1 in the acetyl group.
   The still picture is figs/B1/b1-09-aspirin-in-place.py. */
chbFigure("aspirin-in-place", (function () {
  var S = chbSpace, W = 440, H = 300, COPY = "#C2410C", SIDE = "#8A919C", BALL = { N: "#1D4ED8", O: "#C81E1E" };
  // 1 the acetyl group, 0 the rest
  var ATOMS = [
    [0, "C", -0.945, 9.115, 0.199], [0, "C", -0.328, 8.055, 1.113], [0, "C", 0.449, 7, 0.38], [0, "C", 1.67, 7.298, -0.207],
    [0, "C", -0.038, 5.705, 0.286], [0, "C", 2.389, 6.327, -0.881], [0, "C", 0.675, 4.726, -0.384], [0, "C", 1.891, 5.039, -0.97],
    [0, "C", 4.763, 3.755, 4.124], [0, "C", 4.422, 3.892, 2.624], [0, "C", 3.497, 2.777, 2.178], [0, "C", 3.782, 5.25, 2.349],
    [0, "C", 2.116, 2.564, 7.675], [0, "C", 1.947, 3.32, 6.353], [0, "C", 0.576, 3.229, 5.712], [0, "C", -0.428, 4.128, 6.045],
    [0, "C", 0.299, 2.267, 4.75], [0, "C", -1.677, 4.057, 5.45], [0, "C", -0.945, 2.187, 4.151], [0, "C", -1.928, 3.083, 4.504],
    [0, "O", -3.165, 3.004, 3.907], [0, "C", 2.063, -1.047, 6.439], [0, "C", 2.844, -1.616, 5.232], [0, "C", 2.601, -3.11, 5.081],
    [0, "C", 2.445, -0.888, 3.949], [0, "C", -6.766, -1.616, -6.22], [0, "C", -5.344, -1.326, -6.706], [0, "C", -4.392, -0.936, -5.612],
    [0, "C", -4.557, -1.421, -4.323], [0, "C", -3.333, -0.078, -5.872], [0, "C", -3.679, -1.063, -3.314], [0, "C", -2.453, 0.287, -4.866],
    [0, "C", -2.625, -0.206, -3.587], [0, "C", -8.945, 1.096, -0.971], [0, "C", -7.763, 1.839, -1.594], [0, "C", -6.504, 1.799, -0.762],
    [0, "C", -6.409, 2.518, 0.42], [0, "C", -5.407, 1.044, -1.163], [0, "C", -5.259, 2.485, 1.188], [0, "C", -4.25, 1.006, -0.404],
    [0, "C", -4.182, 1.729, 0.77], [0, "O", -3.036, 1.697, 1.53], [0, "C", 0.612, -2.059, -2.567], [0, "C", 0.228, -2.126, -1.07],
    [0, "O", 0.84, -0.988, -0.451], [1, "C", 0.728, 1.033, 0.782], [1, "C", 0, 0, 0], [1, "O", -1.214, -0.192, -0.082]];
  var BONDS = [
    [0, 1], [1, 2], [2, 3], [2, 4], [3, 5], [4, 6], [5, 7], [6, 7], [8, 9], [9, 10], [9, 11], [12, 13], [13, 14], [14, 15], [14, 16], [15, 17],
    [16, 18], [17, 19], [18, 19], [19, 20], [21, 22], [22, 23], [22, 24], [25, 26], [26, 27], [27, 28], [27, 29], [28, 30], [29, 31], [30, 32],
    [31, 32], [33, 34], [34, 35], [35, 36], [35, 37], [36, 38], [37, 39], [38, 40], [39, 40], [40, 41], [42, 43], [43, 44], [44, 46], [45, 46],
    [46, 47]];
  var MARKS = [[41, 47], [10, 45], [32, 47]];
  var MIDDLE = [-2.28, 0.72, 0.63], NAMES = ["tyrosine 385", "valine 344", "phenylalanine 381"];
  function far(k) { var p = ATOMS[MARKS[k][0]], q = ATOMS[MARKS[k][1]]; return Math.round(10 * Math.hypot(p[2] - q[2], p[3] - q[3], p[4] - q[4])) / 100; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { length: far(v.mark - 1), say: ["bridge", "wall", "ring"][v.mark - 1] }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 158, cy: 146, scale: 16.2 }, f2 = t.f2, vi = t.lang === "vi", all = [], mark = MARKS[v.mark - 1];
      var at = ATOMS.map(function (a) { return S.place([a[2] - MIDDLE[0], a[3] - MIDDLE[1], a[4] - MIDDLE[2]], o, true); });
      function stick(i, j, ink, width, more) {
        all.push({ z: (at[i].z + at[j].z) / 2 - 0.02, svg: '<line x1="' + f2(at[i].x) + '" y1="' + f2(at[i].y) + '" x2="' + f2(at[j].x) + '" y2="' + f2(at[j].y) + '" stroke-linecap="round" stroke-width="' + width + '" style="stroke:' + ink + '"' + (more || "") + "/>" });
      }
      BONDS.forEach(function (b) {
        var g = Math.max(ATOMS[b[0]][0], ATOMS[b[1]][0]);
        if (g) stick(b[0], b[1], COPY, 4.6); else stick(b[0], b[1], SIDE, 3);
      });
      stick(mark[0], mark[1], "var(--ink, #1a1a1a)", 1.6, ' stroke-dasharray="1 5"');
      ATOMS.forEach(function (a, i) {
        if (!BALL[a[1]]) return;
        all.push({ z: at[i].z, svg: '<circle cx="' + f2(at[i].x) + '" cy="' + f2(at[i].y) + '" r="' + (a[0] ? 5 : 4) + '" fill="' + BALL[a[1]] + '" stroke="#fff" stroke-width="0.8"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[COPY, vi ? "nhóm acetyl" : "acetyl group"], [SIDE, "carbon"], [BALL.O, "oxygen"]].forEach(function (r, i) {
        out += '<circle cx="318" cy="' + (20 + 21 * i) + '" r="6" style="fill:' + r[0] + '"/><text class="lab" x="330" y="' + (24 + 21 * i) + '">' + r[1] + "</text>";
      });
      return out + '<text class="lab" x="312" y="272">' + NAMES[v.mark - 1] + '</text><text class="lab" x="312" y="290">' + t.num(m.length, 2) + " nm</text>";
    },
  };
})());
