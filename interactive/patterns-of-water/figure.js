/* F7, chapter 8: the three vibrations of water, moved by hand; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("patterns-of-water", (function () {
  var S = chbSpace, W = 440, H = 270, AT = [[0.0, 0.0, 0.0], [0.0, -0.7574, -0.5866], [0.0, 0.7574, -0.5866]];
  var SHAKE = [[[0.0, 0.0, 0.0938], [0.0, 0.6675, -0.7446], [0.0, -0.6675, -0.7446]], [[0.0, 0.0, -0.0785], [0.0, 0.7823, 0.6229], [0.0, -0.7823, 0.6229]], [[0.0, 0.0996, 0.0], [0.0, -0.7906, -0.6124], [0.0, -0.7906, 0.6124]]], ROW = ["A\u2081", "A\u2081", "B\u2082"], PLACE = [1595, 3657, 3756];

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
  function moved(v) { return AT.map(function (p, i) { return p.map(function (x, n) { return x + 0.25 * v.swing / 100 * SHAKE[v.pattern - 1][i][n]; }); }); }
  function read(p) { var a = sub(p[1], p[0]), b = sub(p[2], p[0]); return [long(a), long(b), angle(a, b)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = read(AT), b = read(moved(v)), d = b.map(function (x, i) { return Math.abs(x - a[i]) < 1e-9 ? 0 : x - a[i]; });
      return { one: d[0], two: d[1], bend: d[2], say: v.swing === 0 ? "rest" : ["bend", "both", "against"][v.pattern - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: 0, tilt: 0, cx: 220, cy: 95, scale: 125 }, now = moved(v), pieces = S.molecule({ atoms: now.map(function (p, i) { return ["OHH"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1]] }, o, t.f2);
      AT.forEach(function (p, i) {
        var a = S.place(room(p), o);
        pieces.push(shot(now[i], SHAKE[v.pattern - 1][i], 0.45, o, t, "#111827"));
        pieces.push({ z: -9, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2((i ? 0.25 : 0.36) * 125) + '" fill="none" stroke="#94A3B8" stroke-dasharray="4 4"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="14" y="26" style="font-size:16px">' + ROW[v.pattern - 1] + '</text><text class="lab" x="426" y="26" text-anchor="end" style="font-size:14px">' + PLACE[v.pattern - 1] + " cm\u207b\u00b9</text>";
    },
  };
})());
