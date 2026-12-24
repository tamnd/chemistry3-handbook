/* F7, chapter 8: water with nine arrows that turns about its axis, with the old arrows in grey; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("half-turn-of-nine-arrows", (function () {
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
  function far(p, places) {                                     // the distance from a point to the nearest of the places
    return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
  }
  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function spun(p, v) {
    var a = v.by * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
    return [c * p[0] - s * p[1], s * p[0] + c * p[1], p[2]];
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var gap = far(spun(AT[1], v), AT), sum = 1 + 2 * Math.cos(v.by * Math.PI / 180);
      return { sum: Math.abs(sum) < 1e-9 ? 0 : sum, gap: gap < 1e-9 ? 0 : gap, say: v.by % 360 === 0 ? "start" : v.by === 180 ? "half" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 135, scale: 86 }, now = AT.map(function (p) { return spun(p, v); }), pieces = S.molecule({ atoms: now.map(function (p, i) { return ["OHH"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1]] }, o, t.f2);
      pieces = pieces.concat(seg([0, -1.0, 0], [0, 1.05, 0], o, t, 'stroke="#1D4ED8" stroke-width="1.6"'), [sign([0, 1.13, 0], 2, o, t, false, "#1D4ED8")]);
      now.forEach(function (p, i) {
        [0, 1, 2].forEach(function (j) {
          var u = [0, 0, 0];
          u[j] = 1;
          if (v.by % 360 !== 0) pieces.push(shot(AT[i], u, 0.42, o, t, "#B8C0CC"));
          pieces.push(shot(p, spun(u, v), 0.42, o, t, COLOUR[j]));
        });
        if (i) pieces.push(word([1.42 * p[1], 1.42 * p[2] - 0.1, 1.42 * p[0]], "H" + i, o, t, 0, 5));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
