/* B3, chapter 5: how many cells of 64 are changed, when changes may come from a chosen round of doubling on. The shares are computed, from the last round back
   to the first: a culture is two halves, and a half is all changed or grows on by the same rule. The still twin is figs/B3/b3-05-two-scatters.py. */
chbFigure("two-scatters", (function () {
  var W = 440, H = 280, X0 = 46, X1 = 424, Y0 = 232, Y1 = 30, N = 6, SHOWN = 36, TOP = 30, INK = "#BE123C";
  function shares(first) {
    var p = 1 - Math.pow(15 / 16, 1 / (N + 1 - first)), d = [1, 0];
    for (var left = 1; left <= N; left++) {
      var q = N - left + 1 >= first ? p : 0, m = Math.pow(2, left - 1), one = [], two = [], i, j;
      for (i = 0; i <= m; i++) one.push((1 - q) * d[i] + (i === m ? q : 0));
      for (i = 0; i <= 2 * m; i++) two.push(0);
      for (i = 0; i <= m; i++) for (j = 0; j <= m; j++) two[i + j] += one[i] * one[j];
      d = two;
    }
    return d;
  }
  function px(k) { return X0 + (X1 - X0) * k / (SHOWN + 1); }
  function py(s) { return Y0 - (Y0 - Y1) * s / TOP; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = shares(v.first), mean = 0, sq = 0;
      d.forEach(function (s, k) { mean += s * k; sq += s * k * k; });
      return { d: d, mean: mean, variance: sq - mean * mean, empty: 100 * d[0], say: v.first === 1 ? "all" : v.first === N ? "last" : "some" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, more = 0, wide = px(1) - px(0);
      for (k = 0; k <= TOP; k += 10) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f2(py(k)) + '" x2="' + X1 + '" y2="' + f2(py(k)) + '"/>');
        out.push('<text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + f2(py(k) + 3.5) + '">' + k + "</text>");
      }
      for (k = 0; k < SHOWN; k++) out.push('<rect x="' + f2(px(k) + 1) + '" y="' + f2(py(100 * m.d[k])) + '" width="' + f2(wide - 2) + '" height="' + f2(Y0 - py(100 * m.d[k])) + '" fill="' + INK + '"/>');
      for (k = SHOWN; k < m.d.length; k++) more += 100 * m.d[k];
      out.push('<rect x="' + f2(px(SHOWN) + 1) + '" y="' + f2(py(more)) + '" width="' + f2(wide - 2) + '" height="' + f2(Y0 - py(more)) + '" fill="#7F1D1D"/>');
      for (k = 0; k <= 30; k += 5) out.push('<text class="num" text-anchor="middle" x="' + f2(px(k + 0.5)) + '" y="' + (Y0 + 15) + '">' + k + "</text>");
      out.push('<text class="num" text-anchor="end" x="' + X1 + '" y="' + (Y0 + 15) + '">' + (vi ? "36 trở lên" : "36 or more") + "</text>");
      out.push('<path class="axis" d="M' + X0 + "," + Y1 + "V" + Y0 + "H" + X1 + '"/>');
      out.push('<path class="ref" d="M' + f2(px(4.5)) + "," + (Y1 + 6) + "V" + Y0 + '"/><text class="lab" x="' + f2(px(4.5) + 5) + '" y="' + (Y1 + 14) + '">' + (vi ? "trung bình 4" : "mean 4") + "</text>");
      out.push('<text class="lab" x="8" y="15">' + (vi ? "số mẻ, trong 100" : "cultures, of 100") + '</text><text class="lab" text-anchor="end" x="' + X1 + '" y="' + (Y0 + 36) + '">' + (vi ? "tế bào thay đổi, trong 64" : "changed cells, of 64") + "</text>");
      return out.join("");
    },
  };
})());
