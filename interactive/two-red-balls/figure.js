/* F7, chapter 7: an octahedron with two red and four blue corners, and one turn of each class; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("two-red-balls", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var PAIR = [[1, 6], [2, 5], [3, 4], [1, 2], [1, 3], [1, 4], [1, 5], [2, 3], [2, 4], [2, 6], [3, 5], [3, 6], [4, 5], [4, 6], [5, 6]];
  var WAY = [[0, 1, 0], [1, 1, 1], [1, 0, 1], [0, 1, 0], [0, 1, 0]], ANGLE = [0, 120, 180, 90, 180], SIGN = [0, 3, 2, 4, 2];
  function word(k) { return [1, 2, 3, 4, 5, 6].map(function (n) { return PAIR[k - 1].indexOf(n) < 0 ? "B" : "R"; }).join(""); }
  function same(w, d) {                                         // does the turn d leave the drawing w as it is?
    return CORNER.every(function (p, i) {
      var q = about(p, WAY[d], ANGLE[d]);
      return CORNER.every(function (c, j) { return Math.hypot(q[0] - c[0], q[1] - c[1], q[2] - c[2]) > 0.1 || w[i] === w[j]; });
    });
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
  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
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
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  var CORNER = [[0, 1, 0], [0, 0, 1], [1, 0, 0], [-1, 0, 0], [0, 0, -1], [0, -1, 0]];      // the points 1 to 6; opposite ones add up to 7
  var LOOK = { R: "#BE123C", B: "#A9C6F5", G: "#4FA36B" };
  function body(word, f, r, o, t) {                             // an octahedron with coloured corners after the move f
    var out = [], p = CORNER.map(f), s = r / Math.SQRT2;
    function mix(a, b, k) { return a.map(function (x, i) { return x + k * (b[i] - x); }); }
    p.forEach(function (a, i) {
      p.forEach(function (b, j) {
        var red = word[i] === "R" && word[j] === "R";
        if (i < j && i + j !== 5) out = out.concat(seg(mix(a, b, s), mix(b, a, s), o, t, red ? 'stroke="#BE123C" stroke-width="4"' : 'stroke="#475569" stroke-width="1.6"'));
      });
      var c = ring(a, r, o, t, 'fill="' + LOOK[word[i]] + '" stroke="#1F2937" stroke-width="1.2"');
      out.push(c);
      if (word[i] === "G") { c = ring(a, 0.3 * r, o, t, 'fill="#fff"'); c.z += 0.01; out.push(c); }
    });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = 0, k;
      for (k = 1; k <= 15; k++) if (same(word(k), v.do)) n++;
      return { angle: v.drawing <= 3 ? 180 : 90, stay: n, say: v.do === 0 ? "none" : v.go < 100 ? "way" : same(word(v.drawing), v.do) ? "same" : v.drawing <= 3 ? "three" : "twelve" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 84 }, w = word(v.drawing), pieces;
      pieces = body(w, function (p) { return about(p, WAY[v.do], ANGLE[v.do] * v.go / 100); }, 0.19, o, t);
      CORNER.forEach(function (p, i) { if (w[i] === "R") pieces.push(ring(p, 0.26, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.6" stroke-dasharray="5 4"')); });
      if (v.do) pieces = pieces.concat(axis(WAY[v.do], 1.42, SIGN[v.do], o, t, false, BLUE));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
