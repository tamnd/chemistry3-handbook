/* F7, chapter 1: a cube that turns about one of its thirteen axes, inside a pale cube that stays; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("axes-of-the-cube", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", AXES = [[0, 1, 0, 4], [1, 0, 0, 4], [0, 0, 1, 4], [1, 1, 1, 3], [-1, 1, 1, 3], [1, 1, -1, 3], [-1, 1, -1, 3],
    [1, 0, 1, 2], [1, 0, -1, 2], [1, 1, 0, 2], [-1, 1, 0, 2], [0, 1, 1, 2], [0, 1, -1, 2]], CORNERS = [];
  [-1, 1].forEach(function (x) { [-1, 1].forEach(function (y) { [-1, 1].forEach(function (z) { CORNERS.push([x, y, z]); }); }); });

  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function far(p, places) {                                     // the distance from a point to the nearest of the places
    return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
  }
  function cube(half, o, t) {                                   // the twelve edges of a box
    var out = [];
    [0, 1, 2].forEach(function (i) {
      [[-1, -1], [-1, 1], [1, -1], [1, 1]].forEach(function (s) {
        var p = [0, 0, 0], q;
        p[(i + 1) % 3] = s[0] * half[(i + 1) % 3];
        p[(i + 2) % 3] = s[1] * half[(i + 2) % 3];
        q = p.slice();
        p[i] = -half[i];
        q[i] = half[i];
        out = out.concat(seg(p, q, o, t, 'stroke="#94A3B8" stroke-width="1.3"'));
      });
    });
    return out;
  }
  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var w = AXES[v.pick - 1], gap = Math.max.apply(null, CORNERS.map(function (p) { return far(about(p, w, v.by), CORNERS); }));
      if (gap < 1e-9) gap = 0;
      return { order: w[3], gap: gap, say: v.by % 360 === 0 ? "nothing" : gap === 0 ? "move" : "wrong" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 58 }, w = AXES[v.pick - 1], now = CORNERS.map(function (p) { return about(p, w, v.by); });
      var n = Math.hypot(w[0], w[1], w[2]), end = [0, 1, 2].map(function (i) { return w[i] * (n + 0.45) / n; }), back = end.map(function (x) { return -x; }), i, j, d;
      var pieces = cube([1, 1, 1], o, t).concat(seg(back, end, o, t, 'stroke="' + BLUE + '" stroke-width="2.4"'), [sign(end, w[3], o, t, false, BLUE), sign(back, w[3], o, t, false, BLUE)]);
      for (i = 0; i < 8; i++) {
        for (j = i + 1; j < 8; j++) {
          d = [0, 1, 2].filter(function (k) { return CORNERS[i][k] !== CORNERS[j][k]; });
          if (d.length === 1) pieces = pieces.concat(seg(now[i], now[j], o, t, 'stroke="#334155" stroke-width="2.4"'));
        }
      }
      pieces.push(ring(now[7], 0.1, o, t, 'fill="#BE123C"'));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
