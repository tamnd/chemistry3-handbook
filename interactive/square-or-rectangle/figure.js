/* F7, chapter 12: a ring of four carbon atoms between two rectangles, with a quarter turn; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("square-or-rectangle", (function () {
  var S = chbSpace, W = 400, H = 290;
  function half(q) { return [1 - 0.16 * q, 1 + 0.16 * q]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "go" },
    model: function (v) {
      return { left: v.q === 0 ? 16 : 8, level: 100 * half(v.q)[0], upright: 100 * half(v.q)[1], say: v.go === 0 ? (v.q === 0 ? "square" : "rectangle") : v.go < 90 ? "way" : v.q === 0 ? "fits" : "other" };
    },
    draw: function (v, m, t) {
      var h = half(v.q), c = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(function (s) { return [78 * s[0] * h[0], 78 * s[1] * h[1]]; }), a = v.go * Math.PI / 180, pieces = [];
      var now = c.map(function (p) { return [200 + p[0] * Math.cos(a) + p[1] * Math.sin(a), 145 - p[0] * Math.sin(a) + p[1] * Math.cos(a)]; });
      c.forEach(function (p, i) {
        var q = now[i], r = now[(i + 1) % 4], n = Math.hypot(r[0] - q[0], r[1] - q[1]), u = [-(r[1] - q[1]) / n, (r[0] - q[0]) / n], d = i % 2 ? -v.q : v.q;
        function bond(k, w) { return '<line x1="' + t.f2(q[0] + k * u[0]) + '" y1="' + t.f2(q[1] + k * u[1]) + '" x2="' + t.f2(r[0] + k * u[0]) + '" y2="' + t.f2(r[1] + k * u[1]) + '" stroke="#334155" stroke-width="' + t.f2(w) + '"/>'; }
        pieces.push({ z: -5, svg: '<circle cx="' + t.f2(200 + p[0]) + '" cy="' + t.f2(145 + p[1]) + '" r="21" fill="none" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="5 4"/>' });
        pieces.push({ z: 0, svg: d > 0 ? bond(3.4, 2.6) + bond(-3.4, 2.6 * d) : v.q === 0 ? bond(0, 4) : bond(0, 2.6) });
        pieces.push({ z: 5, svg: '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="16" fill="#475569" stroke="#fff" stroke-width="1.5"/>' }, { z: 95, svg: '<text x="' + t.f2(q[0]) + '" y="' + t.f2(q[1] + 5) + '" text-anchor="middle" fill="#fff" font-family="sans-serif" font-size="14" font-weight="600">C</text>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
