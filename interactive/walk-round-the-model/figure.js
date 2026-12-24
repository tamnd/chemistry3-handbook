/* F7, chapter 4: a walk round a table with a model of ammonia: the plan on the left, and what you see on the right; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("walk-round-the-model", (function () {
  var S = chbSpace, W = 460, H = 250, R = 0.9377, Y = -0.3816, PLACES = [0, 120, 240];

  function at(a, r, y) { return [r * Math.cos(a * Math.PI / 180), y, -r * Math.sin(a * Math.PI / 180)]; }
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
    model: function (v) {
      var old = PLACES.map(function (a) { return at(a, R, Y); });
      var gap = Math.max.apply(null, PLACES.map(function (a) { return far(at(a - v.walk, R, Y), old); }));
      if (gap < 1e-9) gap = 0;
      return { gap: gap, say: gap > 0 ? "between" : ["one", "two", "three"][Math.round(v.walk / 120) % 3] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], X = 115, Z = 125, SUB = ["\u2081", "\u2082", "\u2083"];
      function plan(a, r) { return [X + r * Math.cos(a * Math.PI / 180), Z - r * Math.sin(a * Math.PI / 180)]; }
      function line(p, q, look) { return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '" ' + look + "/>"; }
      out.push('<circle cx="' + X + '" cy="' + Z + '" r="62" fill="#EEF2F7" stroke="#334155" stroke-width="1.4"/>');
      PLACES.forEach(function (a, k) {
        var p = plan(a, 34), q = plan(a + 180, 82), here = m.gap === 0 && Math.round(v.walk / 120) % 3 === k;
        out.push(line(plan(a, 66), plan(a + 180, 68), 'stroke="#B45309" stroke-width="' + (here ? 2.6 : 1.2) + '" stroke-dasharray="6 4"'));
        out.push('<text class="lab" x="' + t.f2(q[0]) + '" y="' + t.f2(q[1] + 5) + '" text-anchor="middle">\u03c3' + SUB[k] + "</text>");
        out.push(line([X, Z], p, 'stroke="#334155" stroke-width="3"'), '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="8" fill="#fff" stroke="#334155" stroke-width="1.3"/>');
        q = plan(a, 80);
        out.push('<text class="lab" x="' + t.f2(q[0]) + '" y="' + t.f2(q[1] + 5) + '" text-anchor="middle">' + (k + 1) + "</text>");
      });
      out.push('<circle cx="' + X + '" cy="' + Z + '" r="11" fill="#0052CC"/>');
      var e = plan(v.walk, 104), f = plan(v.walk, 91);
      out.push(line(e, f, 'stroke="#BE123C" stroke-width="2.4"'), '<circle cx="' + t.f2(e[0]) + '" cy="' + t.f2(e[1]) + '" r="7" fill="#BE123C"/>');
      var o = { turn: 0, tilt: 14, cx: 345, cy: 122, scale: 76 }, now = PLACES.map(function (a) { return at(a - v.walk - 90, R, Y); });   // your eye is at 270 degrees
      var mol = { atoms: [["N", 0, 0, 0]].concat(now.map(function (p) { return ["H"].concat(p); })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] };
      var pieces = S.molecule(mol, o, t.f2), k = Math.round(v.walk / 120) % 3;
      pieces = pieces.concat(sheet(at(PLACES[k] - v.walk - 90, 1.15, 0), [0, 1.15, 0], o, t));
      out.push(S.paint(pieces));
      if (m.gap === 0) out.push(line([345, 28], [345, 222], 'stroke="#B45309" stroke-width="1.8" stroke-dasharray="6 4"'));
      out.push('<text class="lab" x="345" y="20" text-anchor="middle">\u03c3' + SUB[k] + "</text>");
      return out.join("");
    },
  };
})());
