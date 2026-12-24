/* P6, chapter 4: the points (jx, jy, jz) with whole numbers from 1 on, up to a distance r from the corner; see figure.yaml. In
   space jx goes along x, jz along y (up), and jy along -z. The colours are those of figs/P6/_p6.py. */
chbFigure("points-in-a-ball", (function () {
  var S = chbSpace, W = 420, H = 330, WAY = "#1D4ED8", MANY = "#B45309", BIG = 12;
  function points(r) {
    var out = [], i, j, k;
    for (i = 1; i < r; i++) for (j = 1; j < r; j++) for (k = 1; i * i + j * j + k * k <= r * r; k++) out.push([i, j, k]);
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = points(v.r).length, ball = Math.PI / 6 * Math.pow(v.r, 3);
      return { points: n, volume: ball, share: 100 * n / ball, say: v.r <= 3 ? "few" : v.r <= 8 ? "middle" : "many" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 145 }, all = [], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var unit = 1.35 / Math.max(v.r + 1, 5), half = 0.42, size = Math.max(2.2, 7 - 0.4 * v.r);
      function at(a, b, c) { return S.place([a * unit - half, c * unit - 0.52, half - b * unit], o, true); }
      function line(p, q, look) { return '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" ' + look + "/>"; }
      var l = v.r + 1, zero = at(0, 0, 0);
      [[l, 0, 0, "x"], [0, l, 0, "y"], [0, 0, l, "z"]].forEach(function (e) {
        var q = at(e[0], e[1], e[2]), w = at(1.08 * e[0], 1.08 * e[1], 1.08 * e[2]);
        out += line(zero, q, 'class="axis"') + '<text class="lab" text-anchor="middle" x="' + t.f2(w.x) + '" y="' + t.f2(w.y + 4) + '">j' + '<tspan dy="3" font-size="9">' + e[3] + "</tspan></text>";
      });
      [function (a) { return [Math.cos(a), Math.sin(a), 0]; }, function (a) { return [Math.cos(a), 0, Math.sin(a)]; }, function (a) { return [0, Math.cos(a), Math.sin(a)]; }].forEach(function (f) {
        var last = null, i, p, q;
        for (i = 0; i <= 24; i++) {
          p = f(Math.PI * i / 48);
          q = at(v.r * p[0], v.r * p[1], v.r * p[2]);
          if (last) all.push({ z: (last.z + q.z) / 2, svg: line(last, q, 'stroke="' + MANY + '" stroke-width="2"') });
          last = q;
        }
      });
      points(v.r).forEach(function (p) {
        var q = at(p[0], p[1], p[2]);
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(size) + '" fill="' + WAY + '" fill-opacity="' + t.f2(Math.min(1, Math.max(0.3, 0.65 + 0.45 * q.z))) + '" stroke="var(--bg, #ffffff)" stroke-width="0.6"/>' });
      });
      return out + S.paint(all);
    }
  };
})());
