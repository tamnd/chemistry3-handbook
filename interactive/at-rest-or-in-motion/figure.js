/* F7, chapter 9: carbon dioxide in its three patterns with the dipole arrow at each moment; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("at-rest-or-in-motion", (function () {
  var S = chbSpace, W = 440, H = 250, AT = [[0.0, 0.0, 0.0], [0.0, -1.16, 0.0], [0.0, 1.16, 0.0]], STEP = 0.27, MOST = 0.7425;
  var SHAKE = [[[0.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 1.0, 0.0]], [[0.0, 1.0, 0.0], [0.0, -0.375, 0.0], [0.0, -0.375, 0.0]], [[0.0, 0.0, 1.0], [0.0, 0.0, -0.375], [0.0, 0.0, -0.375]]];

  function arrow(p, q, colour, width, t) {                      // an arrow on the page, with its head
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 6 + 1.4 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 0.6 * L * Math.cos(a)) + '" y2="' + t.f2(q[1] - 0.6 * L * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"/>' +
      '<path fill="' + colour + '" d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.45) + "L" + back(-0.45) + 'Z"/>';
  }
  function pull(x, y, dx, dy, t, look) {                        // the dipole arrow with its middle at x, y, or a ring when there is none
    if (Math.hypot(dx, dy) < 2) return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="5" fill="#FFFFFF" stroke="#4338CA" stroke-width="2.4"/>';
    return arrow([x - dx / 2, y - dy / 2], [x + dx / 2, y + dy / 2], look || "#4338CA", 4, t);
  }
  function moved(v) { return AT.map(function (p, i) { return p.map(function (x, n) { return x + STEP * v.swing / 100 * SHAKE[v.pattern - 1][i][n]; }); }); }
  function bond(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function dipole(p, n) { return 100 * (2 * p[0][n] - p[1][n] - p[2][n]) / MOST; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = moved(v), a = [p[1][1] - p[0][1], p[1][2] - p[0][2]], b = [p[2][1] - p[0][1], p[2][2] - p[0][2]];
      return { left: bond(p[1], p[0]), right: bond(p[2], p[0]), bend: Math.atan2(Math.abs(a[0] * b[1] - a[1] * b[0]), a[0] * b[0] + a[1] * b[1]) * 180 / Math.PI,
        along: dipole(p, 1), up: dipole(p, 2), say: v.swing === 0 ? "rest" : v.pattern === 1 ? "dark" : "band" };
    },
    draw: function (v, m, t) {
      var o = { turn: 0, tilt: 0, cx: 220, cy: 100, scale: 92 }, now = moved(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      AT.forEach(function (p) { var a = S.place([p[1], p[2], p[0]], o); out += '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="36" fill="none" stroke="#94A3B8" stroke-dasharray="4 4"/>'; });
      out += S.paint(S.molecule({ atoms: now.map(function (p, i) { return ["COO"[i], p[1], p[2], p[0]]; }), bonds: [[0, 1, 2], [0, 2, 2]] }, o, t.f2));
      return out + pull(220, 206, 0.8 * m.along, -0.7 * m.up, t);
    },
  };
})());
