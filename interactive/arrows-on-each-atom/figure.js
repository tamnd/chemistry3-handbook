/* F7, chapter 5: water with three arrows on each atom, under each of its four moves; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("arrows-on-each-atom", (function () {
  var S = chbSpace, W = 400, H = 280, COLOUR = ["#9F1239", "#3F6212", "#475569"];
  var DIAGONAL = [[1, 1, 1], [-1, -1, 1], [1, -1, 1], [-1, 1, 1]], SPOTS = [["O", 0, 0, 0.1173], ["H", 0, -0.7572, -0.4692], ["H", 0, 0.7572, -0.4692]];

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
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function arrow(p, q, colour, width, dash, t) {                // an arrow on the page
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 7 + 1.5 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 5 * Math.cos(a)) + '" y2="' + t.f2(q[1] - 5 * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"' +
      (dash ? ' stroke-dasharray="5 4"' : "") + '/><path d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.42) + "L" + back(-0.42) + 'Z" fill="' + colour + '"/>';
  }
  function arrows(p, m, r, o, t, names) {                       // the arrows x, y, z after the matrix m, from the point p. x is toward the reader, y right, z up
    var out = [];
    [0, 1, 2].forEach(function (j) {
      var d = [m[1][j], m[2][j], m[0][j]], q = [0, 1, 2].map(function (i) { return p[i] + r * d[i]; }), a = S.place(p, o), b = S.place(q, o);
      out = out.concat(seg(p, q, o, t, 'stroke="#FFFFFF" stroke-width="5"').map(function (e) { e.z -= 0.001; return e; }));
      out = out.concat(seg(p, q, o, t, 'stroke="' + COLOUR[j] + '" stroke-width="2.6"'));
      if (Math.hypot(a.x - b.x, a.y - b.y) > 6) out.push({ z: b.z + 0.1, svg: arrow([b.x - 0.02 * (b.x - a.x), b.y - 0.02 * (b.y - a.y)], [b.x, b.y], COLOUR[j], 2.6, false, t) });
      if (names) out.push(word([0, 1, 2].map(function (i) { return p[i] + (r + 0.22) * d[i]; }), "xyz"[j], o, t, 0, 5));
    });
    return out;
  }
  function sheet(u, w, o, t) {                                  // a mirror through the middle: a square in small pieces that one can see through
    var out = [], i, j, m = 8;
    function at(a, b) { return S.place([0, 1, 2].map(function (k) { return (2 * a / m - 1) * u[k] + (2 * b / m - 1) * w[k]; }), o); }
    for (i = 0; i < m; i++) {
      for (j = 0; j < m; j++) {
        var c = [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)];
        out.push({ z: (c[0].z + c[2].z) / 2, svg: '<path fill="#B45309" fill-opacity="0.22" d="M' + c.map(function (q) { return t.f2(q.x) + " " + t.f2(q.y); }).join("L") + 'Z"/>' });
      }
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
  function go(p, d) { return [1, 2, 3].map(function (i) { return p[i] * d[i - 1]; }); }
  function room(p) { return [p[1], p[2], p[0]]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var d = DIAGONAL[v.move - 1], n = { keep: 0, opposite: 0, gone: 0 };
      SPOTS.forEach(function (p) {
        var q = go(p, d), home = Math.hypot(q[0] - p[1], q[1] - p[2], q[2] - p[3]) < 1e-9;
        d.forEach(function (x) { n[home ? (x > 0 ? "keep" : "opposite") : "gone"] += 1; });
      });
      n.say = ["nothing", "turn", "across", "along"][v.move - 1];
      return n;
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 130, scale: 110 }, d = DIAGONAL[v.move - 1], now = SPOTS.map(function (p) { return room(go(p, d)); });
      var mol = { atoms: now.map(function (p, i) { return [SPOTS[i][0]].concat(p); }), bonds: [[0, 1, 1], [0, 2, 1]] }, pieces = S.molecule(mol, o, t.f2);
      var k = [[d[0], 0, 0], [0, d[1], 0], [0, 0, d[2]]];
      now.forEach(function (p, i) {
        pieces = pieces.concat(arrows(p, k, 0.55, o, t, i === 1));
        if (i) pieces.push(word([p[0], p[1] - 0.42, p[2]], String(i), o, t, 0, 5));
      });
      if (v.move === 2) pieces = pieces.concat(seg([0, -0.9, 0], [0, 0.95, 0], o, t, 'stroke="#1D4ED8" stroke-width="2"'), [sign([0, 1.0, 0], 2, o, t, false, "#1D4ED8")]);
      if (v.move === 3) pieces = pieces.concat(sheet([0, 0, 0.8], [0, 0.9, 0], o, t));
      if (v.move === 4) pieces = pieces.concat(sheet([1.1, 0, 0], [0, 0.9, 0], o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
