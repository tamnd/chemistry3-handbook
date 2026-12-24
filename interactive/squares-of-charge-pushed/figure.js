/* F7, chapter 3: a flat net of squares with plus and minus in turn, pressed in any direction of its plane; see figure.yaml. */
chbFigure("squares-of-charge-pushed", (function () {
  var W = 400, H = 330;
  function ball(x, y, plus, t) {
    return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="11" fill="' + (plus ? "#1D4ED8" : "#BE123C") + '"/><path d="M' + t.f2(x - 6) + " " + t.f2(y) + "h12" + (plus ? "M" + t.f2(x) + " " + t.f2(y - 6) + "v12" : "") + '" stroke="#fff" stroke-width="2.4"/>';
  }
  function arrow(x, y, u, w, colour, wide, t) {                 // from the point x, y to the point u, w
    var n = Math.hypot(u - x, w - y), a = (u - x) / n, b = (w - y) / n, h = Math.min(2.6 * wide + 2, n), p = u - h * a, q = w - h * b, k = 0.5 * h;
    return '<path d="M' + t.f2(x) + " " + t.f2(y) + "L" + t.f2(p) + " " + t.f2(q) + '" stroke="' + colour + '" stroke-width="' + wide + '"/><path d="M' + t.f2(u) + " " + t.f2(w) + "L" + t.f2(p - k * b) + " " + t.f2(q + k * a) + "L" +
      t.f2(p + k * b) + " " + t.f2(q - k * a) + 'Z" fill="' + colour + '"/>';
  }
  function put(x, y, v) {                                       // where a point of the net goes under the push
    var a = v.way * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), k = v.press / 100, u = (x * s + y * c) * (1 - k), w = (x * c - y * s) * (1 + 0.4 * k);
    return [w * c + u * s, u * c - w * s];
  }
  var NEXT = [[1, 0], [-1, 0], [0, 1], [0, -1]];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = [0, 0];
      NEXT.forEach(function (n) { var q = put(n[0], n[1], v); p = [p[0] + q[0], p[1] + q[1]]; });
      p = Math.hypot(p[0], p[1]);
      return { sum: p < 1e-9 ? 0 : p, say: v.press ? "press" : "rest" };
    },
    draw: function (v, m, t) {
      var i, j, a, b, s = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', r = 46, w = v.way * Math.PI / 180;
      function at(x, y) { var q = put(x, y, v); return [200 + r * q[0], 165 - r * q[1]]; }
      for (i = -2; i <= 2; i++) {
        [[-2, i, 2, i], [i, -2, i, 2]].forEach(function (e) {
          a = at(e[0], e[1]);
          b = at(e[2], e[3]);
          s += '<path d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "L" + t.f2(b[0]) + " " + t.f2(b[1]) + '" stroke="#CBD5E1" stroke-width="2"/>';
        });
      }
      for (i = -2; i <= 2; i++) for (j = -2; j <= 2; j++) { a = at(i, j); s += ball(a[0], a[1], (i + j) % 2 === 0, t); }
      NEXT.forEach(function (n) { a = at(0.27 * n[0], 0.27 * n[1]); b = at(0.74 * n[0], 0.74 * n[1]); s += arrow(a[0], a[1], b[0], b[1], "#1F2937", 3, t); });
      if (v.press) [1, -1].forEach(function (k) { s += arrow(200 + 160 * k * Math.sin(w), 165 - 160 * k * Math.cos(w), 200 + 134 * k * Math.sin(w), 165 - 134 * k * Math.cos(w), "#6B7280", 7, t); });
      return s;
    },
  };
})());
