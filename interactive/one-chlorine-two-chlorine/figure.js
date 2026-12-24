/* F7, chapter 2: methane with 0 to 4 chlorine atoms in place of hydrogen atoms, and the axes and mirrors that are left; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("one-chlorine-two-chlorine", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var K = 1 / Math.sqrt(3), CORNERS = [[K, K, K], [-K, -K, K], [K, -K, -K], [-K, K, -K]];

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
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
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
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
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
  function orders(n) {                                          // the orders of the four corners that keep the first n among themselves
    var out = [], a, b, c, d;
    for (a = 0; a < 4; a++) for (b = 0; b < 4; b++) for (c = 0; c < 4; c++) {
      d = 6 - a - b - c;
      if (a !== b && a !== c && b !== c && [a, b, c, d].every(function (j, i) { return (i < n) === (j < n); })) out.push([a, b, c, d]);
    }
    return out;
  }
  function still(order) { return [0, 1, 2, 3].filter(function (i) { return order[i] === i; }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var all = orders(v.many);
      return { moves: all.length, threes: all.filter(function (p) { return still(p).length === 1; }).length / 2, mirrors: all.filter(function (p) { return still(p).length === 2; }).length,
        say: v.many % 4 === 0 ? "same" : v.many === 2 ? "two" : "one" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 62 }, all = orders(v.many), done = {};
      var mol = { atoms: [["C", 0, 0, 0]].concat(CORNERS.map(function (p, i) { var d = i < v.many ? 1.77 : 1.09; return [i < v.many ? "Cl" : "H", d * p[0], d * p[1], d * p[2]]; })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
      var pieces = S.molecule(mol, o, t.f2);
      if (v.many === 2) pieces = pieces.concat(axis([0, 0, 1], 1.9, 2, o, t, false, BLUE));
      all.forEach(function (p) {
        var s = still(p), a, b, u, w;
        if (s.length === 1 && !done[s[0]]) {
          done[s[0]] = true;
          pieces = pieces.concat(axis(CORNERS[s[0]], 2.2, 3, o, t, false, BLUE));
        }
        if (s.length === 2 && v.many % 4 !== 0) {               // the mirror holds the two corners that stay and the middle
          a = CORNERS[s[0]];
          b = CORNERS[s[1]];
          u = [0, 1, 2].map(function (i) { return (a[i] + b[i]) * 1.5 / (2 * K); });
          w = [0, 1, 2].map(function (i) { return (a[i] - b[i]) * 1.5 / (2 * K * Math.SQRT2); });
          pieces = pieces.concat(sheet(u, w, o, t));
        }
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
