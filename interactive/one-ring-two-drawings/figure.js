/* S14, chapter 7: the two drawings of benzene, each with three short and three long sides, and between them the measured ring.
   A slider moves the drawings over the ring. The differences are five times too large, as in the still picture
   figs/S14/s14-07-one-ring-two-drawings.py. */
chbFigure("one-ring-two-drawings", (function () {
  var W = 420, H = 220, X = W / 2, Y = H / 2 - 8, K = 0.44, SHORT = 133.9, LONG = 153.6, REAL = 139.7, FAR = 136;

  function drawn(d) { return K * (REAL + 5 * (d - REAL)); }

  // A ring with angles of 120 degrees and the sides one, two, one, two ... around the point x, Y.
  function ring(x, one, two) {
    var p = [[0, 0]], way = Math.PI / 6, k, mx = 0, my = 0;
    for (k = 0; k < 5; k++) {
      var s = k % 2 ? two : one;
      p.push([p[k][0] + s * Math.cos(way), p[k][1] + s * Math.sin(way)]);
      way += Math.PI / 3;
    }
    p.forEach(function (q) { mx += q[0] / 6; my += q[1] / 6; });
    return p.map(function (q) { return [q[0] - mx + x, q[1] - my + Y]; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { short: SHORT, long: LONG, real: REAL, say: v.push === 0 ? "start" : v.push < 100 ? "way" : "over" };
    },
    draw: function (v, m, t) {
      var f = t.f2, vi = t.lang === "vi", far = FAR * (1 - v.push / 100), a = drawn(SHORT), b = drawn(LONG), r = K * REAL;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function put(p, cls) { return '<path class="' + cls + '" d="M' + p.map(function (q) { return f(q[0]) + " " + f(q[1]); }).join("L") + 'Z"/>'; }
      [[X - far, a, b, 0], [X + far, b, a, 1]].forEach(function (d) {
        var p = ring(d[0], d[1], d[2]);
        out.push(put(p, "line"));
        for (var k = d[3]; k < 6; k += 2) {
          var q = [p[k], p[(k + 1) % 6]].map(function (c) { return [d[0] + 0.84 * (c[0] - d[0]), Y + 0.84 * (c[1] - Y)]; });
          out.push('<path class="line" d="M' + f(q[0][0]) + " " + f(q[0][1]) + "L" + f(q[1][0]) + " " + f(q[1][1]) + '"/>');
        }
      });
      out.push(put(ring(X, r, r), "path"), '<circle class="path" cx="' + X + '" cy="' + Y + '" r="' + f(0.6 * r) + '"/>');
      if (far > 90) out.push('<text class="lab" x="' + f(X - far) + '" y="' + (H - 12) + '" text-anchor="middle">' + (vi ? "hình vẽ 1" : "drawing 1") + "</text>",
        '<text class="lab" x="' + f(X + far) + '" y="' + (H - 12) + '" text-anchor="middle">' + (vi ? "hình vẽ 2" : "drawing 2") + "</text>");
      out.push('<text class="lab" x="' + X + '" y="' + (H - 12) + '" text-anchor="middle">' + (vi ? "phân tử" : "the molecule") + "</text>");
      return out.join("");
    },
  };
})());
