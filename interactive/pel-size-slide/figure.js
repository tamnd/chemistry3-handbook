/* T6, chapter 9: the share of a round bead that works, against its width, with the rate constant on a second slider. D in the bead is 1e-9 m2/s. See figure.yaml. */
chbFigure("pel-size-slide", (function () {
  var W = 440, H = 290, L = 52, R = 290, TOP = 34, FOOT = 230, CLAY = "#A8876A", VIOLET = "#6D28D9";
  function px(mm) { return L + (R - L) * (Math.log10(mm) + 2) / 3; }
  function py(e) { return FOOT - (FOOT - TOP) * (Math.log10(e) + 2.3) / 2.3; }
  function modulus(mm, k) { return mm * 1e-3 / 6 * Math.sqrt(k / 1e-9); }
  function ball(p) { return (1 / Math.tanh(3 * p) - 1 / (3 * p)) / p; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = modulus(v.width, v.fast), e = ball(p);
      return { modulus: p, share: 100 * e, grams: 1 / e, say: e >= 0.95 ? "small" : p < 3 ? "between" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = "", i, mm, q, level, r = 8 + 13 * v.width;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [[1, 0], [0.1, 1], [0.01, 2]].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y[0])) + '" x2="' + R + '" y2="' + t.f2(py(y[0])) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y[0]) + 4) + '" text-anchor="end">' + t.num(y[0], y[1]) + "</text>");
      });
      [[0.01, 2], [0.1, 1], [1, 0], [10, 0]].forEach(function (x) { out.push('<text class="num" x="' + t.f2(px(x[0])) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + t.num(x[0], x[1]) + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 10) + '"/>');
      for (i = 0; i <= 90; i++) {
        mm = Math.pow(10, -2 + i / 30);
        d += (i ? "L" : "M") + t.f2(px(mm)) + " " + t.f2(py(ball(modulus(mm, v.fast))));
      }
      out.push('<path fill="none" stroke="' + CLAY + '" stroke-width="2.6" d="' + d + '"/>');
      out.push('<circle class="dot" cx="' + t.f2(px(v.width)) + '" cy="' + t.f2(py(m.share / 100)) + '" r="5"/>');
      out.push('<text class="lab" x="6" y="18" text-anchor="start">' + (vi ? "phần làm việc, η" : "share that works, η") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "bề rộng của hạt, mm" : "width of the bead, mm") + "</text>");
      for (i = 0; i < 24; i++) {                                              /* the bead cut open: the darker the more A */
        q = 1 - i / 24;
        level = Math.sinh(3 * m.modulus * q) / (q * Math.sinh(3 * m.modulus));
        out.push('<circle cx="370" cy="120" r="' + t.f2(r * q) + '" fill="' + shade(level) + '"/>');
      }
      out.push('<circle cx="370" cy="120" r="' + t.f2(r) + '" fill="none" stroke="' + CLAY + '" stroke-width="1.6"/>');
      out.push('<text class="lab" x="370" y="206" text-anchor="middle">' + (vi ? "cắt đôi, đậm: có A" : "cut open, dark: A") + "</text>");
      return out.join("");
    },
  };

  function shade(u) {
    return "rgb(" + [[250, 134], [248, 84], [254, 226]].map(function (c) { return Math.round(c[0] + (c[1] - c[0]) * u); }).join(",") + ")";
  }
})());
