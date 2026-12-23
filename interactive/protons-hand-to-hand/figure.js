/* P4, chapter 12: a chain of five water molecules with one proton too many, to turn. See figure.yaml. The positions are those of
   figs/P4/p4-12-protons-hand-to-hand.py: angles of a tetrahedron, 2.76 angstroms from O to O, 0.96 for O-H. */
chbFigure("protons-hand-to-hand", (function () {
  var S = chbSpace, W = 460, H = 290, OO = 2.76, OH = 0.96, N = 5, a = 109.47 / 2 * Math.PI / 180, sin = Math.sin(a), cos = Math.cos(a), O = [], i;
  for (i = 0; i < N; i++) O.push([OO * sin * (i - 2), OO * cos / 2 * (i % 2 ? -1 : 1), 0]);

  function off(p, d, r) { var l = Math.hypot(d[0], d[1], d[2]); return [p[0] + r * d[0] / l, p[1] + r * d[1] / l, p[2] + r * d[2] / l]; }
  function to(p, q) { return [q[0] - p[0], q[1] - p[1], q[2] - p[2]]; }
  function chain(handed) {
    var h = [], links = [];
    O.forEach(function (p, n) {
      var u = n % 2 ? -1 : 1, d;
      h.push([n, off(p, [0, cos * u, sin * u], OH), false]);
      if (n === 0) h.push([0, off(p, [0, cos * u, -sin * u], OH), false]);
      if (n === N - 1) { h.push([n, off(p, [sin, -cos * u, 0], OH), false]); return; }
      d = to(p, O[n + 1]);
      if (n < handed) { h.push([n + 1, off(O[n + 1], to(O[n + 1], p), OH), true]); links.push([p, h[h.length - 1][1]]); }
      else { h.push([n, off(p, d, OH), true]); links.push([h[h.length - 1][1], O[n + 1]]); }
    });
    return { h: h, links: links };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var d = to(O[0], O[v.handed]);
      return { place: v.handed + 1, far: Math.hypot(d[0], d[1], d[2]) / 10, say: v.handed === 0 ? "start" : v.handed === N - 1 ? "end" : "middle" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 28 }, c = chain(v.handed), parts = [];
      function at(p, q, s) { return [0, 1, 2].map(function (n) { return p[n] + s * (q[n] - p[n]); }); }
      function ball(p, r, fill) { var a = S.place(p, o, true); parts.push({ z: a.z, svg: '<circle class="atom" fill="' + fill + '" stroke="#1f2937" stroke-width="0.8" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + r + '"/>' }); }
      function stick(p, q, extra) {
        var a = S.place(p, o, true), b = S.place(q, o, true);
        parts.push({ z: (a.z + b.z) / 2 - 0.05, svg: "<path " + extra + ' d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(b.x) + " " + t.f2(b.y) + '"/>' });
      }
      O.forEach(function (p) { ball(p, 11.5, "#C30503"); });
      c.h.forEach(function (h) { stick(O[h[0]], h[1], 'stroke-width="5" ' + ink("stroke", "#6B7280")); ball(h[1], 7.5, h[2] ? "#A21CAF" : "#F8FAFC"); });
      c.links.forEach(function (l) { stick(at(l[0], l[1], 0.2), at(l[0], l[1], 0.74), 'stroke-width="2" stroke-dasharray="4 4" ' + ink("stroke", "#86198F")); });
      var e = S.place(O[v.handed], o, true);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        '<text class="num" text-anchor="middle" style="fill:#fff;font-size:18px;font-weight:bold" x="' + t.f2(e.x) + '" y="' + t.f2(e.y + 6) + '">+</text>';
    },
  };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
})());
