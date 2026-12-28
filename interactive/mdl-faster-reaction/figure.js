/* T6, chapter 8: the ages in a vessel, and the A that is left in each bag after a first-order reaction. */
chbFigure("mdl-faster-reaction", (function () {
  var W = 440, H = 290, L = 40, R = 424, FOOT = 236, TOP = 34, END = 9, HIGH = 0.26, MEAN = 3.35;
  var E = [0, 0.15, 0.25, 0.2, 0.15, 0.1, 0.075, 0.05, 0.025, 0];

  function px(x) { return L + (R - L) * x / END; }
  function py(y) { return FOOT - (FOOT - TOP) * y / HIGH; }
  function e(t) { var i = Math.min(Math.floor(t), 8); return E[i] + (E[i + 1] - E[i]) * (t - i); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.k / 10, i, left = 0, first = 0, tube = Math.exp(-k * MEAN), r;
      for (i = 0; i < 10; i++) { left += E[i] * Math.exp(-k * i); if (i < 3) first = left; }
      r = left / tube;
      return { conv: 1 - left, tube: 1 - tube, first: 100 * first / left, say: r < 1.05 ? "same" : r < 2 ? "some" : r < 10 ? "much" : "all" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, d = "", f = "", h = "", k = v.k / 10;
      [0, 0.1, 0.2].forEach(function (y) {
        s.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        s.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, y ? 1 : 0) + "</text>");
      });
      [0, 2, 4, 6, 8].forEach(function (y) { s.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (x = 0.04; x < END; x += 0.08) f += "M" + t.f2(px(x)) + " " + FOOT + "V" + t.f2(py(e(x) * Math.exp(-k * x)));
      for (i = 0; i <= 180; i++) {
        x = END * i / 180;
        d += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(e(x)));
        h += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(e(x) * Math.exp(-k * x)));
      }
      s.push('<path class="path" d="' + f + '"/><path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 8) + '"/>');
      s.push('<path class="ref" d="' + d + '"/><path class="line" d="' + h + '"/>');
      s.push('<text class="lab" x="6" y="15" text-anchor="start">' + (vi ? "E, đơn vị 1/phút" : "E, in 1/min") + "</text>");
      s.push('<text class="lab" x="' + (R - 4) + '" y="54" text-anchor="end">' + (vi ? "đường đứt: mọi túi" : "dashed line: all bags") + "</text>");
      s.push('<text class="lab" x="' + (R - 4) + '" y="72" text-anchor="end">' + (vi ? "vùng gạch: A còn lại" : "hatched: the A that is left") + "</text>");
      s.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "thời gian trong bình, phút" : "time in the vessel, in min") + "</text>");
      return s.join("");
    },
  };
})());
