/* T6, chapter 8: ten invented points and the curve of a row of tanks. The number of tanks need not be whole. */
chbFigure("mdl-fit-the-row", (function () {
  var W = 440, H = 290, L = 40, R = 424, FOOT = 236, TOP = 34, END = 10, HIGH = 0.42;
  var E = [0, 0.15, 0.25, 0.2, 0.15, 0.1, 0.075, 0.05, 0.025, 0];
  var C = [676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];

  function px(x) { return L + (R - L) * x / END; }
  function py(y) { return FOOT - (FOOT - TOP) * y / HIGH; }
  function lgamma(z) {                                                                      /* the logarithm of the gamma function, by Lanczos, for z of 1 and more */
    var i, a = 0.99999999999980993, w = z - 1, b = w + 7.5;
    for (i = 0; i < 8; i++) a += C[i] / (w + i + 1);
    return 0.5 * Math.log(2 * Math.PI) + (w + 0.5) * Math.log(b) - b + Math.log(a);
  }
  function e(n, m, t) {
    if (t <= 0) return n < 1.05 ? 1 / m : 0;
    return Math.exp(n * Math.log(n) + (n - 1) * Math.log(t / m) - n * t / m - lgamma(n)) / m;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.n / 10, m = v.m / 20, i, gap = 0;
      for (i = 0; i < 10; i++) gap = Math.max(gap, Math.abs(e(n, m, i) - E[i]));
      return { wide: m / Math.sqrt(n), gap: gap, conv: 1 - Math.pow(1 + 0.6 * m / n, -n), say: m < 3.225 ? "short" : m > 3.475 ? "long" : n < 2.95 ? "broad" : n > 3.65 ? "narrow" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, d = "", n = v.n / 10, mean = v.m / 20;
      [0, 0.1, 0.2, 0.3, 0.4].forEach(function (y) {
        s.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        s.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, y ? 1 : 0) + "</text>");
      });
      [0, 2, 4, 6, 8, 10].forEach(function (y) { s.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (i = 0; i <= 200; i++) {
        x = END * i / 200;
        if (e(n, mean, x) > HIGH) { d = ""; continue; }                                       /* the part over the top is not drawn */
        d += (d ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(e(n, mean, x)));
      }
      s.push('<path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 8) + '"/>');
      s.push('<line class="ref" x1="' + t.f2(px(mean)) + '" y1="' + FOOT + '" x2="' + t.f2(px(mean)) + '" y2="' + TOP + '"/><path class="line" d="' + d + '"/>');
      for (i = 0; i < 10; i++) s.push('<circle class="dot" r="4.5" cx="' + t.f2(px(i)) + '" cy="' + t.f2(py(E[i])) + '"/>');
      s.push('<text class="lab" x="6" y="15" text-anchor="start">' + (vi ? "E, đơn vị 1/phút" : "E, in 1/min") + "</text>");
      s.push('<text class="lab" x="' + (R - 4) + '" y="48" text-anchor="end">N = ' + t.num(n, 1) + (vi ? ", trung bình " : ", mean ") + t.num(mean, 2) + (vi ? " phút" : " min") + "</text>");
      s.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "thời gian, phút" : "time, in min") + "</text>");
      return s.join("");
    },
  };
})());
