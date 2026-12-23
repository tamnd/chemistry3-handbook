/* S14, chapter 10: seven rings of the net of ice, two cells high, to turn and to tilt. Each ball is an oxygen atom, and a dotted line
   joins two of them that are 276 pm apart. The cell is that of data/F1/cod-1538173-ice (Goto and others, 1990). The balls are drawn
   smaller than the molecules are. The still picture is figs/S14/s14-10-net-of-ice.py. */
chbFigure("net-of-ice", (function () {
  var S = chbSpace, W = 420, H = 360, A = 4.506, C = 7.346, Z = 0.0618, NEAR = 3;
  var CELL = [[1 / 3, 2 / 3, Z], [2 / 3, 1 / 3, 0.5 + Z], [2 / 3, 1 / 3, -Z], [1 / 3, 2 / 3, 0.5 - Z]], NET = [], LINKS = [];

  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }

  // The channel stands upright: the axis c of the crystal is y here.
  for (var i = -3; i < 3; i++) for (var j = -3; j < 3; j++) for (var k = 0; k < 2; k++) CELL.forEach(function (u) {
    var a = u[0] + i, b = u[1] + j, p = [A * (a - b / 2), C * (u[2] + k - 0.75), -A * b * Math.sqrt(3) / 2];
    if (Math.hypot(p[0], p[2]) < 7) NET.push(p);
  });
  NET.forEach(function (p, m) { for (var n = 0; n < m; n++) if (far(p, NET[n]) < NEAR) LINKS.push([NET[n], p]); });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var angle = 90 - Math.abs(v.tilt);
      return { angle: angle, molecules: NET.length, lines: LINKS.length, say: angle <= 5 ? "through" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 18 };
      function at(p, q, s) { return [0, 1, 2].map(function (n) { return p[n] + s * (q[n] - p[n]); }); }
      var parts = NET.map(function (p) {
        var a = S.place(p, o, true);
        return { z: a.z, svg: '<circle class="atom" fill="#C30503" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(6.4 + 0.14 * a.z) + '"/>' };
      });
      LINKS.forEach(function (w) {
        var a = S.place(at(w[0], w[1], 0.18), o, true), b = S.place(at(w[0], w[1], 0.84), o, true);
        parts.push({ z: (a.z + b.z) / 2, svg: '<path class="path" stroke-dasharray="0.1 5" stroke-linecap="round" d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(b.x) + " " + t.f2(b.y) + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
