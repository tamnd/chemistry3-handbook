/* M2, Chapter 13: titanium in its octahedron moves up and down; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("shift-of-titanium", (function () {
  var S = chbSpace, W = 440, H = 360, A = 399.98 / 2, C = 401.80 / 2, U = 105;                   // half the edges in pm, and pm for one unit in space
  var OX = [[0, 1, 0], [0, -1, 0], [1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1]];
  function at(p) { return [p[0] * A / U, p[1] * C / U, p[2] * A / U]; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { up: C - v.shift, side: Math.sqrt(A * A + v.shift * v.shift), down: C + v.shift, say: v.shift === 0 ? "middle" : v.shift > 0 ? "above" : "below" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 180, scale: 72 }, out = [], q = OX.map(function (p) { return S.place(at(p), o); }), i, f, top = "";
      var ti = S.place([0, 4 * v.shift / U, 0], o), mid = S.place([0, 0, 0], o);
      for (i = 0; i < 8; i++) {
        f = [q[i & 1], q[2 + ((i >> 1) & 1)], q[4 + ((i >> 2) & 1)]];
        out.push({ z: (f[0].z + f[1].z + f[2].z) / 3, svg: '<polygon points="' + f.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="#5FA39F" fill-opacity="0.28" stroke="#0F6868" stroke-width="1.2" stroke-linejoin="round"/>' });
      }
      q.forEach(function (p) { out.push({ z: p.z + 0.1, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(17 * p.f) + '" fill="#C30503" stroke="#111827" stroke-width="1"/>' }); });
      top += '<line x1="' + t.f2(ti.x) + '" y1="' + t.f2(ti.y) + '" x2="' + t.f2(q[0].x) + '" y2="' + t.f2(q[0].y) + '" stroke="#BE123C" stroke-width="3"/>';
      top += '<line x1="' + t.f2(ti.x) + '" y1="' + t.f2(ti.y) + '" x2="' + t.f2(q[1].x) + '" y2="' + t.f2(q[1].y) + '" stroke="#1D4ED8" stroke-width="3"/>';
      top += '<circle cx="' + t.f2(mid.x) + '" cy="' + t.f2(mid.y) + '" r="13" fill="none" stroke="#64748B" stroke-width="1.5" stroke-dasharray="4 3"/>';
      top += '<circle cx="' + t.f2(ti.x) + '" cy="' + t.f2(ti.y) + '" r="13" fill="#E2E8F0" stroke="#111827" stroke-width="1.5"/>';
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + top;
    },
  };
})());
