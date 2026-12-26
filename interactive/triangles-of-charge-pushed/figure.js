/* F7, chapter 3: a flat honeycomb of plus and minus that is pressed or pulled along one of its bonds; see figure.yaml. */
chbFigure("triangles-of-charge-pushed", (function () {
  var W = 400, H = 330;
  function ball(x, y, plus, t) {
    return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="11" fill="' + (plus ? "#1D4ED8" : "#BE123C") + '"/><path d="M' + t.f2(x - 6) + " " + t.f2(y) + "h12" + (plus ? "M" + t.f2(x) + " " + t.f2(y - 6) + "v12" : "") + '" stroke="#fff" stroke-width="2.4"/>';
  }
  function arrow(x, y, u, w, colour, wide, t) {                 // from the point x, y to the point u, w
    var n = Math.hypot(u - x, w - y), a = (u - x) / n, b = (w - y) / n, h = Math.min(2.6 * wide + 2, n), p = u - h * a, q = w - h * b, k = 0.5 * h;
    return '<path d="M' + t.f2(x) + " " + t.f2(y) + "L" + t.f2(p) + " " + t.f2(q) + '" stroke="' + colour + '" stroke-width="' + wide + '"/><path d="M' + t.f2(u) + " " + t.f2(w) + "L" + t.f2(p - k * b) + " " + t.f2(q + k * a) + "L" +
      t.f2(p + k * b) + " " + t.f2(q - k * a) + 'Z" fill="' + colour + '"/>';
  }
  var KEEP = [[-2, 1, 1], [-1, -1, -1], [-1, -1, 1], [-1, 0, -1], [-1, 0, 1], [-1, 1, 1], [0, -2, -1], [0, -1, -1], [0, -1, 1], [0, 0, -1], [0, 0, 1], [0, 1, 1], [1, -2, -1], [1, -1, -1], [1, -1, 1], [1, 0, -1], [1, 0, 1], [1, 1, 1], [2, -2, -1], [2, -1, -1], [2, -1, 1]];
  function left(angle) { return 1 - 2 * Math.cos(angle * Math.PI / 180); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = left(v.angle);
      if (Math.abs(p) < 1e-9) p = 0;
      return { sum: p, say: p > 0 ? "press" : p < 0 ? "pull" : "rest" };
    },
    draw: function (v, m, t) {
      var a = v.angle * Math.PI / 180, c = Math.cos(a), n = Math.sin(a), r = 50, s = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', places = [];
      KEEP.forEach(function (k) { places.push([200 + r * (2 * k[0] + k[1]) * n, 165 - r * (k[1] * (1 + c) + (k[2] < 0 ? 1 : 0)), k[2]]); });
      places.forEach(function (p) {
        places.forEach(function (q) {
          if (p[2] > 0 && q[2] < 0 && Math.abs(Math.hypot(p[0] - q[0], p[1] - q[1]) - r) < 1e-6) s += '<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + '" stroke="#CBD5E1" stroke-width="2.6"/>';
        });
      });
      places.forEach(function (p) { s += ball(p[0], p[1], p[2] > 0, t); });
      [[0, 1], [n, -c], [-n, -c]].forEach(function (d) { s += arrow(200 + 12 * d[0], 165 - 12 * d[1], 200 + 38 * d[0], 165 - 38 * d[1], "#1F2937", 3, t); });
      if (Math.abs(m.sum) > 0.03) places.forEach(function (p) { if (p[2] > 0) s += arrow(p[0] + 17, p[1] + 34 * m.sum, p[0] + 17, p[1] - 34 * m.sum, "#B45309", 4, t); });
      if (m.sum) [1, -1].forEach(function (k) { var x = m.sum > 0 ? 160 : 134, y = m.sum > 0 ? 134 : 160; s += arrow(200, 165 - k * x, 200, 165 - k * y, "#6B7280", 7, t); });
      return s;
    },
  };
})());
