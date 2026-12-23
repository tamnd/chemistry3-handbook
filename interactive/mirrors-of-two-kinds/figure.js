/* F7, chapter 4: xenon tetrafluoride with one of its four upright mirrors, which a turn carries along; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("mirrors-of-two-kinds", (function () {
  var S = chbSpace, W = 400, H = 290, R = 1.9349, START = [0, 90, 45, 135], OLD = [0, 90, 180, 270];

  function at(a, r, y) { return [r * Math.cos(a * Math.PI / 180), y, -r * Math.sin(a * Math.PI / 180)]; }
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
  function far(p, places) {                                     // the distance from a point to the nearest of the places
    return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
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
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var old = OLD.map(function (a) { return at(a, R, 0); }), gap = Math.max.apply(null, OLD.map(function (a) { return far(at(a + v.by, R, 0), old); }));
      var now = (START[v.pick - 1] + v.by) % 180, hit = START.indexOf(now) + 1;
      if (gap < 1e-9) gap = 0;
      return { at: now, gap: gap, say: v.by % 360 === 0 ? "start" : hit === 0 ? "none" : (hit < 3) !== (v.pick < 3) ? "other" : hit === v.pick ? "itself" : "partner" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 56 }, now = OLD.map(function (a) { return at(a + v.by, R, 0); });
      var mol = { atoms: [["Xe", 0, 0, 0]].concat(now.map(function (p) { return ["F"].concat(p); })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
      var pieces = S.molecule(mol, o, t.f2);
      OLD.forEach(function (a) { pieces.push(ring(at(a, R, 0), 0.47, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.6" stroke-dasharray="5 4"')); });
      START.forEach(function (a, i) {                           // the four old places of the mirrors
        pieces = pieces.concat(seg(at(a, 2.75, 0), at(a + 180, 2.75, 0), o, t, 'stroke="#B45309" stroke-width="' + (i < 2 ? 2 : 1.2) + '" stroke-opacity="0.55"'));
      });
      pieces = pieces.concat(sheet(at(m.at, 2.5, 0), [0, 1.3, 0], o, t));
      pieces.push(ring(now[0].map(function (x) { return 1.27 * x; }), 0.09, o, t, 'fill="#BE123C"'));
      pieces[pieces.length - 1].z += 0.5;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
