/* F1, chapter 8: the oxygen atoms of ice around one of them, up to a distance. */
chbFigure("ice-walk", (function () {
  var S = chbSpace, W = 420, H = 380, A = 4.506, C = 7.346, Z = 0.0618;
  var SITES = [[1 / 3, 2 / 3, Z], [2 / 3, 1 / 3, Z + 0.5], [2 / 3, 1 / 3, 1 - Z], [1 / 3, 2 / 3, 0.5 - Z]];
  function place(s) { return [A * (s[0] - s[1] / 2), A * s[1] * Math.sqrt(3) / 2, C * s[2]]; }
  function apart(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  var HERE = place(SITES[0]), ALL = [], i, j, k;
  SITES.forEach(function (s) {
    for (i = -2; i < 3; i++) for (j = -2; j < 3; j++) for (k = -1; k < 2; k++) {
      var p = place([s[0] + i, s[1] + j, s[2] + k]).map(function (x, n) { return x - HERE[n]; });
      var d = Math.hypot(p[0], p[1], p[2]);
      if (d < 5.6) ALL.push({ p: p, d: d });
    }
  });
  ALL.sort(function (a, b) { return a.d - b.d; });
  function near(v) { return ALL.filter(function (a) { return a.d <= v.reach; }); }
  function where(a, v) {                                     /* the edge c is upright in the picture */
    return S.place([a.p[0], a.p[2], -a.p[1]], { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 34 });
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = near(v), count = n.length - 1;
      return { count: count, last: Math.round(100 * n[count].d) / 100, say: count === 0 ? "none" : count < 5 ? "four" : "more" };
    },
    draw: function (v, m, t) {
      var show = near(v), pieces = [];
      show.forEach(function (a, i) {
        var p = where(a, v), colour = i === 0 ? "#0F6868" : i < 5 ? "#2F6690" : "#FFFFFF";
        pieces.push({ z: p.z + 0.3, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + (i === 0 ? 12 : 10) +
          '" fill="' + colour + '" stroke="#1C1F26" stroke-width="1.5"/>' });
        show.slice(i + 1).forEach(function (b) {
          if (apart(a.p, b.p) > 2.8) return;
          var q = where(b, v);
          pieces.push({ z: (p.z + q.z) / 2, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' +
            t.f2(q.y) + '" stroke="' + (i === 0 ? "#0F6868" : "#8A8F98") + '" stroke-width="' + (i === 0 ? 5 : 3) + '"/>' });
        });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
