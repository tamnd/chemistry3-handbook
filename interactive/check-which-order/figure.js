/* F7, chapter 1: boron trifluoride and phosphorus pentafluoride, to turn about the upright axis over rings at the old places; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("check-which-order", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  function flat(r) { return [90, 210, 330].map(function (a) { return [r * Math.cos(a * Math.PI / 180), 0, -r * Math.sin(a * Math.PI / 180)]; }); }
  var LIST = [["B", flat(1.307)], ["P", flat(1.534).concat([[0, 1.577, 0], [0, -1.577, 0]])]];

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
  function far(p, places) {                                     // the distance from a point to the nearest of the places
    return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var old = LIST[v.pick - 1][1], miss = old.filter(function (p) { return far(spin(p, v.by), old) > 1e-6; }).length;
      return { miss: miss, say: v.by % 360 === 0 ? "nothing" : miss === 0 ? "move" : "wrong" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 60 }, f = LIST[v.pick - 1], now = f[1].map(function (p) { return spin(p, v.by); });
      var mol = { atoms: [[f[0], 0, 0, 0]].concat(now.map(function (p) { return ["F"].concat(p); })), bonds: now.map(function (p, i) { return [0, i + 1, 1]; }) };
      var pieces = S.molecule(mol, o, t.f2).concat(seg([0, -2.2, 0], [0, 2.2, 0], o, t, 'stroke="' + BLUE + '" stroke-width="2"'));
      f[1].forEach(function (p) { pieces.push(ring(p, 0.47, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.6" stroke-dasharray="5 4"')); });
      pieces.push(ring(now[0].map(function (x) { return 1.36 * x; }), 0.08, o, t, 'fill="#BE123C"'));
      pieces[pieces.length - 1].z += 0.5;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
