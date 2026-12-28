/* T4, chapter 6: how much sulfur dioxide becomes trioxide at equilibrium, for a gas with chosen shares and at a chosen temperature. */
chbFigure("cnt-move-the-gas", (function () {
  var W = 440, H = 290, L = 44, R = 350, FOOT = 236, TOP = 44, T0 = 400, T1 = 700;

  function px(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function py(x) { return FOOT - (FOOT - TOP) * x; }
  function k(c) {                                                             /* 1 bar, enthalpy and entropy at 25 °C with heat capacities */
    var t = c + 273.15, d = -3.875;
    return Math.exp(-(-98890 + d * (t - 298.15) - t * (-94.03 + d * Math.log(t / 298.15))) / (8.314462618 * t));
  }
  function share(c, s, o) {
    var a = 0, b = 1, i, m, kk = k(c);
    for (i = 0; i < 60; i++) {
      m = (a + b) / 2;
      if (m / ((1 - m) * Math.sqrt((o - s * m / 2) / (1 - s * m / 2))) < kk) a = m; else b = m;
    }
    return (a + b) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.o / v.s;
      return { conversion: 100 * share(v.t, v.s / 100, v.o / 100), ratio: r, say: r < 0.75 ? "little" : r > 2 ? "much" : "usual" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, c, a = "", b = "", x = m.conversion / 100;
      [0, 20, 40, 60, 80, 100].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y / 100)) + '" x2="' + R + '" y2="' + t.f2(py(y / 100)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y / 100) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [400, 500, 600, 700].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      for (i = 0; i <= 50; i++) {
        c = T0 + (T1 - T0) * i / 50;
        a += (i ? "L" : "M") + t.f2(px(c)) + " " + t.f2(py(share(c, v.s / 100, v.o / 100)));
        b += (i ? "L" : "M") + t.f2(px(c)) + " " + t.f2(py(share(c, 0.10, 0.11)));
      }
      out.push('<path class="muted" d="' + b + '" fill="none"/><path class="line" d="' + a + '"/>');
      out.push('<path class="ref" d="M' + t.f2(px(v.t)) + " " + FOOT + "V" + t.f2(py(x)) + "H" + L + '"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(px(v.t)) + '" cy="' + t.f2(py(x)) + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "độ chuyển hoá, %" : "conversion, %") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      out.push('<line class="line" x1="180" y1="16" x2="200" y2="16"/><text class="lab" x="206" y="20" text-anchor="start">' + (vi ? "khí của bạn" : "your gas") + "</text>");
      out.push('<line class="muted" x1="300" y1="16" x2="320" y2="16"/><text class="lab" x="326" y="20" text-anchor="start">10 % / 11 %</text>');
      return out.join("");
    },
  };
})());
