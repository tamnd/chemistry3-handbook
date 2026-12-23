/* S14, chapter 6: two to six groups around one atom. In each step every group moves a little away from the others, always at
   the same distance from the atom. The rule and the six starting places are those of points-on-a-sphere (P1, chapter 11). */
chbFigure("groups-that-part", (function () {
  var S = chbSpace, W = 420, H = 280, SIZE = 0.12;
  var START = [[0.10, 0.75, 0.65], [0.75, 0.35, 0.56], [-0.45, 0.30, 0.84], [0.25, -0.35, 0.90], [-0.6, -0.5, 0.62], [0.62, -0.72, 0.3]];

  function unit(p) { var n = Math.hypot(p[0], p[1], p[2]); return p.map(function (x) { return x / n; }); }
  function gap(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function step(all) {
    return all.map(function (p, i) {
      var f = [0, 0, 0];
      all.forEach(function (q, j) {
        if (i === j) return;
        var r = gap(p, q);
        for (var k = 0; k < 3; k++) f[k] += (p[k] - q[k]) / (r * r * r);
      });
      var out = f[0] * p[0] + f[1] * p[1] + f[2] * p[2];
      return unit(p.map(function (x, k) { return x + SIZE * (f[k] - out * x); }));
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var at = START.slice(0, v.n).map(unit), near = 9;
      for (var k = 0; k < v.steps; k++) at = step(at);
      at.forEach(function (p, i) { at.forEach(function (q, j) { if (j > i) near = Math.min(near, gap(p, q)); }); });
      return { angle: 2 * Math.asin(near / 2) * 180 / Math.PI, at: at,
        say: v.steps === 0 ? "start" : v.steps < 150 ? "way" : ["two", "three", "four", "five", "six"][v.n - 2] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 92 }, parts = [], mid = S.place([0, 0, 0], o), f = t.f2;
      m.at.forEach(function (p, i) {
        var a = S.place(p, o), from = S.place(p.map(function (x) { return 0.13 * x; }), o), to = S.place(p.map(function (x) { return 0.81 * x; }), o);
        parts.push({ z: a.z / 2, svg: '<line class="stick" x1="' + f(from.x) + '" y1="' + f(from.y) + '" x2="' + f(to.x) + '" y2="' + f(to.y) + '"/>' });
        parts.push({ z: a.z, svg: '<circle cx="' + f(a.x) + '" cy="' + f(a.y) + '" r="' + f(19 * a.f) + '" fill="#e8c9b8" stroke="#1a1a1a"/>' +
          '<text class="lab" style="fill:#1a1a1a" x="' + f(a.x) + '" y="' + f(a.y + 4) + '" text-anchor="middle">' + (i + 1) + "</text>" });
      });
      parts.push({ z: 0, svg: '<circle cx="' + f(mid.x) + '" cy="' + f(mid.y) + '" r="13" fill="#8a8a8a" stroke="#1a1a1a"/>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
