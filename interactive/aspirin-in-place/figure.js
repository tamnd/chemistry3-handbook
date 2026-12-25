/* B1, chapter 9: serine 530 of a human cyclooxygenase with the acetyl group of aspirin, and the side chains around it, from the crystal 5F19
   (data/B1/two-medicines), in angstroms with the first carbon of the acetyl group at the origin. The first number of an atom is 1 in the acetyl group.
   The still picture is figs/B1/b1-09-aspirin-in-place.py. */
chbFigure("aspirin-in-place", (function () {
  var S = chbSpace, W = 440, H = 300, COPY = "#C2410C", SIDE = "#8A919C", BALL = { N: "#1D4ED8", O: "#C81E1E" };
  // 1 the acetyl group, 0 the rest
  var ATOMS = [
    [0, "C", -0.94, 9.11, 0.2], [0, "C", -0.33, 8.05, 1.11], [0, "C", 0.45, 7, 0.38], [0, "C", 1.67, 7.29, -0.21], [0, "C", -0.04, 5.7, 0.29],
    [0, "C", 2.39, 6.32, -0.88], [0, "C", 0.68, 4.72, -0.38], [0, "C", 1.89, 5.04, -0.97], [0, "C", 4.76, 3.75, 4.12], [0, "C", 4.42, 3.89, 2.62],
    [0, "C", 3.5, 2.78, 2.18], [0, "C", 3.78, 5.25, 2.35], [0, "C", 2.11, 2.56, 7.67], [0, "C", 1.94, 3.32, 6.35], [0, "C", 0.58, 3.23, 5.71],
    [0, "C", -0.43, 4.13, 6.04], [0, "C", 0.3, 2.27, 4.75], [0, "C", -1.68, 4.05, 5.45], [0, "C", -0.94, 2.19, 4.15], [0, "C", -1.93, 3.08, 4.5],
    [0, "O", -3.16, 3, 3.91], [0, "C", 2.06, -1.05, 6.44], [0, "C", 2.84, -1.62, 5.23], [0, "C", 2.6, -3.11, 5.08], [0, "C", 2.44, -0.89, 3.95],
    [0, "C", -6.76, -1.61, -6.22], [0, "C", -5.34, -1.33, -6.7], [0, "C", -4.39, -0.94, -5.61], [0, "C", -4.55, -1.42, -4.32],
    [0, "C", -3.33, -0.08, -5.87], [0, "C", -3.68, -1.06, -3.31], [0, "C", -2.45, 0.29, -4.86], [0, "C", -2.62, -0.21, -3.59],
    [0, "C", -8.94, 1.09, -0.97], [0, "C", -7.76, 1.84, -1.59], [0, "C", -6.5, 1.8, -0.76], [0, "C", -6.41, 2.52, 0.42], [0, "C", -5.4, 1.04, -1.16],
    [0, "C", -5.26, 2.48, 1.19], [0, "C", -4.25, 1.01, -0.4], [0, "C", -4.18, 1.73, 0.77], [0, "O", -3.03, 1.7, 1.53], [0, "C", 0.61, -2.06, -2.57],
    [0, "C", 0.23, -2.12, -1.07], [0, "O", 0.84, -0.99, -0.45], [1, "C", 0.73, 1.03, 0.78], [1, "C", 0, 0, 0], [1, "O", -1.21, -0.19, -0.08]];
  var BONDS = [
    [0, 1], [1, 2], [2, 3], [2, 4], [3, 5], [4, 6], [5, 7], [6, 7], [8, 9], [9, 10], [9, 11], [12, 13], [13, 14], [14, 15], [14, 16], [15, 17],
    [16, 18], [17, 19], [18, 19], [19, 20], [21, 22], [22, 23], [22, 24], [25, 26], [26, 27], [27, 28], [27, 29], [28, 30], [29, 31], [30, 32],
    [31, 32], [33, 34], [34, 35], [35, 36], [35, 37], [36, 38], [37, 39], [38, 40], [39, 40], [40, 41], [42, 43], [43, 44], [44, 46], [45, 46],
    [46, 47]];
  var MARKS = [[41, 47], [10, 45], [32, 47]];
  var MIDDLE = [-2.28, 0.72, 0.62], NAMES = ["tyrosine 385", "valine 344", "phenylalanine 381"];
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
