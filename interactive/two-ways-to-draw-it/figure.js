/* M2, Chapter 13: one crystal ABX3 and a cell whose corner moves from B to A; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("two-ways-to-draw-it", (function () {
  var S = chbSpace, W = 440, H = 350, LOOK = { A: [13, "#F2B75B"], B: [6, "#E2E8F0"], X: [8.5, "#C30503"] }, IONS = [], i, j, k;
  function at(p) { return [1.5 * (p[0] - 0.75), 1.5 * (p[2] - 0.75), -1.5 * (p[1] - 0.75)]; }    // x right, y away from the reader, z up
  for (i = 0; i <= 2; i++) for (j = 0; j <= 2; j++) for (k = 0; k <= 2; k++) {
    IONS.push({ p: [i, j, k], e: "B" }, { p: [i + 0.5, j, k], e: "X" }, { p: [i, j + 0.5, k], e: "X" }, { p: [i, j, k + 0.5], e: "X" }, { p: [i + 0.5, j + 0.5, k + 0.5], e: "A" });
  }
  IONS = IONS.filter(function (g) { return g.p.every(function (x) { return x <= 2; }); });
  function part(p, s) {                                         // the part of an ion that belongs to the cell with its corner at (s, s, s)
    return p.reduce(function (w, x) { var d = x - s; return w * (d < -1e-9 || d > 1 + 1e-9 ? 0 : d < 1e-9 || d > 1 - 1e-9 ? 0.5 : 1); }, 1);
  }
  function seg(p, q, o, t) {
    var out = [], n = 8, u, a, b;
    function on(s) { return S.place(at(p.map(function (x, m) { return x + s * (q[m] - x); })), o); }
    for (u = 0; u < n; u++) {
      a = on(u / n); b = on((u + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="#1D4ED8" stroke-width="2.5"/>' });
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = v.move / 2, n = { A: 0, B: 0, X: 0 };
      IONS.forEach(function (g) { n[g.e] += part(g.p, s); });
      return { a: n.A, b: n.B, x: n.X, say: v.move === 0 ? "small" : v.move === 1 ? "large" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 175, scale: 72 }, s = v.move / 2, out = [];
      [0, 1, 2].forEach(function (d) { [0, 1].forEach(function (a) { [0, 1].forEach(function (b) {
        var p = [s, s, s], q;
        p[(d + 1) % 3] += a; p[(d + 2) % 3] += b;
        q = p.slice(); q[d] += 1;
        out = out.concat(seg(p, q, o, t));
      }); }); });
      IONS.forEach(function (g) {
        var q = S.place(at(g.p), o), on = part(g.p, s) > 0, l = LOOK[g.e];
        out.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(l[0] * q.f) + '" fill="' + l[1] + '" fill-opacity="' + (on ? 1 : 0.18) + '" stroke="#111827" stroke-opacity="' + (on ? 1 : 0.25) + '" stroke-width="1"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
