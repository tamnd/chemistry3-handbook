/* T6, chapter 4: where one bed without cooling comes to, for a chosen inlet and amount of catalyst. See figure.yaml. */
chbFigure("wrm-start-colder", (function () {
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
  function rate(c, x) {
    return Math.exp(-80000 / GAS * (1 / (c + 273.15) - 1 / 573.15)) * ((1 - x) * (3 - x) - x * x / k(c)) / 3;
  }
  function run(u, a) {
    var x = 0, h = a / 3000, i, p, q, r, out = [0], f = function (y) { return rate(u + 120 * y, y); };
    for (i = 0; i < 3000; i++) {
      p = f(x); q = f(x + h * p / 2); r = f(x + h * q / 2);
      x += h * (p + 2 * q + 2 * r + f(x + h * r)) / 6;
      if (i % 150 === 149) out.push(x);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = run(v.u, v.a)[20], e = halve(function (y) { return y >= far(v.u + 120 * y); });
      return { x: 100 * x, out: v.u + 120 * x, end: 100 * e, say: e - x < 0.005 ? "ends" : x < 0.5 ? "sleeps" : "climbs" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, c, a = "";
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
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "độ chuyển hoá" : "conversion") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      out.push('<path class="ref" d="M' + t.f2(px(v.u)) + " " + FOOT + "L" + t.f2(px(v.u + 1.2 * m.end)) + " " + t.f2(py(m.end / 100)) + '"/>');
      out.push('<path class="path" d="M' + t.f2(px(v.u)) + " " + FOOT + "L" + t.f2(px(m.out)) + " " + t.f2(py(m.x / 100)) + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(m.out)) + '" cy="' + t.f2(py(m.x / 100)) + '"/>');
      return out.join("");
    },
  };
})());
