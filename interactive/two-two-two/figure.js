/* F7, chapter 7: the six forms with two corners of each of three colours, each beside its mirror image; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("two-two-two", (function () {
  var S = chbSpace, W = 400, H = 290;
  var FORM = ["BGRRGB", "RBBGGR", "BGGRRB", "GBBRRG", "RBGRGB", "RBRGGB"], HEAP = [6, 12, 12, 12, 24, 24];
  function image(p, q) { return spin([-p[0], p[1], p[2]], 90 * q); }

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
      var w = FORM[v.form - 1], n = 0;
      CORNER.forEach(function (p, i) {
        var q = image(p, v.quarter);
        CORNER.forEach(function (c, j) { if (Math.hypot(q[0] - c[0], q[1] - c[1], q[2] - c[2]) < 0.1 && w[i] !== w[j]) n++; });
      });
      return { other: n, heap: HEAP[v.form - 1], say: n === 0 ? "same" : v.form > 4 ? "hand" : "more" };
    },
    draw: function (v, m, t) {
      var w = FORM[v.form - 1], o = { turn: v.turn, tilt: v.tilt, cx: 103, cy: 145, scale: 72 }, pieces = body(w, function (p) { return p; }, 0.2, o, t);
      o = { turn: v.turn, tilt: v.tilt, cx: 297, cy: 145, scale: 72 };
      pieces = pieces.concat(body(w, function (p) { return image(p, v.quarter); }, 0.2, o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
