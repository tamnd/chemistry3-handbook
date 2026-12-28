/* M2, Chapter 1: the cube of salt, its smallest cell and a cell of half the volume; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("cube-and-small-cell", (function () {
  var S = chbSpace, W = 440, H = 320;
  function at(p) { return [2.6 * (p[0] - 0.5), 2.6 * (p[2] - 0.5), -2.6 * (p[1] - 0.5)]; }      // x right, y away from the reader, z up
  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 10, a, b;
    function on(s) { return S.place(at([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); })), o); }
    for (k = 0; k < n; k++) {
      a = on(k / n);
      b = on((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function box(o0, E, o, t, look) {                             // the twelve edges of the box with the steps E that begins at o0
    var out = [];
    [0, 1, 2].forEach(function (i) { [0, 1].forEach(function (u) { [0, 1].forEach(function (v) {
      var j = (i + 1) % 3, m = (i + 2) % 3, a = o0.map(function (x, k) { return x + u * E[j][k] + v * E[m][k]; });
      out = out.concat(seg(a, a.map(function (x, k) { return x + E[i][k]; }), o, t, look));
    }); }); });
    return out;
  }
  function ions(o, t, hi) {                                     // chloride large and green, sodium small and violet
    var out = [], i, j, k, q, na;
    for (i = 0; i <= hi; i++) for (j = 0; j <= 2; j++) for (k = 0; k <= 2; k++) {
      na = (i + j + k) % 2;
      q = S.place(at([i / 2, j / 2, k / 2]), o);
      out.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2((na ? 7 : 11) * q.f) + '" fill="' + (na ? "#A78BFA" : "#4ADE80") + '" stroke="#111827"/>' });
    }
    return out;
  }
  function mark(p, o, t, colour) {                              // a point of the lattice
    var q = S.place(at(p), o), x = q.x, y = q.y, r = 7 * q.f;
    return { z: q.z + 0.2, svg: '<path d="M' + t.f2(x - r) + " " + t.f2(y) + "L" + t.f2(x) + " " + t.f2(y - r) + "L" + t.f2(x + r) + " " + t.f2(y) + "L" + t.f2(x) + " " + t.f2(y + r) + 'Z" fill="' + colour + '" stroke="#FFFFFF" stroke-width="1.5"/>' };
  }
  var CUBE = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  var A = 564.01, CELLS = {
    1: { o: [0, 0, 0], e: CUBE, say: "cube" },
    2: { o: [0, 0, 0], e: [[0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]], say: "small" },
    3: { o: [0, 0.5, 0], e: [[0.5, 0.5, 0], [0.5, -0.5, 0], [0, 0, 1]], say: "half" },
  };
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var c = CELLS[v.which], e = c.e, l = e.map(function (x) { return Math.sqrt(dot(x, x)); });
      var vol = Math.abs(e[0][0] * (e[1][1] * e[2][2] - e[1][2] * e[2][1]) - e[0][1] * (e[1][0] * e[2][2] - e[1][2] * e[2][0]) + e[0][2] * (e[1][0] * e[2][1] - e[1][1] * e[2][0]));
      return { pairs: 4 * vol, edge: A * Math.min.apply(null, l), angle: Math.acos(dot(e[0], e[1]) / l[0] / l[1]) * 180 / Math.PI, volume: vol * Math.pow(A / 1000, 3), say: c.say };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 160, scale: 72 }, c = CELLS[v.which], pieces = ions(o, t, 2);
      pieces = pieces.concat(box([0, 0, 0], CUBE, o, t, 'stroke="#64748B" stroke-width="1.5"'), box(c.o, c.e, o, t, 'stroke="#1D4ED8" stroke-width="4"'));
      pieces.push(mark(c.o, o, t, "#B45309"));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
