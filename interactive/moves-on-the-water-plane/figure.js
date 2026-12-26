/* F7, chapter 6: water in the plane of y and z, and what its four moves do to four things; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("moves-on-the-water-plane", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", PURPLE = "#86198F";
  var WATER = { atoms: [["O", 0, 0.1173, 0], ["H", -0.7572, -0.4692, 0], ["H", 0.7572, -0.4692, 0]], bonds: [[0, 1, 1], [0, 2, 1]] };
  var SIGN = [[1, 1, 1], [-1, 1, -1], [-1, 1, 1], [1, 1, -1]];         // what a move does to the drawn directions right, up and toward the reader
  var WAY = [[0, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 0]], NAME = ["z", "", "x", "y"];
  function moved(p, k) { return p.map(function (x, i) { return x * SIGN[k][i]; }); }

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
      var w = WAY[v.thing - 1], b = moved(w, v.do), s = SIGN[v.do], n = w[0] * b[0] + w[1] * b[1] + w[2] * b[2];
      if (v.thing === 2) n *= s[0] * s[1] * s[2];
      return { number: n, say: v.do === 0 ? "start" : n === 1 ? "same" : "opposite" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 148, scale: 54 }, pieces = S.molecule(WATER, o, t.f2), w = WAY[v.thing - 1], b = moved(w, v.do);
      function far(p, k) { return p.map(function (q, i) { return k * q + (i === 1 ? 0.1173 : 0); }); }
      if (v.do === 1) pieces = pieces.concat(seg([0, -1.7, 0], [0, 1.9, 0], o, t, 'stroke="' + BLUE + '" stroke-width="2"'));
      if (v.do === 2) pieces = pieces.concat(sheet([0, 0, 1.5], [0, 1.5, 0], o, t));
      if (v.do === 3) pieces = pieces.concat(sheet([1.5, 0, 0], [0, 1.5, 0], o, t));
      if (v.thing === 2) pieces = pieces.concat(v.do ? bent(function (p) { return p; }, 0.85, o, t, "#6B7280", 1.8, true) : [], bent(function (p) { return moved(p, v.do); }, 1.3, o, t, PURPLE, 3.4));
      else {
        if (m.number < 0) pieces.push(shaft(far(w, 0.4), far(w, 1.6), o, t, "#6B7280", 1.8, true));
        pieces.push(shaft(far(b, 0.4), far(b, 1.7), o, t, "#BE123C", 3.6), word(far(b, 2), NAME[v.thing - 1], o, t, 0, 5));
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
