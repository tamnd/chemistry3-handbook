/* T4, chapter 6: four beds and three coolers on the map, for chosen temperatures in front of each bed. */
chbFigure("cnt-build-the-stairs", (function () {
  var W = 440, H = 290, L = 44, R = 300, FOOT = 236, TOP = 44, T0 = 400, T1 = 700, SLOPE = 0.10 * 98890 / 33;

  function px(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function py(x) { return FOOT - (FOOT - TOP) * x; }
  function k(c) {
    var t = c + 273.15, d = -3.875;
    return Math.exp(-(-98890 + d * (t - 298.15) - t * (-94.03 + d * Math.log(t / 298.15))) / (8.314462618 * t));
  }
  function above(c, x) {                                                      /* is this point above the curve of equilibrium? */
    return x / ((1 - x) * Math.sqrt((0.11 - 0.05 * x) / (1 - 0.05 * x))) > k(c);
  }
  function halve(f) {
    var a = 0, b = 1, i, m;
    for (i = 0; i < 60; i++) { m = (a + b) / 2; if (f(m)) b = m; else a = m; }
    return (a + b) / 2;
  }
  function stairs(v) {
    var x = 0;
    return [v.a, v.b, v.c, v.d].map(function (t) {
      var y = above(t, x) ? x : Math.max(x, halve(function (m) { return above(t + SLOPE * (m - x), m); })), s = [t, x, t + SLOPE * (y - x), y];
      x = y;
      return s;
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = stairs(v), end = 100 * s[3][3], hot = Math.max(s[0][2], s[1][2], s[2][2], s[3][2]);
      return { end: end, left: 100 - end, hot: hot, say: hot > 620 ? "hot" : end >= 98 ? "good" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, c, a = "", up = "", back = "", s = stairs(v);
      [0, 20, 40, 60, 80, 100].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y / 100)) + '" x2="' + R + '" y2="' + t.f2(py(y / 100)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y / 100) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [400, 500, 600, 700].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      for (i = 0; i <= 50; i++) {
        c = T0 + (T1 - T0) * i / 50;
        a += (i ? "L" : "M") + t.f2(px(c)) + " " + t.f2(py(halve(function (x) { return above(c, x); })));
      }
      out.push('<path class="line" d="' + a + '"/>');
      s.forEach(function (b, n) {
        up += "M" + t.f2(px(b[0])) + " " + t.f2(py(b[1])) + "L" + t.f2(px(b[2])) + " " + t.f2(py(b[3]));
        if (n) back += "M" + t.f2(px(s[n - 1][2])) + " " + t.f2(py(b[1])) + "H" + t.f2(px(b[0]));
      });
      out.push('<path class="ref" d="' + back + '"/><path class="path" d="' + up + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(s[3][2])) + '" cy="' + t.f2(py(s[3][3])) + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "độ chuyển hóa, %" : "conversion, %") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      out.push('<text class="lab" x="326" y="62" text-anchor="start">' + (vi ? "tầng" : "bed") + '</text><text class="lab" x="390" y="62" text-anchor="end">' + (vi ? "ra, °C" : "out, °C") + '</text><text class="lab" x="432" y="62" text-anchor="end">%</text>');
      s.forEach(function (b, n) {
        var y = 86 + 22 * n;
        out.push('<text class="num" x="334" y="' + y + '" text-anchor="start">' + (n + 1) + '</text><text class="num" x="390" y="' + y + '" text-anchor="end">' + t.num(b[2], 0) + '</text><text class="num" x="432" y="' + y + '" text-anchor="end">' + t.num(100 * b[3], 1) + "</text>");
      });
      return out.join("");
    },
  };
})());
