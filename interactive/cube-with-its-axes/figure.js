/* F7, chapter 11: a cube that turns about one of its thirteen axes; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("cube-with-its-axes", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var AXIS = [[0, 1, 0], [0, 0, 1], [1, 0, 0], [1, 1, 1], [-1, 1, 1], [-1, 1, -1], [1, 1, -1], [1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 0], [1, -1, 0]];
  function order(a) { return [4, 2, 3][Math.abs(a[0]) + Math.abs(a[1]) + Math.abs(a[2]) - 1]; }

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
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }
  function box(f, look, o, t) {                                 // the edges of a cube with its corners at the distance 1, after the move f
    var out = [], h = 1 / Math.sqrt(3), i, a, b;
    for (i = 0; i < 12; i++) {
      a = [0, 0, 0];
      a[(i % 3 + 1) % 3] = i < 6 ? h : -h;
      a[(i % 3 + 2) % 3] = Math.floor(i / 3) % 2 ? h : -h;
      b = a.slice();
      a[i % 3] = h;
      b[i % 3] = -h;
      out = out.concat(seg(f(a), f(b), o, t, look));
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = order(AXIS[v.axis - 1]);
      return { order: n, number: { 4: 3, 3: 4, 2: 6 }[n], say: v.go === 0 ? "start" : v.go % (360 / n) ? "way" : "home" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 88 }, w = AXIS[v.axis - 1], n = order(w), d = 1 / Math.sqrt(3), i, j, p, q, pieces;
      function f(x) { return about(x, w, v.go); }
      pieces = box(function (x) { return x; }, 'stroke="#D5DCE6" stroke-width="1.3"', o, t);
      pieces.forEach(function (x) { x.z -= 0.6; });
      pieces = pieces.concat(box(f, 'stroke="#475569" stroke-width="2"', o, t));
      for (i = 0; i < 3; i++) {
        for (j = 0; j < 4; j++) {
          p = [0, 0, 0];
          q = [0, 0, 0];
          p[i] = j < 2 ? d : -d;
          q[(i + 1) % 3] = j % 2 ? d : -d;
          pieces = pieces.concat(seg(f(p), f(q), o, t, 'stroke="#B45309" stroke-width="1.6"'));
        }
      }
      pieces = pieces.concat(axis(w, 1.18, n, o, t, false, BLUE), [ring(f([d, d, d]), 0.06, o, t, 'fill="#BE123C"')]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
