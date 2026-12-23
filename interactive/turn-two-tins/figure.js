/* I1, chapter 8: white tin and grey tin, to turn. Places in pm. See figure.yaml. */
chbFigure("turn-two-tins", (function () {
  var S = chbSpace, W = 440, H = 300, MARK = "#0F6868", GREY = "#6B7280", NA = 6.02214076, M = 118.71, A = 583.1, C = 318.2, G = 648.9;
  var WHITE = [[0, 0, 0], [0, 0.25, 0.5], [0.5, 0.5, 0.5], [0.5, 0.75, 0]], CUBE = [[0, 0, 0], [0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]];
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  // balls and sticks around the first atom, which is the dark one; places in pm, k pixels for 100 pm
  function paint(atoms, links, o, r, fill, f2) {
    var parts = [], at = atoms.map(function (p) { return S.place([p[0] / 400, p[1] / 400, p[2] / 400], o); });
    links.forEach(function (b) {
      var p = at[b[0]], q = at[b[1]], mid = b[0] === 0;
      parts.push({ z: (p.z + q.z) / 2, svg: '<line x1="' + f2(p.x) + '" y1="' + f2(p.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '" style="stroke-width:' + (b[2] ? 1.2 : mid ? 4 : 2.6) + ";stroke:" + (mid ? MARK : GREY) + '"/>' });
    });
    at.forEach(function (p, i) {
      parts.push({ z: p.z + 0.001, svg: '<circle cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="' + f2(r * p.f) + '" fill="' + (i ? fill : MARK) + '" stroke="#1a1a1a" stroke-width="0.8"/>' });
    });
    return S.paint(parts);
  }
  function piece(base, a, c, near, more) {
    var list = [], links = [], x, y, z;
    for (x = -2; x < 3; x++) for (y = -3; y < 4; y++) for (z = -2; z < 3; z++) base.forEach(function (p) {
      var q = [a * (p[0] + x), c * (p[1] + y), a * (p[2] + z)];
      if (far(q, [0, 0, 0]) < 500) list.push(q);
    });
    list.sort(function (p, q) { return far(p, [0, 0, 0]) - far(q, [0, 0, 0]); });
    list.forEach(function (p, i) { list.forEach(function (q, j) {
      var d = far(p, q);
      if (j > i && d < more) links.push([i, j, d > near]);
    }); });
    return { atoms: list, links: links };
  }
  var PIECES = [piece(WHITE, A, C, 310, 320), piece(CUBE.concat(CUBE.map(function (p) { return [p[0] + 0.25, p[1] + 0.25, p[2] + 0.25]; })), G, G, 290, 290)];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = PIECES[v.solid];
      return { near: p.links.filter(function (b) { return b[0] === 0 && !b[2]; }).length, d: far(p.atoms[0], p.atoms[1]), count: p.atoms.length,
        rho: (v.solid ? 8 / (G * G * G) : 4 / (A * A * C)) * M / NA * 1e7, say: v.solid ? "grey" : "white" };
    },
    draw: function (v, m, t) {
      var p = PIECES[v.solid];
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        paint(p.atoms, p.links, { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 100 }, 9.5, "#CBD2DA", t.f2);
    }
  };
})());
