/* F7, chapter 8: the three bends of boron trifluoride, moved by hand; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("bends-of-bf3", (function () {
  var S = chbSpace, W = 440, H = 290, AT = [[0.0, 0.0, 0.0], [1.307, 0.0, 0.0], [-0.6535, 1.1319, 0.0], [-0.6535, -1.1319, 0.0]];
  var SHAKE = [[[0.4574, 0.0, 0.0], [0.8645, 0.0, 0.0], [-0.5648, -0.8252, 0.0], [-0.5648, 0.8252, 0.0]], [[0.0, 0.4393, 0.0], [0.0, -1.0, 0.0], [-0.7925, 0.3727, 0.0], [0.7925, 0.3727, 0.0]], [[0.0, 0.0, 1.0], [0.0, 0.0, -0.1932], [0.0, 0.0, -0.1932], [0.0, 0.0, -0.1932]]];

  function arrow(p, q, colour, width, t) {                      // an arrow on the page, with its head
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 6 + 1.4 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 0.6 * L * Math.cos(a)) + '" y2="' + t.f2(q[1] - 0.6 * L * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"/>' +
      '<path fill="' + colour + '" d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.45) + "L" + back(-0.45) + 'Z"/>';
  }
  function room(p) { return [p[1], p[2], p[0]]; }               // in this volume x is to the reader, y to the right, z up
  function shot(p, u, k, o, t, colour) {                        // the arrow k u from the atom at p, as a piece; one along the look is a dot or a cross
    var a = S.place(room(p), o), b = S.place(room([0, 1, 2].map(function (i) { return p[i] + k * u[i]; })), o), L = Math.hypot(u[0], u[1], u[2]);
    var dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy), r = 0.3 * o.scale;
    if (L < 0.03) return { z: a.z, svg: "" };
    if (d < 0.2 * k * L * o.scale) {
      var x = a.x + r + 9, y = a.y - r, c = '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" fill="#FFFFFF" stroke="' + colour + '" stroke-width="1.5"/>';
      return { z: 99, svg: c + (b.z > a.z ? '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="2" fill="' + colour + '"/>' :
        '<path d="M' + t.f2(x - 4) + " " + t.f2(y - 4) + "l8 8m0 -8l-8 8" + '" stroke="' + colour + '" stroke-width="1.5"/>') };
    }
    var e = [dx / d, dy / d], long = Math.max(d, 14);
    return { z: Math.max(a.z, b.z) + 0.02, svg: arrow([a.x + r * e[0], a.y + r * e[1]], [a.x + (r + long) * e[0], a.y + (r + long) * e[1]], colour, 2.6, t) };
  }
  function sub(p, q) { return [p[0] - q[0], p[1] - q[1], p[2] - q[2]]; }
  function long(p) { return Math.hypot(p[0], p[1], p[2]); }
  function angle(p, q) { return Math.acos((p[0] * q[0] + p[1] * q[1] + p[2] * q[2]) / long(p) / long(q)) * 180 / Math.PI; }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function moved(v) { return AT.map(function (p, i) { return p.map(function (x, n) { return x + 0.35 * v.swing / 100 * SHAKE[v.pattern - 1][i][n]; }); }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = moved(v), d = [1, 2, 3].map(function (i) { return sub(p[i], p[0]); }), a = [angle(d[0], d[1]), angle(d[1], d[2]), angle(d[2], d[0])], sum = a[0] + a[1] + a[2];
      return { one: a[0], two: a[1], three: a[2], sum: Math.abs(sum - 360) < 1e-7 ? 360 : sum, say: v.swing === 0 ? "rest" : v.pattern < 3 ? "flat" : "out" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 145, scale: 62 }, now = moved(v), pieces = S.molecule({ atoms: now.map(function (p, i) { return ["BFFF"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] }, o, t.f2);
      now.forEach(function (p, i) {
        pieces.push(shot(p, SHAKE[v.pattern - 1][i], 0.55, o, t, "#111827"));
        if (i) pieces.push(word(room([0.5 * p[0] - 0.3 * p[1], 0.5 * p[1] + 0.3 * p[0], p[2]]), String(i), o, t, 0, 5));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
