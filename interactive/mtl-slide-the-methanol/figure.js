/* T4, chapter 12: the share of the carbon that is methanol at equilibrium, for a chosen pressure, temperature and carbon oxide. */
chbFigure("mtl-slide-the-methanol", (function () {
  var W = 440, H = 290, L = 44, R = 416, FOOT = 236, TOP = 44, T0 = 150, T1 = 350;
  var HEAT = [-90140, -48970], ENTROPY = [-219.22, -177.15], CAPACITY = [-42.87, -46.10];   /* from CO, from CO2, at 25 °C */

  function px(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function py(x) { return FOOT - (FOOT - TOP) * x; }
  function k(c, g) {
    var t = c + 273.15, d = CAPACITY[g];
    return Math.exp(-(HEAT[g] + d * (t - 298.15) - t * (ENTROPY[g] + d * Math.log(t / 298.15))) / (8.314462618 * t));
  }
  function share(c, p, g) {
    var a = 0, b = 1, i, x, kk = k(c, g) * p * p, gap;
    for (i = 0; i < 60; i++) {
      x = (a + b) / 2;
      gap = g ? x * x * Math.pow(4 - 2 * x, 2) - kk * (1 - x) * Math.pow(3 - 3 * x, 3) : x * Math.pow(3 - 2 * x, 2) - kk * (1 - x) * Math.pow(2 - 2 * x, 2);
      if (gap < 0) a = x; else b = x;
    }
    return (a + b) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = 100 * share(v.t, v.p, v.g);
      return { share: x, left: 100 - x, say: x > 200 / 3 ? "far" : v.g ? "water" : x < 25 ? "little" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, c, a = "", b = "", x = m.share / 100;
      [0, 20, 40, 60, 80, 100].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y / 100)) + '" x2="' + R + '" y2="' + t.f2(py(y / 100)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y / 100) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [150, 200, 250, 300, 350].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      for (i = 0; i <= 50; i++) {
        c = T0 + (T1 - T0) * i / 50;
        a += (i ? "L" : "M") + t.f2(px(c)) + " " + t.f2(py(share(c, v.p, v.g)));
        b += (i ? "L" : "M") + t.f2(px(c)) + " " + t.f2(py(share(c, 50, 0)));
      }
      out.push('<path class="muted" d="' + b + '" fill="none"/><path class="line" d="' + a + '"/>');
      out.push('<path class="ref" d="M' + t.f2(px(v.t)) + " " + FOOT + "V" + t.f2(py(x)) + "H" + L + '"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(px(v.t)) + '" cy="' + t.f2(py(x)) + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "thành methanol, %" : "in methanol, %") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      out.push('<line class="line" x1="160" y1="16" x2="180" y2="16"/><text class="lab" x="186" y="20" text-anchor="start">' + (vi ? "của bạn" : "yours") + "</text>");
      out.push('<line class="muted" x1="260" y1="16" x2="280" y2="16"/><text class="lab" x="286" y="20" text-anchor="start">' + (vi ? "từ CO, 50 bar" : "from CO, 50 bar") + "</text>");
      return out.join("");
    },
  };
})());
