/* T6, chapter 8: a stirred tank with a dead part and a short path, its curve and what reacts in it with two chances. Time in units of the space time. */
chbFigure("mdl-pieces-to-curve", (function () {
  var W = 440, H = 290, L = 40, R = 424, FOOT = 236, TOP = 34, END = 3, HIGH = 2.05;

  function px(x) { return L + (R - L) * x / END; }
  function py(y) { return FOOT - (FOOT - TOP) * y / HIGH; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.s / 100, b = v.d / 100, x = (1 - a) * (1 - 1 / (1 + 2 * (1 - b) / (1 - a))), aim = 8 / 13;
      return { conv: x, mean: 1 - b, top: 1 - a, say: v.s === 0 && v.d === 0 ? "ideal" : Math.abs(x - aim) < 0.0015 ? "hit" : x > aim ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, d = "", g = "", f = "", s = v.s / 100, r = (1 - s) / (1 - v.d / 100);
      [0, 0.5, 1, 1.5, 2].forEach(function (y) {
        o.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        o.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, y % 1 ? 1 : 0) + "</text>");
      });
      [0, 1, 2, 3].forEach(function (y) { o.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (x = 0.0125; x < END; x += 0.025) f += "M" + t.f2(px(x)) + " " + FOOT + "V" + t.f2(py((1 - s) * r * Math.exp(-r * x)));
      for (i = 0; i <= 120; i++) {
        x = END * i / 120;
        d += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py((1 - s) * r * Math.exp(-r * x)));
        g += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(Math.exp(-x)));
      }
      o.push('<path class="path" d="' + f + '"/><path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 8) + '"/>');
      o.push('<path class="ref" d="' + g + '"/><path class="line" d="' + d + '"/>');
      if (v.s) {
        o.push('<path class="line" d="M' + (L + 2) + " " + FOOT + "V" + TOP + '"/>');
        o.push('<text class="lab" x="' + (L + 10) + '" y="' + (TOP + 8) + '" text-anchor="start">' + (vi ? "kim: " + v.s + "% ra ngay" : "needle: " + v.s + "% at once") + "</text>");
      }
      o.push('<text class="lab" x="6" y="15" text-anchor="start">' + (vi ? "E(t), đơn vị 1/τ" : "E(t), in units of 1/τ") + "</text>");
      o.push('<text class="lab" x="' + (R - 4) + '" y="80" text-anchor="end">X = ' + t.num(m.conv, 3) + "</text>");
      o.push('<text class="lab" x="' + (R - 4) + '" y="98" text-anchor="end">' + (vi ? "đường đứt: bình lý tưởng, 0,667" : "dashed line: an ideal tank, 0.667") + "</text>");
      o.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "thời gian, đơn vị τ" : "time, in units of τ") + "</text>");
      return o.join("");
    },
  };
})());
