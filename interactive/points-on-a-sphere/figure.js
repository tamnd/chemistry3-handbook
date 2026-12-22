/* P1, chapter 11: two to six points on a ball of radius 1 push each other apart. In each step every point moves a little in
   the direction of the push of the others, along the ball. The score is the sum of 1/r over all pairs. This is the rule of
   figs/P1/_p1_11.py, with the same four starting places. */
chbFigure("points-on-a-sphere", (function () {
  var S = chbSpace, W = 420, H = 270, SIZE = 0.12, MARK = "#0F6868";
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
      var at = START.slice(0, v.n).map(unit), sum = 0, near = 9;
      for (var k = 0; k < v.steps; k++) at = step(at);
      at.forEach(function (p, i) {
        at.forEach(function (q, j) {
          if (j <= i) return;
          sum += 1 / gap(p, q);
          near = Math.min(near, gap(p, q));
        });
      });
      return { sum: sum, angle: 2 * Math.asin(near / 2) * 180 / Math.PI, at: at,
        say: v.steps === 0 ? "start" : v.steps < 150 ? "way" : ["two", "three", "four", "five", "six"][v.n - 2] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 104 }, parts = [], mid = S.place([0, 0, 0], o);
      m.at.forEach(function (p, i) {
        var a = S.place(p, o), front = a.z >= 0;
        parts.push({ z: a.z / 2, svg: '<line x1="' + t.f2(mid.x) + '" y1="' + t.f2(mid.y) + '" x2="' + t.f2(a.x) + '" y2="' + t.f2(a.y) +
          '" stroke="' + MARK + '" stroke-width="2" opacity="' + (front ? 1 : 0.5) + '"/>' });
        parts.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(12 * a.f) + '" fill="' + MARK +
          '" stroke="#1a1a1a" opacity="' + (front ? 1 : 0.5) + '"/><text class="lab" style="fill:#ffffff" x="' + t.f2(a.x) + '" y="' +
          t.f2(a.y + 4) + '" text-anchor="middle">' + (i + 1) + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><circle cx="' + mid.x + '" cy="' + mid.y +
        '" r="' + o.scale + '" fill="' + MARK + '" fill-opacity="0.08" stroke="#8a8a8a"/>' + S.paint(parts);
    },
  };
})());
