/* I1, chapter 8: diamond and graphite, to turn. Places in pm. See figure.yaml. */
chbFigure("turn-two-carbons", (function () {
  var S = chbSpace, W = 440, H = 300, MARK = "#0F6868", GREY = "#6B7280", NA = 6.02214076, A = 356.7, G = 246.4, GAP = 335.55;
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
  // only atoms with at least two neighbours stay
  function tidy(list) {
    for (;;) {
      var keep = list.filter(function (p) { return list.filter(function (q) { return p !== q && far(p, q) < 160; }).length > 1; });
      if (keep.length === list.length) return list;
      list = keep;
    }
  }
  function diamond() {
    var out = [], x, y, z, base = [[0, 0, 0], [0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]];
    base = base.concat(base.map(function (p) { return [p[0] + 0.25, p[1] + 0.25, p[2] + 0.25]; }));
    for (x = -2; x < 2; x++) for (y = -2; y < 2; y++) for (z = -2; z < 2; z++) base.forEach(function (p) {
      var q = [A * (p[0] + x), A * (p[1] + y), A * (p[2] + z)];
      if (Math.max(Math.abs(q[0]), Math.abs(q[1]), Math.abs(q[2])) < 1.01 * A) out.push(q);
    });
    return out;
  }
  function graphite() {
    var out = [], x, z, n;
    for (n = -1; n < 2; n++) for (x = -5; x < 6; x++) for (z = -5; z < 6; z++) [0, 1].forEach(function (k) {
      // the sheets lie flat; every second one is moved by the length of one bond
      var move = (k + (n ? 1 : 0)) / 3, q = [G * (x + move + (z + move) / 2), GAP * n, G * (z + move) * Math.sqrt(3) / 2];
      if (Math.hypot(q[0], q[2]) < 440) out.push(q);
    });
    return out;
  }
  function piece(list) {
    list = tidy(list).sort(function (p, q) { return far(p, [0, 0, 0]) - far(q, [0, 0, 0]); });
    var links = [];
    list.forEach(function (p, i) { list.forEach(function (q, j) { if (j > i && far(p, q) < 160) links.push([i, j]); }); });
    return { atoms: list, links: links };
  }
  var PIECES = [piece(diamond()), piece(graphite())];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = PIECES[v.solid];
      return { near: p.links.filter(function (b) { return b[0] === 0; }).length, d: far(p.atoms[0], p.atoms[p.links[0][1]]),
        room: (v.solid ? Math.sqrt(3) / 4 * G * G * GAP : A * A * A / 8) * NA * 1e-7, say: v.solid ? "graphite" : "diamond" };
    },
    draw: function (v, m, t) {
      var p = PIECES[v.solid];
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        paint(p.atoms, p.links, { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 122 }, 7.5, "#8B9099", t.f2);
    }
  };
})());
