/* F7, chapter 5: methane in a cube with three arrows on it, under a turn and a flat mirror; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("arrows-in-space-under-s4", (function () {
  var S = chbSpace, W = 460, H = 290, Q = 0.6276, COLOUR = ["#9F1239", "#3F6212", "#475569"];
  var OLD = [[Q, Q, Q], [Q, -Q, -Q], [-Q, Q, -Q], [-Q, -Q, Q]];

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
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function far(p, places) {                                     // the distance from a point to the nearest of the places
    return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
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
  function short(x) {                                           // a number for the square: 0.77, and a real minus
    var s = Math.abs(x) < 0.005 ? "0" : Math.abs(Math.abs(x) - 1) < 0.005 ? "1" : Math.abs(x).toFixed(2);
    return (x <= -0.005 ? "\u2212" : "") + s;
  }
  function numbers(cx, cy, m, heads, colours, w, h, t) {        // a matrix with its middle at cx, cy
    var out = [], n = m.length, x0 = cx - n * w / 2, y0 = cy - n * h / 2, e;
    m.forEach(function (row, i) {
      row.forEach(function (x, j) {
        out.push('<text class="lab" x="' + t.f2(x0 + (j + 0.5) * w) + '" y="' + t.f2(y0 + (i + 0.5) * h + 5) + '" text-anchor="middle">' + short(x) + "</text>");
      });
    });
    heads.forEach(function (word, j) {
      out.push('<text class="lab" x="' + t.f2(x0 + (j + 0.5) * w) + '" y="' + t.f2(y0 - 8) + '" text-anchor="middle" style="fill:' + colours[j] + '">' + word + "</text>");
    });
    [-1, 1].forEach(function (s) {
      e = cx + s * (n * w / 2 + 2);
      out.push('<path d="M' + t.f2(e) + " " + t.f2(y0) + "Q" + t.f2(e + s * 12) + " " + t.f2(cy) + " " + t.f2(e) + " " + t.f2(y0 + n * h) + '" fill="none" stroke="#334155" stroke-width="1.5"/>');
    });
    return out.join("");
  }
  function square(v) {
    var g = v.by * Math.PI / 180, c = Math.cos(g), s = Math.sin(g);
    return [[c, -s, 0], [s, c, 0], [0, 0, v.mirror ? -1 : 1]];
  }
  function act(m, p) { return m.map(function (r) { return r[0] * p[0] + r[1] * p[1] + r[2] * p[2]; }); }
  function room(p) { return [p[1], p[2], p[0]]; }               // x to the reader, y to the right, z up
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = square(v), gap = Math.max.apply(null, OLD.map(function (p) { return far(act(m, p), OLD); })), full = v.by % 360 === 0;
      if (gap < 1e-9) gap = 0;
      return { gap: gap, say: gap === 0 ? (v.mirror ? "improper" : full ? "start" : "half") : !v.mirror && v.by % 180 === 90 ? "quarter" : full ? "flat" : "wrong" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 155, cy: 145, scale: 100 }, k = square(v), now = OLD.map(function (p) { return room(act(k, p)); });
      var mol = { atoms: [["C", 0, 0, 0]].concat(now.map(function (p) { return ["H"].concat(p); })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
      var pieces = S.molecule(mol, o, t.f2).concat(cube([Q, Q, Q], o, t), arrows([0, 0, 0], k, 0.85, o, t, true));
      OLD.forEach(function (p) { pieces.push(ring(room(p), 0.32, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.6" stroke-dasharray="5 4"')); });
      if (v.mirror) pieces = pieces.concat(sheet([0.95, 0, 0], [0, 0, 0.95], o, t));
      return decimals('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + numbers(372, 145, k, ["x", "y", "z"], COLOUR, 46, 38, t), t);
    },
  };
})());
