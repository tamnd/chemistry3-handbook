/* F7, chapter 5: three arrows with the box on them, and the arrow y that you push through the plane of the other two; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("sign-of-the-volume", (function () {
  var S = chbSpace, W = 400, H = 290, COLOUR = ["#9F1239", "#3F6212", "#475569"];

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
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function arrow(p, q, colour, width, dash, t) {                // an arrow on the page
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 7 + 1.5 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 5 * Math.cos(a)) + '" y2="' + t.f2(q[1] - 5 * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"' +
      (dash ? ' stroke-dasharray="5 4"' : "") + '/><path d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.42) + "L" + back(-0.42) + 'Z" fill="' + colour + '"/>';
  }
  function arrows(p, m, r, o, t, names) {                       // the arrows x, y, z after the matrix m, from the point p. x is toward the reader, y right, z up
    var out = [];
    [0, 1, 2].forEach(function (j) {
      var d = [m[1][j], m[2][j], m[0][j]], q = [0, 1, 2].map(function (i) { return p[i] + r * d[i]; }), a = S.place(p, o), b = S.place(q, o);
      out = out.concat(seg(p, q, o, t, 'stroke="#FFFFFF" stroke-width="5"').map(function (e) { e.z -= 0.001; return e; }));
      out = out.concat(seg(p, q, o, t, 'stroke="' + COLOUR[j] + '" stroke-width="2.6"'));
      if (Math.hypot(a.x - b.x, a.y - b.y) > 6) out.push({ z: b.z + 0.1, svg: arrow([b.x - 0.02 * (b.x - a.x), b.y - 0.02 * (b.y - a.y)], [b.x, b.y], COLOUR[j], 2.6, false, t) });
      if (names) out.push(word([0, 1, 2].map(function (i) { return p[i] + (r + 0.22) * d[i]; }), "xyz"[j], o, t, 0, 5));
    });
    return out;
  }
  function square(v) {
    var g = v.by * Math.PI / 180, c = Math.cos(g), s = Math.sin(g);
    return [[c, -s * v.push, 0], [s, c * v.push, 0], [0, 0, 1]];
  }
  function room(p) { return [p[1], p[2], p[0]]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = square(v), d = m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
      if (Math.abs(d) < 1e-9) d = 0;
      return { volume: d, say: d === 0 ? "flat" : Math.abs(d - 1) < 1e-9 ? "right" : Math.abs(d + 1) < 1e-9 ? "left" : "squeezed" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 175, scale: 92 }, k = square(v), pieces = arrows([0, 0, 0], k, 1, o, t, true), i, a, b, bow = [], p, g;
      function spot(x, y, z) { return room(k.map(function (r) { return r[0] * x + r[1] * y + r[2] * z; })); }
      for (a = 0; a < 2; a++) {
        for (b = 0; b < 2; b++) {
          if (!a && !b) continue;
          [[spot(0, a, b), spot(1, a, b)], [spot(a, 0, b), spot(a, 1, b)], [spot(a, b, 0), spot(a, b, 1)]].forEach(function (e) {
            pieces = pieces.concat(seg(e[0], e[1], o, t, 'stroke="#94A3B8" stroke-width="1.4"'));
          });
        }
      }
      for (i = 0; i <= 20; i++) {                               // the way from x to y round the tip of z
        g = (0.08 + 0.84 * i / 20) * Math.PI / 2;
        p = S.place(spot(0.5 * Math.cos(g), 0.5 * Math.sin(g), 1), o);
        bow.push([p.x, p.y]);
      }
      var colour = m.volume < 0 ? "#7E22CE" : "#1D4ED8", end = bow.length - 1;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<path d="M' + bow.map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join("L") + '" fill="none" stroke="' + colour + '" stroke-width="2.2"/>' +
        arrow(bow[end - 2], bow[end], colour, 2.2, false, t);
    },
  };
})());
