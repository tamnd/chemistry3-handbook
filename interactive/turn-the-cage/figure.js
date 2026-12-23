/* I1, chapter 8: the molecule C60, to turn. Places in pm. See figure.yaml. */
chbFigure("turn-the-cage", (function () {
  var S = chbSpace, W = 440, H = 320, MARK = "#0F6868", GREY = "#6B7280", FIVE = 146, SIX = 140, EDGE = SIX + 2 * FIVE;
  var g = (1 + Math.sqrt(5)) / 2, tops = [], atoms = [], rings = [], links = [];
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  [-1, 1].forEach(function (s) { [-1, 1].forEach(function (u) {
    [[0, s, u * g], [s, u * g, 0], [u * g, 0, s]].forEach(function (p) { tops.push(p.map(function (c) { return c * EDGE / 2; })); });
  }); });
  // cut off each of the twelve corners: the cut is a ring of five
  tops.forEach(function (p) {
    var ring = [];
    tops.forEach(function (q) {
      var d = far(p, q);
      if (d < 1 || d > 1.01 * EDGE) return;
      ring.push(atoms.length);
      atoms.push([0, 1, 2].map(function (k) { return p[k] + (q[k] - p[k]) * FIVE / EDGE; }));
    });
    rings.push(ring);
  });
  atoms.forEach(function (p, i) { atoms.forEach(function (q, j) { if (j > i && far(p, q) < 160) links.push([i, j]); }); });
  function put(p, o) { return S.place([p[0] / 250, p[1] / 250, p[2] / 250], o); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 };
      return { atoms: v.show < 2 ? 60 : atoms.filter(function (p) { return put(p, o).z > -1e-8; }).length,
        five: tops.filter(function (p) { return put(p, o).z > 1e-8; }).length, say: ["all", "fives", "front"][v.show] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 88 }, at = atoms.map(function (p) { return put(p, o); }), parts = [];
      function on(i) { return v.show < 2 || at[i].z > -1e-8; }
      if (v.show) rings.forEach(function (ring, n) {
        var z = put(tops[n], o).z, c = put(tops[n].map(function (x) { return x * 0.86; }), o), list;
        if (!ring.every(on)) return;
        list = ring.map(function (i) { return at[i]; }).sort(function (p, q) { return Math.atan2(p.y - c.y, p.x - c.x) - Math.atan2(q.y - c.y, q.x - c.x); });
        parts.push({ z: z > 0 ? 0.5 * z : z, svg: '<polygon points="' + list.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="' + MARK + '" fill-opacity="' + (z > 0 ? 0.55 : 0.16) + '" stroke="none"/>' });
      });
      links.forEach(function (b) {
        var p = at[b[0]], q = at[b[1]];
        if (on(b[0]) && on(b[1])) parts.push({ z: (p.z + q.z) / 2, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" style="stroke-width:' + (p.z + q.z > 0 ? 3 : 1.6) + ";stroke:" + GREY + '"/>' });
      });
      at.forEach(function (p, i) {
        if (on(i)) parts.push({ z: p.z + 0.001, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(6.5 * p.f) + '" fill="' + (p.z > 0 ? "#43474D" : "#B9BCC1") + '" stroke="#1a1a1a" stroke-width="0.8"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
