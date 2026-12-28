/* M2, Chapter 1: the points of the lattice of salt, laid on chloride, on sodium or on nothing; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("one-lattice-three-places", (function () {
  var S = chbSpace, W = 440, H = 320;
  function at(p) { return [2.6 * (p[0] - 0.5), 2.6 * (p[2] - 0.5), -2.6 * (p[1] - 0.5)]; }      // x right, y away from the reader, z up
  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 10, a, b;
    function on(s) { return S.place(at([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); })), o); }
    for (k = 0; k < n; k++) {
      a = on(k / n);
      b = on((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function box(o0, E, o, t, look) {                             // the twelve edges of the box with the steps E that begins at o0
    var out = [];
    [0, 1, 2].forEach(function (i) { [0, 1].forEach(function (u) { [0, 1].forEach(function (v) {
      var j = (i + 1) % 3, m = (i + 2) % 3, a = o0.map(function (x, k) { return x + u * E[j][k] + v * E[m][k]; });
      out = out.concat(seg(a, a.map(function (x, k) { return x + E[i][k]; }), o, t, look));
    }); }); });
    return out;
  }
  function ions(o, t, hi) {                                     // chloride large and green, sodium small and violet
    var out = [], i, j, k, q, na;
    for (i = 0; i <= hi; i++) for (j = 0; j <= 2; j++) for (k = 0; k <= 2; k++) {
      na = (i + j + k) % 2;
      q = S.place(at([i / 2, j / 2, k / 2]), o);
      out.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2((na ? 7 : 11) * q.f) + '" fill="' + (na ? "#A78BFA" : "#4ADE80") + '" stroke="#111827"/>' });
    }
    return out;
  }
  function mark(p, o, t, colour) {                              // a point of the lattice
    var q = S.place(at(p), o), x = q.x, y = q.y, r = 7 * q.f;
    return { z: q.z + 0.2, svg: '<path d="M' + t.f2(x - r) + " " + t.f2(y) + "L" + t.f2(x) + " " + t.f2(y - r) + "L" + t.f2(x + r) + " " + t.f2(y) + "L" + t.f2(x) + " " + t.f2(y + r) + 'Z" fill="' + colour + '" stroke="#FFFFFF" stroke-width="1.5"/>' };
  }
  var CUBE = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  var A = 564.01, F = [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = Math.round(2 * v.first), far = Math.abs(v.first - n / 2);
      return { points: 4, far: far * A, say: far > 1e-6 ? "nothing" : n % 2 ? "sodium" : "chloride" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 175, cy: 160, scale: 45 }, s = v.first, pieces = ions(o, t, 4);
      pieces = pieces.concat(box([s, 0, 0], CUBE, o, t, 'stroke="#0F766E" stroke-width="2.5"'));
      F.forEach(function (p) { [0, 1].forEach(function (i) { [0, 1].forEach(function (j) { [0, 1].forEach(function (k) {
        var q = [p[0] + i, p[1] + j, p[2] + k];
        if (Math.max(q[0], q[1], q[2]) <= 1) pieces.push(mark([q[0] + s, q[1], q[2]], o, t, "#111827"));
      }); }); }); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
