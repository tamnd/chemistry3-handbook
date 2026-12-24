/* F7, chapter 7: the twenty drawings of an octahedron with three red and three blue corners; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("three-and-three", (function () {
  var S = chbSpace, W = 400, H = 290;
  var TRIPLE = [[1, 2, 3], [1, 2, 4], [1, 2, 5], [1, 2, 6], [1, 3, 4], [1, 3, 5], [1, 3, 6], [1, 4, 5], [1, 4, 6], [1, 5, 6], [2, 3, 4], [2, 3, 5], [2, 3, 6], [2, 4, 5], [2, 4, 6], [2, 5, 6], [3, 4, 5], [3, 4, 6], [3, 5, 6], [4, 5, 6]];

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
      var p = TRIPLE[v.drawing - 1], n = (p[0] + p[1] === 7) + (p[0] + p[2] === 7) + (p[1] + p[2] === 7), k, same = 0;
      for (k = 0; k < 20; k++) if (((TRIPLE[k][0] + TRIPLE[k][1] === 7) + (TRIPLE[k][0] + TRIPLE[k][2] === 7) + (TRIPLE[k][1] + TRIPLE[k][2] === 7)) === n) same++;
      return { opposite: n, heap: same, say: n ? "mer" : "fac" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 100 }, w = [1, 2, 3, 4, 5, 6].map(function (n) { return TRIPLE[v.drawing - 1].indexOf(n) < 0 ? "B" : "R"; }).join("");
      var pieces = body(w, function (p) { return p; }, 0.19, o, t);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
