/* S14, chapter 10: a flat net of 40 molecules that melts from the right. The molecules of the melt start at places without order and
   are pushed apart until they lie evenly. The still picture is figs/S14/s14-10-melt-the-net.py, with the same sizes. */
chbFigure("melt-the-net", (function () {
  var W = 420, H = 330, D = 0.54, WIDE = 3.55, SCALE = 62, LEFT = 100, FOOT = 306, SMALLER = 0.84, ALL = 40;
  var NET = [];
  for (var i = 0; i < 4; i++) for (var side = 0; side < 2; side++) for (var j = 0; j < 5; j++) {
    NET.push([0.25 + 1.5 * D * i + D * side, 0.3 + Math.sqrt(3) * D * (j + (i % 2) / 2)]);
  }
  var FULL = Math.max.apply(null, NET.map(function (p) { return p[1]; })) + 0.2;

  // A number between 0 and 1 that is the same each time for the same n.
  function chance(n) { var x = Math.sin(12.9898 * n + 4.1) * 43758.5453; return x - Math.floor(x); }

  function spread(n, x0, y0, x1, y1) {
    var p = [], apart = Math.sqrt((x1 - x0) * (y1 - y0) / n / 0.866), k, a, b;
    for (k = 0; k < n; k++) p.push([x0 + (x1 - x0) * chance(2 * k + 1), y0 + (y1 - y0) * chance(2 * k + 2)]);
    for (k = 0; k < 400; k++) for (a = 0; a < n; a++) {
      var push = [0, 0];
      for (b = 0; b < n; b++) {
        var dx = p[a][0] - p[b][0], dy = p[a][1] - p[b][1], r = Math.hypot(dx, dy);
        if (b !== a && r < apart && r > 1e-9) { push[0] += dx / r * (apart - r); push[1] += dy / r * (apart - r); }
      }
      p[a] = [Math.min(x1, Math.max(x0, p[a][0] + 0.3 * push[0])), Math.min(y1, Math.max(y0, p[a][1] + 0.3 * push[1]))];
    }
    return p;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = v.melted / ALL;
      return { room: (1 - share) / 0.9167 + share / 0.99984, molecules: NET.length, say: !v.melted ? "ice" : v.melted === ALL ? "water" : "both" };
    },
    draw: function (v, m, t) {
      var solid = NET.slice(0, ALL - v.melted), edge = solid.length ? solid[solid.length - 1][0] + 0.25 : 0, high = FULL * SMALLER;
      if (!v.melted) edge = WIDE;
      var wet = v.melted ? spread(v.melted, edge + 0.17, 0.17, WIDE - 0.17, high - 0.17) : [];
      function x(a) { return t.f2(LEFT + SCALE * a); }
      function y(b) { return t.f2(FOOT - SCALE * b); }
      function ground(a, b, h, colour) {
        return b > a ? '<rect x="' + x(a) + '" y="' + y(h) + '" width="' + t.f2(SCALE * (b - a)) + '" height="' + t.f2(SCALE * h) + '" fill="' + colour + '" fill-opacity="0.22"/>' : "";
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + ground(0, edge, FULL, "#5FA8C9") + ground(edge, WIDE, high, "#1D4ED8");
      if (v.melted) out += '<path class="line" opacity="0.5" stroke-dasharray="5 4" d="M' + x(0) + " " + y(FULL) + "H" + x(WIDE) + '"/>';
      solid.forEach(function (p, a) {
        for (var b = 0; b < a; b++) {
          var q = solid[b], d = Math.hypot(p[0] - q[0], p[1] - q[1]);
          if (d > 1.02 * D) continue;
          out += '<path class="path" stroke-dasharray="0.1 5" stroke-linecap="round" d="M' + x(q[0] + 0.33 * (p[0] - q[0])) + " " + y(q[1] + 0.33 * (p[1] - q[1])) + "L" + x(p[0] + 0.3 * (q[0] - p[0])) + " " + y(p[1] + 0.3 * (q[1] - p[1])) + '"/>';
        }
      });
      solid.concat(wet).forEach(function (p) { out += '<circle class="atom" fill="#C30503" cx="' + x(p[0]) + '" cy="' + y(p[1]) + '" r="9.3"/>'; });
      return out + '<path class="line" d="M' + x(0) + " 10V" + FOOT + "H" + x(WIDE) + 'V10"/>';
    },
  };
})());
