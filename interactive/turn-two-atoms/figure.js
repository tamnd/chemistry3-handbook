/* I1, chapter 13: calomel, a line of four atoms, to turn. Places in pm. See figure.yaml. */
chbFigure("turn-two-atoms", (function () {
  var S = chbSpace, W = 440, H = 320, MARK = "#0F6868", GREY = "#6B7280", A = 447.95, C = 1090.54, PAIR = 252.6, END = 243;
  var LINE = [-PAIR / 2 - END, -PAIR / 2, PAIR / 2, PAIR / 2 + END], ONE = [[0, 0, 0]], ALL = [[0, 0, 0]];
  [-1, 1].forEach(function (x) { [-1, 1].forEach(function (y) { [-1, 1].forEach(function (z) { ALL.push([x * A / 2, y * C / 2, z * A / 2]); }); }); });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { bond: PAIR, next: Math.hypot(A / 2, A / 2, C / 2 - PAIR), count: 4 * (v.around ? ALL : ONE).length, say: v.around ? "crowd" : "one" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 100 }, k = v.around ? 720 : 340, r = v.around ? 1 : 2, parts = [];
      (v.around ? ALL : ONE).forEach(function (mid, n) {
        function spot(y) { return S.place([mid[0] / k, (mid[1] + y) / k, mid[2] / k], o); }
        var at = LINE.map(spot), i, p, q;
        for (i = 0; i < 3; i++) {                               // a stick goes from the edge of one ball to the edge of the next
          p = spot(LINE[i] + r * k * (i ? 0.1 : 0.08)); q = spot(LINE[i + 1] - r * k * (i < 2 ? 0.1 : 0.08));
          parts.push({ z: (p.z + q.z) / 2, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" style="stroke-width:' + r * (i === 1 ? 4.5 : 2) + ";stroke:" + (i === 1 && !n ? MARK : GREY) + '"/>' });
        }
        at.forEach(function (s, j) {
          var metal = j === 1 || j === 2;
          parts.push({ z: s.z + 0.001, svg: '<circle cx="' + t.f2(s.x) + '" cy="' + t.f2(s.y) + '" r="' + t.f2(r * (metal ? 11.5 : 9.5) * s.f) + '" fill="' + (metal ? "#C3C9D1" : "#5DB47C") + '" stroke="' + (n ? "#1a1a1a" : MARK) + '" stroke-width="' + (n ? 0.8 : 2) + '"/>' });
          if (!v.around) parts.push({ z: s.z + 0.002, svg: '<text x="' + t.f2(s.x) + '" y="' + t.f2(s.y + 4.5) + '" text-anchor="middle" style="font-size:13px;fill:#1a1a1a">' + (metal ? "Hg" : "Cl") + "</text>" });
        });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
