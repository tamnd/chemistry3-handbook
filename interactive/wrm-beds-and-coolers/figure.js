/* T6, chapter 4: up to four beds with coolers between them on the map of the water-gas shift. See figure.yaml. */
chbFigure("wrm-beds-and-coolers", (function () {
  var W = 440, H = 290, L = 48, R = 400, FOOT = 236, TOP = 48, T0 = 200, T1 = 550, GAS = 8.314462618;

  function px(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function py(x) { return FOOT - (FOOT - TOP) * x; }
  function k(c) {                                                             /* the constant of the shift, from the tables of T4 */
    var T = c + 273.15, u = 0.29815, v = T / 1000, A = 2.403938, B = 30.894899, C = -33.106645, D = 10.381294, E = -0.508356;
    var q = 1000 * (A * (v - u) + B * (v * v - u * u) / 2 + C * (v * v * v - u * u * u) / 3 + D * (Math.pow(v, 4) - Math.pow(u, 4)) / 4 - E * (1 / v - 1 / u));
    var s = A * Math.log(v / u) + B * (v - u) + C * (v * v - u * u) / 2 + D * (v * v * v - u * u * u) / 3 - E * (1 / (v * v) - 1 / (u * u)) / 2;
    return Math.exp(-(-41170.0 + q - T * ((-42.07) + s)) / (GAS * T));
  }
  function halve(f) {
    var a = 0, b = 1, i, m;
    for (i = 0; i < 60; i++) { m = (a + b) / 2; if (f(m)) b = m; else a = m; }
    return (a + b) / 2;
  }
  function far(c) {
    var q = k(c);
    return halve(function (x) { return x * x >= q * (1 - x) * (3 - x); });
  }
  function stairs(v) {
    var x = 0, s = [], i, u, y;
    for (i = 0; i < v.n; i++) {
      u = i ? v.w : v.u;
      if (x >= far(u)) continue;
      y = halve(function (z) { return z >= x && z >= far(u + 120 * (z - x)); });
      s.push([u, x, u + 120 * (y - x), y]);
      x = y;
    }
    return s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = stairs(v), left = 100 * (1 - s[s.length - 1][3]), hot = 0, cooled = 0;
      s.forEach(function (b, i) { hot = Math.max(hot, b[2]); if (i) cooled += s[i - 1][2] - b[0]; });
      return { left: left, hot: hot, cooled: cooled, say: v.n === 1 ? "alone" : left < 1 ? "little" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, c, a = "", up = "", back = "", s = stairs(v), e = s[s.length - 1];
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, 1) + "</text>");
      });
      [200, 300, 400, 500].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 10) + '"/>');
      for (i = 0; i <= 50; i++) {
        c = T0 + (T1 - T0) * i / 50;
        a += (i ? "L" : "M") + t.f2(px(c)) + " " + t.f2(py(far(c)));
      }
      out.push('<path class="line" d="' + a + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "độ chuyển hóa" : "conversion") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      s.forEach(function (b, n) {
        up += "M" + t.f2(px(b[0])) + " " + t.f2(py(b[1])) + "L" + t.f2(px(b[2])) + " " + t.f2(py(b[3]));
        if (n) back += "M" + t.f2(px(s[n - 1][2])) + " " + t.f2(py(b[1])) + "H" + t.f2(px(b[0]));
      });
      out.push('<path class="ref" d="' + back + '"/><path class="path" d="' + up + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(e[2])) + '" cy="' + t.f2(py(e[3])) + '"/>');
      return out.join("");
    },
  };
})());
