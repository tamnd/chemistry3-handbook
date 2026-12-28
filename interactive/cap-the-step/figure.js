/* F5, chapter 9: the walk to the well water with a longest step that the reader sets. All values are computed. The still twin is
   figs/F5/f5-09-steps.py. */
chbFigure("cap-the-step", (function () {
  var W = 440, H = 290, BLUE = "#1D4ED8", ORANGE = "#B45309", TOTALS = [4.7, 2, 4.2, 0.1, 0.2];
  // H+, Ca2+, CO3 2-, PO4 3-, NH3 are the stones; the same table as in examples/F5/bottle
  var WELL = [[0, [1, 0, 0, 0, 0]], [0, [0, 1, 0, 0, 0]], [0, [0, 0, 1, 0, 0]], [0, [0, 0, 0, 1, 0]], [0, [0, 0, 0, 0, 1]],
    [-14, [-1, 0, 0, 0, 0]], [10.329, [1, 0, 1, 0, 0]], [16.681, [2, 0, 1, 0, 0]], [12.346, [1, 0, 0, 1, 0]], [19.553, [2, 0, 0, 1, 0]],
    [21.721, [3, 0, 0, 1, 0]], [9.252, [1, 0, 0, 0, 1]], [11.435, [1, 1, 1, 0, 0]], [3.224, [0, 1, 1, 0, 0]], [15.085, [1, 1, 0, 1, 0]]];
  // The walk in logarithms. Each row is [lg K, how often each stone stands in it]. Totals in mmol/L. cap 0: no longest step.
  function walk(rows, totals, cap) {
    var n = totals.length, x = totals.map(function () { return -7; }), misses = [], steps = -1, left = 3, asked = 0, i, j, k;
    for (var turn = 0; turn < 100; turn++) {
      var f = totals.map(function (t) { return -t / 1000; }), size = totals.map(function (t) { return Math.abs(t) / 1000; });
      var a = totals.map(function () { return totals.map(function () { return 0; }); });
      var c = rows.map(function (r) {
        var lg = r[0];
        for (j = 0; j < n; j++) lg += r[1][j] * x[j];
        return Math.pow(10, lg);
      });
      rows.forEach(function (r, s) {
        for (j = 0; j < n; j++) {
          f[j] += r[1][j] * c[s];
          size[j] += Math.abs(r[1][j]) * c[s];
          for (k = 0; k < n; k++) a[j][k] += Math.LN10 * r[1][j] * r[1][k] * c[s];
        }
      });
      var miss = Math.max.apply(null, f.map(function (v, q) { return Math.abs(v) / size[q]; }));
      if (!isFinite(miss)) return { lost: true, misses: misses, asked: asked, steps: 0 };
      if (steps < 0) misses.push(miss);
      if (miss < 1e-9 && steps < 0) steps = turn;
      if (steps >= 0 && left-- === 0) break;                 // three more steps for the last digits
      for (j = 0; j < n; j++) for (i = j + 1; i < n; i++) {
        var q = a[i][j] / a[j][j];
        for (k = j; k < n; k++) a[i][k] -= q * a[j][k];
        f[i] -= q * f[j];
      }
      var d = [];
      for (j = n - 1; j >= 0; j--) {
        d[j] = -f[j];
        for (k = j + 1; k < n; k++) d[j] -= a[j][k] * d[k];
        d[j] /= a[j][j];
      }
      var far = Math.max.apply(null, d.map(Math.abs));
      if (turn === 0) asked = far;
      for (j = 0; j < n; j++) x[j] += cap && far > cap ? d[j] * cap / far : d[j];
    }
    return { x: x, mmol: c.map(function (v) { return 1000 * v; }), misses: misses, asked: asked, steps: steps };
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(a, b, words, how, size, colour) {
    return '<text x="' + a.toFixed(1) + '" y="' + b.toFixed(1) + '" font-size="' + (size || 12) + '" text-anchor="' + (how || "middle") + '" ' + (colour ? ink("fill", colour) : 'fill="currentColor"') + ">" + words + "</text>";
  }
  function x(n) { return 62 + 19.5 * n; }
  function y(lg) { return 34 + 23 * -lg; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = walk(WELL, TOTALS, v.rule ? v.cap : 0);
      return { steps: r.steps, asked: r.asked, say: r.lost ? "lost" : v.cap < 1 ? "slow" : v.cap === 1 ? "one" : v.cap <= 3 ? "fast" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = walk(WELL, TOTALS, v.rule ? v.cap : 0), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<path d="M62 18V252H424" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      [["1", 0], ["10⁻³", -3], ["10⁻⁶", -6], ["10⁻⁹", -9]].forEach(function (q) {
        out.push('<path d="M57 ' + y(q[1]) + 'H424" stroke="currentColor" stroke-opacity="0.35"/>' + text(53, y(q[1]) + 4, q[0], "end"));
      });
      for (var n = 0; n <= 18; n += 2) out.push('<path d="M' + x(n) + ' 252v5" stroke="currentColor"/>' + text(x(n), 270, String(n)));
      out.push(text(243, 286, vi ? "bước" : "step") + text(70, 14, vi ? "độ lệch lớn nhất, tính theo phần" : "largest miss, as a share", "start"));
      var pts = r.misses.map(function (q, k) { return [x(k), y(Math.max(Math.log10(q), -9.4))]; });
      if (r.lost) {
        out.push('<circle cx="' + x(0) + '" cy="' + y(0) + '" r="4" ' + ink("fill", ORANGE) + "/>");
        out.push('<path d="M' + (x(1) - 7) + " " + (y(0) - 7) + "l14 14m0 -14l-14 14" + '" stroke-width="3" ' + ink("stroke", ORANGE) + "/>");
        out.push(text(x(2), y(0) + 24, vi ? "lạc ngay ở bước đầu tiên" : "lost in the first step", "start", 14, ORANGE));
        out.push(text(x(2), y(0) + 44, vi ? "bước ấy dài " + Math.round(r.asked) + " bậc luỹ thừa của mười" : "it is " + Math.round(r.asked) + " powers of ten long", "start", 12, ORANGE));
      } else {
        out.push('<path d="M' + pts.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '" fill="none" stroke-width="2" ' + ink("stroke", BLUE) + "/>");
        pts.forEach(function (p) { out.push('<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="3.4" ' + ink("fill", BLUE) + "/>"); });
        out.push(text(70, 200, vi ? "bước dài nhất: " + v.cap + " bậc" : "longest step: " + v.cap + (v.cap === 1 ? " power of ten" : " powers of ten"), "start", 12, BLUE));
        out.push(text(70, 218, vi ? "đến nơi sau " + r.steps + " bước" : "arrived after " + r.steps + " steps", "start", 14, BLUE));
        out.push(text(70, 236, vi ? "điểm cuối nằm dưới trục này" : "the last point lies below this axis", "start"));
      }
      out.push(text(432, 286, vi ? "tính toán" : "computed", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
