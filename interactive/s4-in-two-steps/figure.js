/* F7, chapter 1: methane in a cube, with a turn about the upright axis and a flat mirror that you can switch on; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("s4-in-two-steps", (function () {
  var S = chbSpace, W = 400, H = 300, GREEN = "#0D9488", OLD = [[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1]];

  function spin(p, deg) {                                       // a turn about the upright axis, against the clock from the top
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
    return [p[0] * c + p[2] * s, p[1], p[2] * c - p[0] * s];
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
  function cube(half, o, t) {                                   // the twelve edges of a box
    var out = [];
    [0, 1, 2].forEach(function (i) {
      [[-1, -1], [-1, 1], [1, -1], [1, 1]].forEach(function (s) {
        var p = [0, 0, 0], q;
        p[(i + 1) % 3] = s[0] * half[(i + 1) % 3];
        p[(i + 2) % 3] = s[1] * half[(i + 2) % 3];
        q = p.slice();
        p[i] = -half[i];
        q[i] = half[i];
        out = out.concat(seg(p, q, o, t, 'stroke="#94A3B8" stroke-width="1.3"'));
      });
    });
    return out;
  }
  function moved(p, v) {                                          // the turn, and then the mirror across the axis when flat is 1
    var q = spin(p, v.by);
    return [q[0], v.flat ? -q[1] : q[1], q[2]];
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = OLD.filter(function (p) { return far(moved(p, v), OLD) > 1e-6; }).length;
      return { miss: miss, say: miss ? (v.flat ? "wrongboth" : "wrong") : v.flat ? "both" : v.by % 360 === 0 ? "start" : "turn" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 152, scale: 60 }, now = OLD.map(function (p) { return moved(p, v); });
      var mol = { atoms: [["C", 0, 0, 0]].concat(now.map(function (p) { return ["H"].concat(p); })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
      var pieces = S.molecule(mol, o, t.f2).concat(cube([1, 1, 1], o, t), seg([0, -1.5, 0], [0, 1.5, 0], o, t, 'stroke="' + GREEN + '" stroke-width="2"'), [sign([0, 1.6, 0], 4, o, t, true, GREEN)]);
      OLD.forEach(function (p) { pieces.push(ring(p, 0.33, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.7" stroke-dasharray="5 4"')); });
      if (v.flat) pieces = pieces.concat(sheet([1.3, 0, 0], [0, 0, 1.3], o, t));
      pieces.push(ring(now[0].map(function (x) { return 1.34 * x; }), 0.07, o, t, 'fill="#BE123C"'));
      pieces[pieces.length - 1].z += 0.5;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
