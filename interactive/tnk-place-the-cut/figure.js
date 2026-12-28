/* T6, chapter 1: the cut between a tank and a tube on a curve with a valley, moved by hand. */
chbFigure("tnk-place-the-cut", (function () {
  var W = 440, H = 290, L = 44, R = 424, FOOT = 240, TOP = 30, HIGH = 14, B = 0.01;

  function px(x) { return L + (R - L) * x; }
  function py(y) { return FOOT - (FOOT - TOP) * Math.min(y, HIGH) / HIGH; }
  function f(x) { return 1 / ((1 - x) * (B + (1 - B) * x)); }
  function sum(x) { return Math.log((B + (1 - B) * x) / (B * (1 - x))); }     /* area under f from 0 to x */
  function both(c, e) { return c * f(c) + sum(e) - sum(c); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = v.e / 100, c = Math.min(v.c, v.e) / 100, tank = c * f(c), tube = sum(e) - sum(c), best = Infinity, i;
      for (i = 0; i <= v.e; i++) best = Math.min(best, both(i / 100, e));
      return { tank: tank, tube: tube, sum: tank + tube, say: v.c === 0 ? "tube" : v.c >= v.e ? "tank" : tank + tube <= 1.03 * best ? "best" : "cut" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, d = "", s = "", on = false, e = v.e / 100, c = Math.min(v.c, v.e) / 100, top = f(c);
      [0, 4, 8, 12].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [0, 20, 40, 60, 80, 100].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y / 100)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (x = c + 0.0075; x < e; x += 0.015) s += "M" + t.f2(px(x)) + " " + FOOT + "V" + t.f2(py(f(x)));
      if (s) out.push('<path class="path" d="' + s + '"/>');
      for (i = 0; i <= 300; i++) {
        x = i / 300;
        if (x === 1 || f(x) > HIGH) { on = false; continue; }
        d += (on ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(f(x)));
        on = true;
      }
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/><path class="line" d="' + d + '"/>');
      if (c > 0) out.push('<path class="ref" d="M' + L + " " + FOOT + (top > HIGH ? "V" + (TOP - 8) + "M" + t.f2(px(c)) + " " + (TOP - 8) : "V" + t.f2(py(top)) + "H" + t.f2(px(c))) + "V" + FOOT + 'Z"/>');
      if (top <= HIGH) out.push('<circle class="dot" r="5" cx="' + t.f2(px(c)) + '" cy="' + t.f2(py(top)) + '"/>');
      out.push('<text class="lab" x="6" y="15" text-anchor="start">' + (vi ? "c₀/r, đơn vị 1/(kC)" : "c₀/r, in units of 1/(kC)") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "độ chuyển hoá, %" : "conversion, %") + "</text>");
      return out.join("");
    },
  };
})());
