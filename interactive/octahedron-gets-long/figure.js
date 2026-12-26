/* F7, chapter 12: an octahedron that is pulled or pressed along z, and four of its turns; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("octahedron-gets-long", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  var MOVE = [[[0, 1, 0], 90, 4], [[0, 0, 1], 90, 4], [[0, 0, 1], 180, 2], [[1, 1, 1], 120, 3]];
  function shape(q) { return PLACES.map(function (p) { return p.map(function (x, i) { return x * (1 + (i === 1 ? 2 * q : -q)); }); }); }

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
  function ball(p, r, o, t, pale) {                             // a ligand
    return ring(p, r, o, t, pale ? 'fill="#FBF3DD" stroke="#D6B878" stroke-width="1.2"' : 'fill="#F3C97A" stroke="#A16207" stroke-width="1.5"');
  }
  function core(p, o, t) { var a = ring(p, 0.15, o, t, 'fill="#94A3B8" stroke="#1F2937" stroke-width="1.5"'); a.z += 0.1; return a; }  // the metal
  function sticks(places, o, t) {                               // from the metal to the ligands, behind the clouds
    var out = [], c = ring([0, 0, 0], 0.05, o, t, 'fill="#1F2937" stroke="#fff" stroke-width="1"');
    places.forEach(function (p) { out = out.concat(seg([0, 0, 0], p, o, t, 'stroke="#94A3B8" stroke-width="2.6"')); });
    out.forEach(function (q) { q.z -= 0.35; });
    c.z = 6;
    return out.concat([c]);
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }
  var ALL = (function () {                                      // the 48 moves of the octahedron: each axis goes to an axis, with a sign
    var out = [];
    [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].forEach(function (a) {
      [1, -1].forEach(function (i) { [1, -1].forEach(function (j) { [1, -1].forEach(function (k) { out.push(function (p) { return [i * p[a[0]], j * p[a[1]], k * p[a[2]]]; }); }); }); });
    });
    return out;
  })();
  function stays(list, f) {                                     // does the move f carry each place [x, y, z, kind] to a place of the same kind?
    return list.every(function (p) {
      var q = f(p);
      return list.some(function (r) { return r[3] === p[3] && Math.hypot(q[0] - r[0], q[1] - r[1], q[2] - r[2]) < 1e-6; });
    });
  }
  function left(list) { return ALL.filter(function (f) { return stays(list, f); }).length; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = shape(v.q), m = MOVE[v.move - 1];
      return { left: left(a), say: v.go === 0 ? "start" : v.go < 1 ? "way" : stays(a, function (p) { return about(p, m[0], m[1]); }) ? "stays" : "lost" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 72 }, a = shape(v.q), m = MOVE[v.move - 1], b = a.map(function (p) { return about(p, m[0], m[1] * v.go); });
      var pieces = sticks(b, o, t).concat([core([0, 0, 0], o, t)], axis(m[0], 1.72, m[2], o, t, false, BLUE));
      a.forEach(function (p) { pieces.push(ring(p, 0.2, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="5 4"')); });
      b.forEach(function (p, i) {
        pieces.push(ball(p, 0.17, o, t));
        if (i < 2 && v.q > 0) pieces.push(ring(p, 0.25, o, t, 'fill="none" stroke="#1D4ED8" stroke-width="2.2"'));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
