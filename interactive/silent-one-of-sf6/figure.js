/* F7, chapter 9: a silent vibration of sulfur hexafluoride beside two that are not silent; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("silent-one-of-sf6", (function () {
  var S = chbSpace, W = 440, H = 300, AT = [[0.0, 0.0, 0.0], [1.561, 0.0, 0.0], [-1.561, 0.0, 0.0], [0.0, 1.561, 0.0], [0.0, -1.561, 0.0], [0.0, 0.0, 1.561], [0.0, 0.0, -1.561]];
  var SHAKE = [[[0, 0, 0], [0, 0, 1.0], [0, 0, 1.0], [0, 0, -1.0], [0, 0, -1.0], [0, 0, 0], [0, 0, 0]], [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [-1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 1.0], [0.0, 0.0, -1.0]], [[0, 0, 1.0], [0, 0, -0.28], [0, 0, -0.28], [0, 0, -0.28], [0, 0, -0.28], [0, 0, -0.28], [0, 0, -0.28]]];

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
  function up(v, i) { return v.swing / 100 * SHAKE[v.pattern - 1][i][2]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var sum = 0, i;
      for (i = 1; i < 7; i++) sum += up(v, i);
      if (Math.abs(sum) < 1e-9) sum = 0;
      return { steps: sum, dip: 100 * (6 * up(v, 0) - sum) / 7.68, say: v.swing === 0 ? "rest" : ["silent", "breath", "against"][v.pattern - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 205, cy: 150, scale: 48 }, now = AT.map(function (p, i) { return p.map(function (x, n) { return x + 0.4 * v.swing / 100 * SHAKE[v.pattern - 1][i][n]; }); });
      var pieces = S.molecule({ atoms: now.map(function (p, i) { return ["SFFFFFF"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [0, 6, 1]] }, o, t.f2);
      now.forEach(function (p, i) { pieces.push(shot(p, SHAKE[v.pattern - 1][i].map(function (x) { return v.swing < 0 ? -x : x; }), 0.6, o, t, "#111827")); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
