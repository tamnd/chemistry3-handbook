/* F7, chapter 8: a mixture of the two stretches of ammonia in the row E; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("pair-that-mixes", (function () {
  var S = chbSpace, W = 440, H = 280, AT = [[0.0, 0.0, 0.0], [0.9373, 0.0, -0.3815], [-0.4687, 0.8118, -0.3815], [-0.4687, -0.8118, -0.3815]];
  var ONE = [[-0.1019, 0.0, 0.0], [0.9233, 0.0, -0.3841], [0.2461, -0.391, 0.192], [0.2461, 0.391, 0.192]], TWO = [[0.0, -0.1019, 0.0], [0.0, 0.0204, 0.0], [-0.391, 0.6976, -0.3326], [0.391, 0.6976, 0.3326]];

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
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function clean(x) { return Math.abs(x) < 1e-9 ? 0 : x; }
  function mixed(v) { var a = v.mix * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return ONE.map(function (p, i) { return p.map(function (x, n) { return c * x + s * TWO[i][n]; }); }); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.mix * Math.PI / 180, u = mixed(v), d = [1, 2, 3].map(function (i) {
        var L = Math.hypot(AT[i][0], AT[i][1], AT[i][2]);
        return clean([0, 1, 2].reduce(function (sum, n) { return sum + (u[i][n] - u[0][n]) * AT[i][n] / L; }, 0));
      });
      return { first: clean(Math.cos(a)), second: clean(Math.sin(a)), one: d[0], two: d[1], three: d[2], say: v.mix % 360 === 0 ? "first" : v.mix % 120 === 0 ? "turned" : v.mix === 90 ? "second" : "mixed" };
    },
    draw: function (v, m, t) {
      var o = { turn: 90, tilt: 90, cx: 220, cy: 140, scale: 88 }, now = AT, u = mixed(v), pieces = S.molecule({ atoms: now.map(function (p, i) { return ["NHHH"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] }, o, t.f2);
      AT.forEach(function (p, i) {
        pieces.push(shot(p, u[i], 0.5, o, t, "#111827"));
        if (i) pieces.push(word(room([0.62 * p[0] - 0.24 * p[1], 0.62 * p[1] + 0.24 * p[0], p[2]]), String(i), o, t, 0, 5));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
