/* F7, chapter 6: an arrow, a wheel and a pair of arrows in ammonia, after one of its six moves; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("arrow-wheel-and-pair", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", PURPLE = "#86198F", GREEN = "#0D9488";
  var AMMONIA = { atoms: [["N", 0, 0, 0], ["H", 0, -0.3816, 0.9377], ["H", 0.8121, -0.3816, -0.4689], ["H", -0.8121, -0.3816, -0.4689]], bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] };
  function moved(p, k) {
    var a = (k - 3) * 2 * Math.PI / 3;
    return k < 3 ? spin(p, 120 * k) : flip(p, [Math.cos(a), 0, -Math.sin(a)]);
  }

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
  function bent(f, y, o, t, colour, wide, dash) {                // a bent arrow round the axis at the height y, after the move f
    var out = [], k, n = 24, p = [], a, b, z;
    for (k = 0; k <= n; k++) { a = (30 + 280 * k / n) * Math.PI / 180; p.push(f([0.8 * Math.sin(a), y, 0.8 * Math.cos(a)])); }
    for (k = 0; k < n - 2; k++) {
      a = S.place(p[k], o);
      b = S.place(p[k + 1], o);
      z = (a.z + b.z) / 2 + 0.2;
      if (!dash || k % 2) out.push({ z: z, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + colour + '" stroke-width="' + wide + '"/>' });
    }
    out.push(shaft(p[n - 3], p[n], o, t, colour, wide));
    return out;
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var x = moved([0, 0, 1], v.do), y = moved([1, 0, 0], v.do), up = moved([0, 1, 0], v.do), n;
      n = v.thing === 1 ? up[1] : v.thing === 2 ? up[1] * (v.do < 3 ? 1 : -1) : x[2] + y[0];
      n = Math.round(1000 * n) / 1000 + 0;
      return { number: n, say: v.do === 0 ? "start" : v.thing === 3 ? (n === 0 ? "pairmirror" : "pairturn") : n === 1 ? "same" : "opposite" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 148, scale: 54 }, pieces = S.molecule(AMMONIA, o, t.f2), a = (v.do - 3) * 2 * Math.PI / 3;
      function now(p) { return moved(p, v.do); }
      function old(p) { return p; }
      if (v.do > 2) pieces = pieces.concat(sheet([1.5 * Math.sin(a), 0, 1.5 * Math.cos(a)], [0, 1.5, 0], o, t));
      if (v.thing === 1) pieces.push(shaft([0, 0.45, 0], [0, 1.95, 0], o, t, BLUE, 3.6));
      if (v.thing === 2) pieces = pieces.concat(v.do ? bent(old, 0.95, o, t, "#6B7280", 1.8, true) : [], bent(now, 1.4, o, t, PURPLE, 3.4));
      if (v.thing === 3) {
        [[[0, 0, 1], "#BE123C", "x"], [[1, 0, 0], GREEN, "y"]].forEach(function (e) {
          var b = now(e[0]);
          function far(p, k) { return p.map(function (q) { return k * q; }); }
          if (v.do) pieces.push(shaft(far(e[0], 0.4), far(e[0], 1.6), o, t, "#6B7280", 1.8, true));
          pieces.push(shaft(far(b, 0.4), far(b, 1.75), o, t, e[1], 3.4), word(far(b, 2.05), e[2], o, t, 0, 5));
        });
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
