/* B3, chapter 1: the helix 1BNA, in angstroms, from data/B1/dodecamer/extract/places.csv, with its 22 phosphorus atoms as balls. The axis goes up. A band goes
   through the phosphorus atoms of a strand, and a bar joins the two atoms C1' of a pair. The still twin is figs/B3/b3-01-turn-short-helix.py. */
chbFigure("turn-short-helix", (function () {
  var S = chbSpace, W = 440, H = 350, ONE = "#1E3A8A", TWO = "#6D8FD8", BALL = "#C2410C";
  var BANDS = [
    [[6.25, -15.3, 7.92], [9.58, -12.09, 3.16], [9.51, -9.17, -2.61], [6.29, -6.48, -8.01], [0.1, -4.57, -10.33], [-5.77, -1.6, -8.26],
     [-8.76, 1.72, -3.84], [-9.03, 5.17, 2.1], [-5.88, 7.79, 7.4], [-2.03, 12.85, 9.01], [4.73, 14.73, 8.49]],
    [[-1.19, 17.13, -8.41], [4.46, 13.77, -7.59], [7.7, 9.64, -3.83], [8.49, 6.43, 2.47], [4.72, 4.21, 7.65], [-0.82, 0.58, 8.71],
     [-5.9, -3.07, 6.31], [-8.54, -6.79, 1.4], [-8.4, -11.02, -3.08], [-5.32, -15.74, -6.52], [-0.13, -19.52, -8.34]]];
  var SUGARS = [
    [[3.1, -17.37, 6.29], [6.11, -14.46, 2.96], [6.2, -11.77, -0.92], [5.19, -8.22, -4.46], [1.64, -5.95, -6.61], [-2.42, -2.99, -6.19],
     [-4.59, 0.28, -3.44], [-5.66, 3.67, -0.12], [-4.33, 6.83, 3.41], [-3.06, 11.29, 5.07], [1.45, 13.85, 5.93], [3.96, 18.04, 4.4]],
    [[3.1, -19.43, -4.22], [-0.62, -16.41, -5.22], [-4.01, -13.35, -3.18], [-4.79, -8.79, -1.77], [-4.83, -4.96, 1.52], [-2.64, -1.2, 4.11],
     [0.58, 2.1, 5.19], [3.85, 5.43, 3.95], [5.66, 8.33, 0.24], [3.93, 12, -2.65], [1.82, 15.39, -4.76], [-2.21, 18.72, -4.55]]];
  function smooth(p) {
    var q = [0, 1, 2].map(function (k) { return 2 * p[0][k] - p[1][k]; }), n = p.length, out = [];
    var r = [0, 1, 2].map(function (k) { return 2 * p[n - 1][k] - p[n - 2][k]; }), all = [q].concat(p, [r]);
    for (var i = 0; i < n - 1; i++) for (var j = 0; j < 10; j++) {
      var t = j / 10;
      out.push([0, 1, 2].map(function (k) {
        var a = all[i][k], b = all[i + 1][k], c = all[i + 2][k], d = all[i + 3][k];
        return 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
      }));
    }
    out.push(p[n - 1]);
    return out;
  }
  var WAYS = BANDS.map(smooth);
  function between(a, b, s) { return [0, 1, 2].map(function (k) { return a[k] + s * (b[k] - a[k]); }); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var along = 90 - Math.abs(v.tilt);
      return { along: along, say: v.show === 1 ? "phosphorus" : v.show === 2 ? "letters" : along <= 20 ? "above" : along >= 70 ? "side" : "between" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 270, cy: 175, scale: 7.2 }, all = [];
      function at(p) { return S.place(p, o, true); }
      function piece(pts, ink, wide) {
        var q = pts.map(at), d = "M" + q.map(function (a) { return f2(a.x) + " " + f2(a.y); }).join("L");
        var z = q.reduce(function (s, a) { return s + a.z; }, 0) / q.length;
        all.push({ z: z, svg: '<path fill="none" stroke="#FFFFFF" stroke-width="' + (wide + 2) + '" d="' + d + '"/><path fill="none" stroke="' + ink + '" stroke-width="' + wide + '" d="' + d + '"/>' });
      }
      if (v.show !== 2) WAYS.forEach(function (w, i) { for (var k = 0; k < w.length - 2; k += 2) piece([w[k], w[k + 1], w[k + 2]], i ? TWO : ONE, 5); });
      if (v.show !== 2) BANDS.forEach(function (b) { b.forEach(function (p) {
        var q = at(p);
        all.push({ z: q.z + 2, svg: '<circle cx="' + f2(q.x) + '" cy="' + f2(q.y) + '" r="9" fill="' + BALL + '" stroke="#7C2D12" stroke-width="1"/>' });
      }); });
      if (v.show !== 1) SUGARS[0].forEach(function (a, k) {
        var b = SUGARS[1][k];
        for (var j = 0; j < 6; j++) piece([between(a, b, j / 6), between(a, b, (j + 1) / 6)], j < 3 ? "#5B6FAB" : "#A3B8E6", 4);
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      BANDS.forEach(function (b, i) {
        [[b[0], b[1], "5′"], [b[10], b[9], "3′"]].forEach(function (e) {
          if (v.show === 2 || m.along <= 20) return;
          var q = at(between(e[1], e[0], 1.6));
          out += '<text class="lab" x="' + f2(Math.max(14, Math.min(W - 14, q.x))) + '" y="' + f2(Math.max(16, Math.min(H - 8, q.y + 4))) + '" text-anchor="middle" style="fill:' + (i ? "#3F63B5" : ONE) + '">' + e[2] + "</text>";
        });
      });
      [[ONE, vi ? "mạch 1" : "strand 1"], [TWO, vi ? "mạch 2" : "strand 2"], ["#5B6FAB", vi ? "một cặp chữ" : "a pair"], [BALL, "phosphorus"]].forEach(function (e, k) {
        out += '<line x1="12" y1="' + (24 + 22 * k) + '" x2="34" y2="' + (24 + 22 * k) + '" stroke="' + e[0] + '" stroke-width="7"/><text class="lab" x="42" y="' + (28 + 22 * k) + '">' + e[1] + "</text>";
      });
      return out + '<line class="axis" x1="12" y1="322" x2="' + f2(12 + 20 * o.scale) + '" y2="322"/><text class="lab" x="12" y="340">2 nm</text>';
    },
  };
})());
