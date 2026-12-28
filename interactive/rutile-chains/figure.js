/* M2, Chapter 4: five chains of linked octahedra in rutile, record 9004141; see figure.yaml. */
chbFigure("rutile-chains", (function () {
  var S = chbSpace, W = 440, H = 360, A = 459.3, C = 295.9, X = 0.3051, D = 0.5 - X;
  function corners(g, turned) {                                 // three pairs of corners that face each other, in shares of the edges
    var s = turned ? 1 : -1;
    var pairs = [[[X, -s * X, 0], [-X, s * X, 0]], [[D, s * D, 0.5], [-D, -s * D, -0.5]], [[D, s * D, -0.5], [-D, -s * D, 0.5]]];
    return pairs.map(function (q) { return q.map(function (p) { return [g[0] + p[0], g[1] + p[1], g[2] + p[2]]; }); });
  }
  function at(p) { return [(p[0] - 0.5) * A / 230, (p[2] - 1.25) * C / 230, -(p[1] - 0.5) * A / 230]; }
  function gap(p, q) { return Math.sqrt(Math.pow(A * (p[0] - q[0]), 2) + Math.pow(A * (p[1] - q[1]), 2) + Math.pow(C * (p[2] - q[2]), 2)); }
  var TI = [], k, PAIR = { 1: [[0.5, 0.5, 0.5], [0.5, 0.5, 1.5], "edge"], 2: [[0.5, 0.5, 1.5], [1, 0, 1], "corner"] };
  for (k = 0; k < 3; k++) {
    [[0, 0], [1, 0], [0, 1], [1, 1]].forEach(function (p) { TI.push({ p: [p[0], p[1], k], turned: false }); });
    TI.push({ p: [0.5, 0.5, k + 0.5], turned: true });
  }
  function flat(list) { return list[0].concat(list[1], list[2]); }
  function same(p, q) { return gap(p, q) < 1; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var P = PAIR[v.link], a = flat(corners(P[0], true)), b = flat(corners(P[1], v.link === 1));
      return { shared: a.filter(function (p) { return b.some(function (q) { return same(p, q); }); }).length, far: gap(P[0], P[1]), say: v.tilt >= 80 ? "above" : P[2] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 180, scale: 56 }, out = [], P = PAIR[v.link];
      TI.forEach(function (g) {
        var q = corners(g.p, g.turned), on = same(g.p, P[0]) || same(g.p, P[1]), i, f, z, c = g.turned ? "#5B86F0" : "#5FA39F";
        for (i = 0; i < 8; i++) {
          f = [q[0][i & 1], q[1][(i >> 1) & 1], q[2][(i >> 2) & 1]].map(function (p) { return S.place(at(p), o); });
          z = (f[0].z + f[1].z + f[2].z) / 3;
          out.push({ z: z, svg: '<polygon points="' + f.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="' + c + '" fill-opacity="' + (on ? 0.75 : 0.28) + '" stroke="' + (g.turned ? "#1D4ED8" : "#0F6868") + '" stroke-width="' + (on ? 2 : 0.8) + '" stroke-linejoin="round"/>' });
        }
      });
      var a = S.place(at(P[0]), o), b = S.place(at(P[1]), o), top = "";
      top += '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="#C30503" stroke-width="3.5"/>';
      [a, b].forEach(function (p) { top += '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="6" fill="#E2E8F0" stroke="#111827" stroke-width="1.5"/>'; });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + top;
    },
  };
})());
