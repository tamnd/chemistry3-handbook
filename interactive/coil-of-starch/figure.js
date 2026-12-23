/* A1, chapter 8: a coil of starch that turns, one ball for each unit of glucose, with iodine in its tunnel. The places are those of
   figs/A1/a1-08-coil-of-starch.py: a model for the eye, and not a measured structure. */
chbFigure("coil-of-starch", (function () {
  var S = chbSpace, W = 420, H = 260, TURNS = 5, PER = 6, RISE = 8, RADIUS = 5.6, APART = 3.1, FINE = 8, UNITS = [], WAY = [], k, a;
  for (k = 0; k <= TURNS * PER * FINE; k++) {                    /* the way of the chain in small steps, and a unit at each eighth */
    a = 2 * Math.PI * k / PER / FINE;
    WAY.push([RISE * (k / PER / FINE - TURNS / 2), RADIUS * Math.cos(a), RADIUS * Math.sin(a)]);
    if (k % FINE === 0) UNITS.push(WAY[k]);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { atoms: 2 * v.pairs, thio: 2 * v.pairs, say: v.pairs === 0 ? "empty" : v.pairs < 5 ? "some" : "full" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 8.6 }, parts = [], at = WAY.map(function (p) { return S.place(p, o, true); }), i, p;
      function ball(q, r, fill, edge, dim) {
        parts.push({ z: q.z + (r < 10 ? 1.5 : 0), svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + r + '" fill="' + fill + '" stroke="' + edge + '" stroke-width="1.2"' + (dim ? ' opacity="0.6"' : "") + "/>" });
      }
      for (i = 0; i < at.length - 1; i++) {
        parts.push({ z: (at[i].z + at[i + 1].z) / 2 - 0.01, svg: '<line x1="' + t.f2(at[i].x) + '" y1="' + t.f2(at[i].y) + '" x2="' + t.f2(at[i + 1].x) + '" y2="' + t.f2(at[i + 1].y) +
          '" stroke="#6FA053" stroke-width="4"' + (at[i].z + at[i + 1].z < 0 ? ' opacity="0.6"' : "") + "/>" });
      }
      UNITS.map(function (u) { return S.place(u, o, true); }).forEach(function (q) { ball(q, 9, "#6FA053", "#33561F", q.z < 0); });
      for (i = 0; i < m.atoms; i++) {
        p = S.place([APART * (i - m.atoms / 2 + 0.5), 0, 0], o, true);
        ball(p, 13, "#7B3F8C", "#3B1447", false);
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
