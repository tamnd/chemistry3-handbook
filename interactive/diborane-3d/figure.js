/* I1, chapter 7: ethane and diborane, to turn. Places in pm. See figure.yaml. */
chbFigure("diborane-3d", (function () {
  var S = chbSpace, W = 440, H = 300, MARK = "#0F6868", GREY = "#6B7280", FILL = { B: "#D9CBA3", C: "#6E7681", H: "#FFFFFF" };
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function diborane() {
    var x = 177.5 / 2, h = Math.sqrt(133.9 * 133.9 - x * x), a = 121.8 / 2 * Math.PI / 180, e = x + 119.6 * Math.cos(a), z = 119.6 * Math.sin(a);
    return { s: "B", at: [[-x, 0, 0], [x, 0, 0], [0, h, 0], [0, -h, 0], [-e, 0, z], [-e, 0, -z], [e, 0, z], [e, 0, -z]],
      links: [[0, 4], [0, 5], [1, 6], [1, 7], [0, 2, 1], [1, 2, 1], [0, 3, 1], [1, 3, 1]] };
  }
  function ethane() {
    var at = [[-76.75, 0, 0], [76.75, 0, 0]], links = [[0, 1, 1]], a = (180 - 110.9) * Math.PI / 180;
    [[-1, 90], [1, 30]].forEach(function (s, n) {
      for (var t = 0; t < 3; t++) {
        var b = (s[1] + 120 * t) * Math.PI / 180;
        links.push([n, at.length]);
        at.push([s[0] * (76.75 + 109 * Math.cos(a)), 109 * Math.sin(a) * Math.sin(b), 109 * Math.sin(a) * Math.cos(b)]);
      }
    });
    return { s: "C", at: at, links: links };
  }
  var BOTH = [ethane(), diborane()];
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = BOTH[v.molecule], end = m.links.filter(function (b) { return !b[2]; })[0], mid = m.links.filter(function (b) { return b[2]; })[0];
      var along = v.molecule && Math.abs(Math.abs(v.turn) - 90) <= 4 && Math.abs(v.tilt) <= 6;
      return { end: far(m.at[end[0]], m.at[end[1]]), middle: far(m.at[mid[0]], m.at[mid[1]]), between: far(m.at[0], m.at[1]), say: along ? "along" : v.molecule ? "diborane" : "ethane" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, mol = BOTH[v.molecule], parts = [], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 150 };
      var at = mol.at.map(function (p) { return S.place([p[0] / 200, p[1] / 200, p[2] / 200], o); });
      function radius(i) { return (i < 2 ? 25 : 17) * at[i].f; }
      // a stick begins at the surface of its ball, and each half has its own place in the depth
      mol.links.forEach(function (b) {
        [[b[0], b[1]], [b[1], b[0]]].forEach(function (e) {
          var p = at[e[0]], q = at[e[1]], w = 0.92 * radius(e[0]) / (far(mol.at[e[0]], mol.at[e[1]]) / 200 * o.scale), c = b[2] ? MARK : GREY;
          parts.push({ z: (3 * p.z + q.z) / 4, svg: '<line x1="' + f2(p.x + w * (q.x - p.x)) + '" y1="' + f2(p.y + w * (q.y - p.y)) + '" x2="' + f2(p.x + 0.51 * (q.x - p.x)) + '" y2="' + f2(p.y + 0.51 * (q.y - p.y)) + '" style="stroke-width:6;stroke:' + c + '"/>' });
        });
      });
      at.forEach(function (p, i) {
        var s = i < 2 ? mol.s : "H", r = radius(i);
        parts.push({ z: p.z + 0.001, svg: '<circle cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="' + f2(r) + '" fill="' + FILL[s] + '" stroke="#1a1a1a" stroke-width="1"/><text class="symbol" x="' + f2(p.x) + '" y="' + f2(p.y + 0.3 * r) + '" font-size="' + f2(0.85 * r) + '" text-anchor="middle" style="stroke:none;fill:' + (s === "C" ? "#FFFFFF" : "#1a1a1a") + '">' + s + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
