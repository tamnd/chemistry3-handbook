/* T6, chapter 7: a record of a stirred tank that ends too early. Time in units of the space time, so the true mean is 1. */
chbFigure("rtd-cut-tail", (function () {
  var W = 440, H = 290, L = 40, R = 424, FOOT = 236, TOP = 34, END = 6;

  function px(x) { return L + (R - L) * x / END; }
  function py(y) { return FOOT - (FOOT - TOP) * y; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tail = Math.exp(-v.x), mean = 1 - v.x * tail / (1 - tail);
      return { seen: 100 * (1 - tail), mean: mean, low: 100 * (1 - mean), say: mean < 0.8 ? "bad" : mean < 0.95 ? "fair" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, d = "", r = "", f = "";
      [0, 0.5, 1].forEach(function (y) {
        s.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        s.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, y % 1 ? 1 : 0) + "</text>");
      });
      [0, 1, 2, 3, 4, 5, 6].forEach(function (y) { s.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (x = 0.025; x < v.x; x += 0.05) f += "M" + t.f2(px(x)) + " " + FOOT + "V" + t.f2(py(Math.exp(-x)));
      s.push('<path class="path" d="' + f + '"/>');
      for (i = 0; i <= 60; i++) {
        d += (i ? "L" : "M") + t.f2(px(v.x * i / 60)) + " " + t.f2(py(Math.exp(-v.x * i / 60)));
        x = v.x + (END - v.x) * i / 60;
        r += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(Math.exp(-x)));
      }
      s.push('<path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 8) + '"/><path class="ref" d="' + r + '"/><path class="line" d="' + d + '"/>');
      s.push('<line class="axis" x1="' + t.f2(px(v.x)) + '" y1="' + FOOT + '" x2="' + t.f2(px(v.x)) + '" y2="' + (TOP + 60) + '"/>');
      s.push('<line class="ref" x1="' + t.f2(px(1)) + '" y1="' + FOOT + '" x2="' + t.f2(px(1)) + '" y2="' + (TOP + 30) + '"/>');
      s.push('<circle class="dot" r="6" cx="' + t.f2(px(m.mean)) + '" cy="' + FOOT + '"/>');
      s.push('<text class="lab" x="' + t.f2(px(1) + 5) + '" y="' + (TOP + 40) + '" text-anchor="start">' + (vi ? "trung bình thật" : "true mean") + "</text>");
      s.push('<text class="lab" x="6" y="15" text-anchor="start">' + (vi ? "E(t), đơn vị 1/τ" : "E(t), in units of 1/τ") + "</text>");
      s.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "thời gian, đơn vị τ" : "time, in units of τ") + "</text>");
      return s.join("");
    },
  };
})());
