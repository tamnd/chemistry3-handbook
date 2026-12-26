/* F7, chapter 3: hydrogen peroxide whose twist goes from one hand through the flat shape to the other hand; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("peroxide-that-wobbles", (function () {
  var S = chbSpace, W = 400, H = 290;
  function shape(twist) {                                       // the O-O bond along x, and the half of the twist at each end
    var a = 100 * Math.PI / 180, half = 1.4518 / 2, along = -0.962 * Math.cos(a), off = 0.962 * Math.sin(a), b = twist * Math.PI / 360;
    return { atoms: [["O", half, 0, 0], ["O", -half, 0, 0], ["H", half + along, off * Math.cos(b), off * Math.sin(b)], ["H", -half - along, off * Math.cos(b), -off * Math.sin(b)]],
      bonds: [[0, 1, 1], [0, 2, 1], [1, 3, 1]] };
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
      return { other: 360 - v.twist, say: v.twist < 180 ? "one" : v.twist > 180 ? "two" : "flat" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 82 }, pieces = S.molecule(shape(v.twist), o, t.f2);
      if (v.twist === 180) pieces = pieces.concat(sheet([1.4, 0, 0], [0, 0, 1.15], o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
