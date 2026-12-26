/* Q1, chapter 14: an s and a p orbital turned into each other, and the sum of their densities; see figure.yaml. */
chbFigure("turn-the-orbitals", (function () {
  var W = 460, H = 210, BLUE = "#2563EB", ORANGE = "#EA580C", PURPLE = "#6D28D9", SPAN = 5.4, N = 46, SIDE = 138, TOP = 45;
  function s(z, x) { var r = Math.sqrt(z * z + x * x); return r * Math.exp(-r) / Math.sqrt(3 * Math.PI); }
  function p(z, x) { return z * Math.exp(-Math.sqrt(z * z + x * x)) / Math.sqrt(Math.PI); }
  var PEAK = p(1, 0);
  function text(c, x, y, t) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + t + "</text>"; }
  function step(v) { v = Math.abs(v); return v > 0.6 ? 3 : v > 0.3 ? 2 : v > 0.1 ? 1 : 0; }
  function map(x0, f, plus, minus) {
    var d = SIDE / N, out = "", i, j, k, from, now, z, x;
    for (j = 0; j < N; j++) {
      x = SPAN * (1 - 2 * (j + 0.5) / N); from = 0; now = null;
      for (i = 0; i <= N; i++) {
        if (i < N) { z = SPAN * (2 * (i + 0.5) / N - 1); k = f(z, x); k = (k < 0 ? -1 : 1) * step(k); } else { k = null; }
        if (k !== now) {
          if (now) out += '<rect x="' + (x0 + from * d).toFixed(1) + '" y="' + (TOP + j * d).toFixed(1) + '" width="' + ((i - from) * d).toFixed(1) + '" height="' + (d + 0.3).toFixed(1) + '" fill="' + (now > 0 ? plus : minus) + '" fill-opacity="' + [0, 0.22, 0.45, 0.75][Math.abs(now)] + '"/>';
          from = i; now = k;
        }
      }
    }
    return out;
  }
  function mark(x0) {
    var x = x0 + SIDE * (0.5 + 0.75 / SPAN), y = TOP + SIDE / 2;
    return '<circle class="axis" fill="none" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="4"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = v.angle * Math.PI / 180, a = Math.cos(t) * s(1.5, 0) + Math.sin(t) * p(1.5, 0), b = Math.cos(t) * p(1.5, 0) - Math.sin(t) * s(1.5, 0);
      return { s: 100 * Math.cos(t) * Math.cos(t), one: 1000 * a * a, two: 1000 * b * b, both: 1000 * (a * a + b * b),
        say: v.angle < 0.5 ? "start" : v.angle > 89.5 ? "end" : Math.abs(v.angle - 45) < 0.5 ? "equal" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = v.angle * Math.PI / 180, c = Math.cos(a), d = Math.sin(a), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = [8, 160, 314];
      out += map(x[0], function (z, y) { return (c * s(z, y) + d * p(z, y)) / PEAK; }, BLUE, ORANGE);
      out += map(x[1], function (z, y) { return (c * p(z, y) - d * s(z, y)) / PEAK; }, BLUE, ORANGE);
      out += map(x[2], function (z, y) { var q = s(z, y), r = p(z, y); return (q * q + r * r) / (PEAK * PEAK * 4 / 3); }, PURPLE, PURPLE);
      out += mark(x[0]) + mark(x[1]) + mark(x[2]);
      out += text("num", x[0] + SIDE / 2, 24, vi ? "orbital thứ nhất" : "first orbital") + text("num", x[1] + SIDE / 2, 24, vi ? "orbital thứ hai" : "second orbital");
      out += text("num", x[2] + SIDE / 2, 24, vi ? "cả hai mật độ" : "both densities");
      out += text("num", x[1] + SIDE / 2, 203, vi ? "xanh: dấu +, cam: dấu −" : "blue: sign +, orange: sign −");
      return out;
    },
  };
})());
