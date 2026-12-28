/* T6, chapter 11: the temperature along a cooled tube with a reaction that gives heat, for a model reaction. The balances are solved in small steps, and the
   top of the hill is searched inside its step. See figure.yaml. */
chbFigure("bds-wall-on-a-slider", (function () {
  var W = 440, H = 290, L = 46, R = 420, TOP = 36, FOOT = 232, N = 16000, END = 100;
  function slope(T, X, v) {
    var r = 0.010 * Math.exp(-80000 / 8.314462618 * (1 / T - 1 / 350)) * (1 - X);
    return [150 * r - v.cool * (T - v.wall), r];
  }
  function step(s, h, v) {
    var a = slope(s[0], s[1], v), b = slope(s[0] + h / 2 * a[0], s[1] + h / 2 * a[1], v), c = slope(s[0] + h / 2 * b[0], s[1] + h / 2 * b[1], v), d = slope(s[0] + h * c[0], s[1] + h * c[1], v);
    return [s[0] + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]), s[1] + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])];
  }
  function way(v) {
    var s = [v.wall, 0], h = END / N, line = [[0, v.wall]], i, n, top = null, a, b, m;
    for (i = 0; i < N; i++) {
      n = step(s, h, v);
      if (!top && slope(n[0], n[1], v)[0] <= 0) {                              /* the top lies inside this step */
        a = 0;
        b = h;
        while (b - a > 1e-13) {
          m = (a + b) / 2;
          if (slope.apply(null, step(s, m, v).concat([v]))[0] > 0) a = m; else b = m;
        }
        top = [i * h + a, step(s, a, v)[0]];
      }
      s = n;
      if (i % 40 === 39) line.push([(i + 1) * h, s[0]]);
    }
    return { line: line, top: top, end: s };
  }
  function px(s) { return L + (R - L) * s / END; }
  function py(T) { return FOOT - (FOOT - TOP) * (T - 320) / 160; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = way(v), h = w.top[1] - v.wall;
      return { hill: h, second: w.top[0], done: 100 * w.end[1], say: h < 15 ? "low" : h < 45 ? "edge" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = way(v), out = [], d = "", x = px(m.second), y = py(v.wall + m.hill);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [320, 360, 400, 440, 480].forEach(function (T) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(T)) + '" x2="' + R + '" y2="' + t.f2(py(T)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(T) + 4) + '" text-anchor="end">' + T + "</text>");
      });
      [0, 20, 40, 60, 80, 100].forEach(function (s) { out.push('<text class="num" x="' + t.f2(px(s)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + s + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      out.push('<line x1="' + L + '" y1="' + t.f2(py(v.wall)) + '" x2="' + R + '" y2="' + t.f2(py(v.wall)) + '" stroke="#1D4ED8" stroke-width="1.8" stroke-dasharray="6 4"/>');
      w.line.forEach(function (p, i) { d += (i ? "L" : "M") + t.f2(px(p[0])) + " " + t.f2(py(p[1])); });
      out.push('<path fill="none" stroke="#B91C1C" stroke-width="2.6" d="' + d + '"/>');
      out.push('<line x1="' + t.f2(x) + '" y1="' + t.f2(py(v.wall)) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke="#B91C1C" stroke-width="1.4"/>');
      out.push('<circle class="dot" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="5"/>');
      out.push('<text class="lab" x="' + t.f2(x + 12) + '" y="' + t.f2(y - 6) + '" text-anchor="start">' + t.num(m.hill, 1) + " K</text>");
      out.push('<text class="lab" x="6" y="18" text-anchor="start">' + (vi ? "nhiệt độ, K" : "temperature, K") + "</text>");
      out.push('<text class="lab" x="' + R + '" y="' + t.f2(py(v.wall) + 16) + '" text-anchor="end">' + (vi ? "nét đứt: thành ống" : "dashed: the wall") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "số giây trong ống" : "seconds in the tube") + "</text>");
      return out.join("");
    },
  };
})());
