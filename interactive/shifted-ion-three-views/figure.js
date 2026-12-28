/* M3, Chapter 7: the cell of barium titanate that you turn; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("shifted-ion-three-views", (function () {
  var S = chbSpace, W = 440, H = 370, A = 399.98 / 2, C = 401.80 / 2, U = 125, SHIFT = 13.7, BR = 15;                  // half the edges and the shift in pm, and pm for one unit in space
  var OX = [[0, 1, 0], [0, -1, 0], [1, 0, 0], [-1, 0, 0], [0, 0, 1], [0, 0, -1]], EDGE = [];
  (function () { var i, b; for (i = 0; i < 8; i++) for (b = 1; b < 8; b *= 2) if (!(i & b)) EDGE.push([i, i | b]); })();
  function at(p) { return [p[0] * A / U, p[1] * C / U, p[2] * A / U]; }
  function corner(i) { return at([i & 1 ? 1 : -1, i & 2 ? 1 : -1, i & 4 ? 1 : -1]); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.abs(v.tilt);
      return { seen: SHIFT * Math.cos(v.tilt * Math.PI / 180), up: C - SHIFT, down: C + SHIFT, say: a >= 80 ? "above" : a <= 10 ? "side" : "space" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 168, scale: 51 }, out = [], q = [], i, top = "", ti = S.place([0, 4 * SHIFT / U, 0], o), mid = S.place([0, 0, 0], o), x = 40;
      function ball(p, r, fill) { return '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="' + fill + '" stroke="#111827" stroke-width="1.2"/>'; }
      for (i = 0; i < 8; i++) { q.push(S.place(corner(i), o)); out.push({ z: q[i].z + 0.1, svg: ball(q[i], BR * q[i].f, "#8FC48F") }); }
      EDGE.forEach(function (e) {
        var a = q[e[0]], b = q[e[1]];
        var dx = b.x - a.x, dy = b.y - a.y, len = Math.sqrt(dx * dx + dy * dy), ra = BR * a.f / len, rb = 1 - BR * b.f / len;       // the line begins at the rim of each ion
        if (!(rb > ra)) return;
        out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x + ra * dx) + '" y1="' + t.f2(a.y + ra * dy) + '" x2="' + t.f2(a.x + rb * dx) + '" y2="' + t.f2(a.y + rb * dy) + '" stroke="#64748B" stroke-width="1.8"/>' });
      });
      OX.forEach(function (p) { var r = S.place(at(p), o); out.push({ z: r.z + 0.1, svg: ball(r, 12 * r.f, "#C30503") }); });
      top += ball(ti, 10, "#E2E8F0") + '<circle cx="' + t.f2(mid.x) + '" cy="' + t.f2(mid.y) + '" r="10" fill="none" stroke="#64748B" stroke-width="1.8" stroke-dasharray="4 3"/>';
      [["#8FC48F", 11, "barium 2+"], ["#E2E8F0", 8, "titanium 4+"], ["#C30503", 9, "oxide 2−"]].forEach(function (k) {
        top += ball({ x: x, y: 350 }, k[1], k[0]) + '<text class="lab" x="' + (x + 17) + '" y="355">' + k[2] + "</text>";
        x += 135;
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + top;
    },
  };
})());
