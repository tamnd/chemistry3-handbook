/* F7, chapter 3: the paper with four flaps, its picture in a mirror that lies flat, and a turn about the upright axis; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("s4-covers-itself", (function () {
  var S = chbSpace, W = 400, H = 290, GREEN = "#0D9488";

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
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function far(p, places) {                                     // the distance from a point to the nearest of the places
    return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  // the square paper with half side 1; flap k starts at the right corner of its side, seen from outside, and goes up for an even k
  function flap(k) {
    var a = k * Math.PI / 2, c = Math.round(Math.cos(a)), s = Math.round(Math.sin(a)), up = k % 2 ? -0.62 : 0.62;
    function foot(u) { return [c - u * s, 0, -(s + u * c)]; }
    var p = foot(0.38), q = foot(1);
    return [p, q, [q[0], up, q[2]], [p[0], up, p[2]]];
  }
  var FLAPS = [0, 1, 2, 3].map(flap);
  function middle(f) { return [0, 1, 2].map(function (i) { return (f[0][i] + f[1][i] + f[2][i] + f[3][i]) / 4; }); }
  function empty(move) {                                        // how many flaps the move carries to a place without a flap
    return FLAPS.filter(function (f) { return far(move(middle(f)), FLAPS.map(middle)) > 1e-6; }).length;
  }
  function face(points, o, t, look, lift) {
    var a = points.map(function (p) { return S.place(p, o); });
    return { z: a.reduce(function (s, q) { return s + q.z; }, 0) / a.length + (lift || 0), svg: '<path d="M' + a.map(function (q) { return t.f2(q.x) + " " + t.f2(q.y); }).join("L") + 'Z" ' + look + "/>" };
  }
  function paper(move, o, t) {                                  // the paper after the move, and the old places of the flaps as red broken lines
    var out = [], i, j, m = 6;
    for (i = 0; i < m; i++) {
      for (j = 0; j < m; j++) {
        out.push(face([[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]].map(function (q) { return move([2 * q[0] / m - 1, 0, 2 * q[1] / m - 1]); }), o, t, 'fill="#E8EEF9" stroke="#E8EEF9" stroke-width="1"'));
      }
    }
    [[-1, -1, 1, -1], [1, -1, 1, 1], [1, 1, -1, 1], [-1, 1, -1, -1]].forEach(function (e) { out = out.concat(seg(move([e[0], 0, e[1]]), move([e[2], 0, e[3]]), o, t, 'stroke="#334155" stroke-width="1.8"')); });
    FLAPS.forEach(function (f, k) {
      out.push(face(f.map(move), o, t, 'fill="#C9D6EC" fill-opacity="0.9" stroke="#334155" stroke-width="1.8" stroke-linejoin="round"', 0.02));
      out.push(face(f, o, t, 'fill="none" stroke="#BE123C" stroke-width="1.8" stroke-dasharray="6 4"', 3));
      if (k === 0) { var d = ring(move(middle(f)), 0.07, o, t, 'fill="#BE123C"'); d.z += 0.1; out.push(d); }
    });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = empty(function (p) { return spin(v.flat ? [p[0], -p[1], p[2]] : p, v.by); });
      return { miss: miss, say: miss ? (v.flat ? "picture" : "wrong") : v.flat ? "both" : v.by % 360 === 0 ? "start" : "half" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 76 };
      var pieces = paper(function (p) { return spin(v.flat ? [p[0], -p[1], p[2]] : p, v.by); }, o, t).concat(axis([0, 1, 0], 1.2, 4, o, t, true, GREEN));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
