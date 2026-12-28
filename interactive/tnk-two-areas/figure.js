/* T6, chapter 1: the rectangle of a tank and the area of a tube on one curve, for a chosen conversion and order. */
chbFigure("tnk-two-areas", (function () {
  var W = 440, H = 290, L = 44, R = 424, FOOT = 240, TOP = 30, HIGH = 10;

  function px(x) { return L + (R - L) * x; }
  function py(y) { return FOOT - (FOOT - TOP) * Math.min(y, HIGH) / HIGH; }
  function f(n, x) { return Math.pow(1 - x, -n); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x / 100, tank = x * f(v.n, x), tube = v.n === 1 ? -Math.log(1 - x) : (1 - Math.pow(1 - x, 1 - v.n)) / (1 - v.n), q = tank / tube;
      return { tank: tank, tube: tube, ratio: q, say: v.n === 0 ? "same" : q < 1.5 ? "near" : q < 5 ? "more" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, y, d = "", c = "", X = v.x / 100, top = f(v.n, X);
      [0, 2, 4, 6, 8, 10].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [0, 20, 40, 60, 80, 100].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y / 100)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (i = 1; i <= 24; i++) {                                              /* the tube: thin upright strokes below the curve */
        x = X * (i - 0.5) / 24;
        d += "M" + t.f2(px(x)) + " " + FOOT + "V" + t.f2(py(f(v.n, x)));
      }
      out.push('<path class="path" d="' + d + '"/>');
      for (i = 0; i <= 200; i++) {
        x = 0.995 * i / 200;
        y = f(v.n, x);
        if (y > HIGH) break;
        c += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(y));
      }
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/><path class="line" d="' + c + '"/>');
      d = "M" + L + " " + FOOT + (top > HIGH ? "V" + (TOP - 8) + "M" + t.f2(px(X)) + " " + (TOP - 8) : "V" + t.f2(py(top)) + "H" + t.f2(px(X))) + "V" + FOOT + "Z";
      out.push('<path class="ref" d="' + d + '"/>');
      if (top <= HIGH) out.push('<circle class="dot" r="5" cx="' + t.f2(px(X)) + '" cy="' + t.f2(py(top)) + '"/>');
      out.push('<text class="lab" x="6" y="15" text-anchor="start">' + (vi ? "c₀/r, so với lúc đầu" : "c₀/r, start = 1") + "</text>");
      if (top > HIGH) out.push('<text class="lab" x="' + R + '" y="15" text-anchor="end">' + (vi ? "khối còn cao hơn hình" : "the block is higher than the picture") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "độ chuyển hoá, %" : "conversion, %") + "</text>");
      return out.join("");
    },
  };
})());
