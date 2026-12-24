/* F7, chapter 1: ammonia that turns about its axis over three rings, which mark the old places of the hydrogen atoms; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("spin-ammonia-by-thirds", (function () {
  var S = chbSpace, W = 400, H = 270, R = 0.9377, Y = -0.3816, BLUE = "#1D4ED8";
  var OLD = [180, 300, 60].map(function (a) { return [R * Math.cos(a * Math.PI / 180), Y, -R * Math.sin(a * Math.PI / 180)]; });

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
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var gap = Math.max.apply(null, OLD.map(function (p) { return far(spin(p, v.by), OLD); }));
      if (gap < 1e-9) gap = 0;
      return { gap: gap, say: v.by % 360 === 0 ? "nothing" : gap === 0 ? "move" : "wrong" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 135, scale: 88 }, now = OLD.map(function (p) { return spin(p, v.by); });
      var mol = { atoms: [["N", 0, 0, 0]].concat(now.map(function (p) { return ["H"].concat(p); })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] };
      var pieces = S.molecule(mol, o, t.f2).concat(seg([0, -1, 0], [0, 1.2, 0], o, t, 'stroke="' + BLUE + '" stroke-width="2"'), [sign([0, 1.27, 0], 3, o, t, false, BLUE)]);
      OLD.forEach(function (p) { pieces.push(ring(p, 0.36, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.6" stroke-dasharray="5 4"')); });
      pieces.push(ring(now[0].map(function (x) { return 1.34 * x; }), 0.07, o, t, 'fill="#BE123C"'));
      pieces[pieces.length - 1].z += 0.5;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
