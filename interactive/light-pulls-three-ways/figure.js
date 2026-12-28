/* F7, chapter 9: a molecule of water that turns in the field of light, and the parts of the field along its own axes; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("light-pulls-three-ways", (function () {
  var S = chbSpace, W = 440, H = 300, AT = [[0.0, 0.0, 0.0], [0.0, -0.7574, -0.5866], [0.0, 0.7574, -0.5866]], COLOUR = ["#9F1239", "#3F6212", "#475569"];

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
  function turned(p, v) {                                       // first about the axis of the molecule, then away from the field
    var a = v.about * Math.PI / 180, b = v.lean * Math.PI / 180, x = p[0] * Math.cos(a) - p[1] * Math.sin(a), y = p[0] * Math.sin(a) + p[1] * Math.cos(a);
    return [x * Math.cos(b) + p[2] * Math.sin(b), y, p[2] * Math.cos(b) - x * Math.sin(b)];
  }
  var AXES = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = AXES.map(function (e) { var s = v.field * turned(e, v)[2]; return Math.abs(s) < 1e-9 ? 0 : s; }), on = q.map(function (s) { return s !== 0; });
      var many = on.filter(function (s) { return s; }).length;
      return { px: q[0], py: q[1], pz: q[2], can: (on[1] ? 1 : 0) + (on[2] ? 2 : 0), say: many === 0 ? "none" : many > 1 ? "mix" : "xyz"[on.indexOf(true)] };
    },
    draw: function (v, m, t) {
      var o = { turn: 25, tilt: 15, cx: 215, cy: 135, scale: 74 }, small = { turn: 25, tilt: 15, cx: 62, cy: 226, scale: 34 };
      var now = AT.map(function (p) { return turned([p[0], p[1], p[2] + 0.2], v); }), half = 0.65 * Math.abs(v.field);
      var pieces = S.molecule({ atoms: now.map(function (p, i) { return ["OHH"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1]] }, o, t.f2), start = S.place([0, 0, 0], small);
      if (v.field) now.forEach(function (p, i) { pieces.push(shot(p, [0, 0, (v.field > 0 ? 1 : -1) * (i ? 0.5 : -1)], 0.007 * Math.abs(v.field), o, t, "#111827")); });
      AXES.forEach(function (e, i) {
        var q = turned(e, v), a = S.place(room(q), small), b = S.place(room(q.map(function (s) { return 1.45 * s; })), small);
        pieces.push({ z: 90 + a.z, svg: arrow([start.x, start.y], [a.x, a.y], COLOUR[i], 2.6, t) + '<text class="lab" x="' + t.f2(b.x) + '" y="' + t.f2(b.y + 5) + '" text-anchor="middle">' + "xyz"[i] + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + (v.field ? arrow([405, 135 + (v.field > 0 ? half : -half)], [405, 135 - (v.field > 0 ? half : -half)], "#9A3412", 5, t) : "") +
        '<text class="lab" x="405" y="222" text-anchor="middle">' + (t.lang === "vi" ? "điện trường" : "field") + "</text>";
    },
  };
})());
