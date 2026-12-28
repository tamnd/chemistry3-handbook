/* T6, chapter 7: the F curve of a tank with a short cut and a dead part, beside a healthy tank. Time in units of the space time. */
chbFigure("rtd-what-is-wrong", (function () {
  var W = 440, H = 290, L = 40, R = 424, FOOT = 236, TOP = 34, END = 4;

  function px(x) { return L + (R - L) * x / END; }
  function py(y) { return FOOT - (FOOT - TOP) * y; }
  function f(s, d, x) { return s + (1 - s) * (1 - Math.exp(-x * (1 - s) / (1 - d))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.s / 100, d = v.d / 100;
      return { first: s, mean: 1 - d, one: 100 * f(s, d, 1), say: s === 0 ? (d === 0 ? "well" : "dead") : d === 0 ? "short" : s === d ? "hide" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, a = "", b = "", g = "", s = v.s / 100, d = v.d / 100;
      [0, 0.5, 1].forEach(function (y) {
        o.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        o.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, y % 1 ? 1 : 0) + "</text>");
      });
      [0, 1, 2, 3, 4].forEach(function (y) { o.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (x = 0.02; x < END; x += 0.04) g += "M" + t.f2(px(x)) + " " + t.f2(py(1)) + "V" + t.f2(py(f(s, d, x)));
      for (i = 0; i <= 100; i++) {
        x = END * i / 100;
        a += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(f(0, 0, x)));
        b += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(f(s, d, x)));
      }
      o.push('<path class="path" d="' + g + '"/><path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 8) + '"/><path class="ref" d="' + a + '"/><path class="line" d="' + b + '"/>');
      o.push('<circle class="dot" r="5" cx="' + L + '" cy="' + t.f2(py(s)) + '"/>');
      o.push('<text class="lab" x="6" y="15" text-anchor="start">F(t)</text>');
      o.push('<text class="lab" x="' + (R - 4) + '" y="' + (FOOT - 12) + '" text-anchor="end">' + (vi ? "đường đứt: bình khoẻ" : "dashed line: a healthy tank") + "</text>");
      o.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "thời gian, đơn vị τ" : "time, in units of τ") + "</text>");
      return o.join("");
    },
  };
})());
