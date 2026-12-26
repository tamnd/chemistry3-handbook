/* F7, chapter 3: ammonia and boron trifluoride with an arrow, and where a move carries the arrow; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("the-arrow-must-stay", (function () {
  var S = chbSpace, W = 400, H = 290;
  var LIST = [
    { atoms: [["N", 0, -0.2862, 0], ["H", 0.9377, 0.0954, 0], ["H", -0.4689, 0.0954, 0.8121], ["H", -0.4689, 0.0954, -0.8121]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] },
    { atoms: [["B", 0, 0, 0], ["F", 1.307, 0, 0], ["F", -0.6535, 0, 1.1319], ["F", -0.6535, 0, -1.1319]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] }];
  function moved(p, k) {
    var a = (k - 3) * 2 * Math.PI / 3;
    return k === 0 ? p : k < 3 ? spin(p, 120 * k) : k === 6 ? [p[0], -p[1], p[2]] : flip(p, [-Math.sin(a), 0, -Math.cos(a)]);
  }
  function arrow(lean) { return [Math.sin(lean * Math.PI / 180), Math.cos(lean * Math.PI / 180), 0]; }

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
  function flip(p, w) {                                         // the mirror picture of p in the plane that stands on the direction w
    var n = w[0] * w[0] + w[1] * w[1] + w[2] * w[2], d = 2 * (w[0] * p[0] + w[1] * p[1] + w[2] * p[2]) / n;
    return [0, 1, 2].map(function (i) { return p[i] - d * w[i]; });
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
  function shaft(p, q, o, t, colour, wide, dash) {              // an arrow in space from p to q
    var a = S.place(p, o), b = S.place(q, o), n = Math.hypot(b.x - a.x, b.y - a.y), h = Math.min(11, 0.6 * n), x = (b.x - a.x) / (n || 1), y = (b.y - a.y) / (n || 1);
    var c = [b.x - h * x, b.y - h * y], w = 0.45 * h;
    return { z: (a.z + b.z) / 2 + 0.3, svg: '<path d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(c[0]) + " " + t.f2(c[1]) + '" stroke="' + colour + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + "/>" +
      '<path d="M' + t.f2(b.x) + " " + t.f2(b.y) + "L" + t.f2(c[0] - w * y) + " " + t.f2(c[1] + w * x) + "L" + t.f2(c[0] + w * y) + " " + t.f2(c[1] - w * x) + 'Z" fill="' + colour + '"/>' };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = arrow(v.lean), b = moved(a, v.do), x = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
      var off = Math.atan2(Math.hypot(x[0], x[1], x[2]), a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) * 180 / Math.PI;
      if (off < 1e-6) off = 0;
      return { apart: off, say: v.do === 0 ? "start" : v.do === 6 && v.pick === 1 ? "none" : off === 0 ? "stays" : "wrong" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 54 }, one = LIST[v.pick - 1], a = arrow(v.lean), b = moved(a, v.do), c;
      function far(p, k) { return p.map(function (x) { return k * x; }); }
      var pieces = S.molecule(one, o, t.f2).concat([shaft(far(a, 0.5), far(a, 2.2), o, t, "#BE123C", 3.4)]);
      if (m.apart > 0) pieces.push(shaft(far(b, 0.5), far(b, 2.2), o, t, "#6B7280", 2.6, true));
      if (v.do > 2 && v.do < 6) {
        c = (v.do - 3) * 2 * Math.PI / 3;
        pieces = pieces.concat(sheet([1.7 * Math.cos(c), 0, -1.7 * Math.sin(c)], [0, 1.7, 0], o, t));
      }
      if (v.do === 6) pieces = pieces.concat(sheet([1.7, 0, 0], [0, 0, 1.7], o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
