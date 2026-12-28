/* B3, chapter 5: the helix 1TTD, in angstroms, from data/B3/block-of-two-t/extract/places.csv. Light has tied two T of strand 1 together (red). Two sound T of
   strand 2 are green. A band goes through the phosphorus atoms of a strand, and a bar joins the two atoms C1' of a pair. The still twin is
   figs/B3/b3-05-turn-the-kink.py. */
chbFigure("turn-the-kink", (function () {
  var S = chbSpace, W = 440, H = 350, ONE = "#1E3A8A", TWO = "#6D8FD8", HOT = "#BE123C", SOUND = "#0F6868";
  var BANDS = [
    [[-7.29, -19.96, -3.75], [-10.7, -14.72, -0.47], [-8.41, -10.79, 5.73], [-3.02, -7.47, 8.77], [2.44, -3.55, 9.05], [6.2, 1.72, 6.17],
     [9.65, 3.82, 0.05], [8.99, 6.16, -6.14], [4.93, 10.69, -7.79], [-1.44, 13.49, -9.07], [-7.28, 16.3, -6.43]],
    [[0.57, 19.73, 10.08], [-5.36, 16.28, 8.84], [-8.61, 11.77, 4.74], [-9.03, 8.34, -1.57], [-5.8, 6.37, -7.69], [0.25, 3.49, -10.53],
     [5.49, -1.14, -9.16], [8.97, -5.15, -4.33], [8.79, -8.51, 2.03], [5.37, -10.81, 7.77], [-0.63, -12.5, 11.04]]];
  var SUGARS = [
    [[-3.91, -20.48, -1.43], [-6.96, -16.23, -0.08], [-6.76, -12.41, 2.26], [-3.36, -9.05, 4.96], [0.78, -5.2, 5.68], [3.36, -0.82, 4.38],
     [5.67, 2.76, 1.24], [6.11, 5.47, -3], [4.71, 8.64, -3.9], [0.62, 12.29, -5.7], [-3.48, 15.47, -4.9], [-5.58, 18.9, -1.92]],
    [[-3.99, -15.4, 8.32], [0.31, -12.63, 7.04], [3.93, -9.84, 3.97], [5.86, -6.67, -0.09], [5.2, -3.28, -4.06], [2.45, 0.34, -6.54],
     [-1.26, 3.9, -6.62], [-4.55, 7.12, -3.79], [-5.87, 10.15, 0.55], [-5.19, 14.04, 3.99], [-2.37, 17.41, 6.15], [1.89, 20.48, 6.07]]];
  /* N1, C2, N3, C4, C5, C6 of the two T of the block and of the two sound T. */
  var RINGS = [
    [[5.02, 5.91, -2.04], [3.76, 5.38, -2.28], [2.81, 5.64, -1.31], [2.97, 6.4, -0.17], [4.28, 7.06, 0.04], [5.21, 6.82, -1]],
    [[4.11, 8.31, -2.57], [2.72, 8.51, -2.48], [2.26, 8.96, -1.27], [3.07, 9.11, -0.17], [4.37, 8.42, -0.24], [4.92, 8.1, -1.45]],
    [[-1.53, 3.2, -5.34], [-0.5, 2.9, -4.45], [-0.91, 2.49, -3.18], [-2.21, 2.37, -2.73], [-3.21, 2.77, -3.7], [-2.82, 3.16, -4.94]],
    [[1.44, -0.06, -5.55], [1.74, -0.28, -4.2], [0.64, -0.47, -3.37], [-0.69, -0.53, -3.77], [-0.9, -0.27, -5.18], [0.17, -0.05, -5.98]]];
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
  function minus(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function across(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function size(a) { return Math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2]); }
  function lean(r, s) {
    var a = across(minus(r[2], r[0]), minus(r[3], r[1])), b = across(minus(s[2], s[0]), minus(s[3], s[1]));
    return Math.acos(Math.min(1, Math.abs(a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) / size(a) / size(b))) * 180 / Math.PI;
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { block: lean(RINGS[0], RINGS[1]), sound: lean(RINGS[2], RINGS[3]), say: v.show === 0 ? "all" : v.show === 1 ? "tied" : "free" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", big = v.show > 0, pick = v.show === 1 ? [0, 1] : v.show === 2 ? [2, 3] : [0, 1, 2, 3], all = [], mid = [0, 0, 0];
      if (big) pick.forEach(function (i) { RINGS[i].forEach(function (p) { mid = mid.map(function (a, k) { return a + p[k] / 12; }); }); });
      var o = { turn: v.turn, tilt: v.tilt, cx: big ? 220 : 280, cy: 175, scale: big ? 40 : 7.0 };
      function at(p) { return S.place(minus(p, mid), o, true); }
      function piece(pts, ink, wide) {
        var q = pts.map(at), d = "M" + q.map(function (a) { return f2(a.x) + " " + f2(a.y); }).join("L");
        var z = q.reduce(function (s, a) { return s + a.z; }, 0) / q.length;
        all.push({ z: z, svg: '<path fill="none" stroke="#FFFFFF" stroke-width="' + (wide + 2) + '" d="' + d + '"/><path fill="none" stroke="' + ink + '" stroke-width="' + wide + '" d="' + d + '"/>' });
      }
      if (!big) {
        WAYS.forEach(function (w, i) { for (var k = 0; k < w.length - 2; k += 2) piece([w[k], w[k + 1], w[k + 2]], i ? TWO : ONE, 5); });
        SUGARS[0].forEach(function (a, k) { for (var j = 0; j < 6; j++) piece([between(a, SUGARS[1][k], j / 6), between(a, SUGARS[1][k], (j + 1) / 6)], "#94A3B8", 3); });
      }
      pick.forEach(function (i) {
        var q = RINGS[i].map(at), ink = i < 2 ? HOT : SOUND;
        all.push({ z: q.reduce(function (s, a) { return s + a.z; }, 0) / 6 + (big ? 0 : 1), svg: '<path fill="' + ink + '" fill-opacity="0.6" stroke="' + ink + '" stroke-width="' + (big ? 4 : 1.5) + '" stroke-linejoin="round" d="M' + q.map(function (a) { return f2(a.x) + " " + f2(a.y); }).join("L") + 'Z"/>' });
      });
      if (v.show === 1) [4, 5].forEach(function (k) { piece([RINGS[0][k], RINGS[1][k]], HOT, 5); });
      var rows = v.show === 0 ? [[ONE, vi ? "mạch 1" : "strand 1"], [TWO, vi ? "mạch 2" : "strand 2"], [HOT, vi ? "khối hai T" : "the block"], [SOUND, vi ? "hai T lành" : "two sound T"]]
        : v.show === 1 ? [[HOT, vi ? "khối hai T" : "the block"]] : [[SOUND, vi ? "hai T lành" : "two sound T"]];
      return decimals('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all) + rows.map(function (e, k) {
        return '<line x1="12" y1="' + (24 + 22 * k) + '" x2="34" y2="' + (24 + 22 * k) + '" stroke="' + e[0] + '" stroke-width="7"/><text class="lab" x="42" y="' + (28 + 22 * k) + '">' + e[1] + "</text>";
      }).join("") + '<line class="axis" x1="12" y1="322" x2="' + f2(12 + (big ? 1 : 10) * o.scale) + '" y2="322"/><text class="lab" x="12" y="340">' + (big ? "0.1 nm" : "1 nm") + "</text>", t);
    },
  };
})());
