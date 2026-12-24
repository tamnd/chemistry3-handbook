/* F7, chapter 2: a mirror along the axis of water, ammonia and bromine pentafluoride, to turn about the axis; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("box-c-n-v", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", ORANGE = "#B45309";
  var LIST = [
    { atoms: [["O", 0, 0.391, 0], ["H", -0.7572, -0.1955, 0], ["H", 0.7572, -0.1955, 0]],
    bonds: [[0, 1, 1], [0, 2, 1]] },
    { atoms: [["N", 0, 0.2862, 0], ["H", 0, -0.0954, -0.9377], ["H", -0.8121, -0.0954, 0.4689], ["H", 0.8121, -0.0954, 0.4689]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] },
    { atoms: [["F", 0, 1.3003, 0], ["Br", 0, -0.3887, 0], ["F", 1.7667, -0.2279, 0], ["F", 0, -0.2279, 1.7667], ["F", -1.7667, -0.2279, 0], ["F", 0, -0.2279, -1.7667]],
    bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1], [1, 5, 1]] }];
  var SIZE = [92, 88, 52], LONG = [1.3, 1.3, 2.4], WIDE = [1.2, 1.2, 2.2];
  function across(a) { return [Math.cos((a + 90) * Math.PI / 180), 0, -Math.sin((a + 90) * Math.PI / 180)]; }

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
  function flip(p, w) {                                         // the mirror picture of p in the plane that stands on the direction w
    var n = w[0] * w[0] + w[1] * w[1] + w[2] * w[2], d = 2 * (w[0] * p[0] + w[1] * p[1] + w[2] * p[2]) / n;
    return [0, 1, 2].map(function (i) { return p[i] - d * w[i]; });
  }
  function wrong(old, f) {                                      // how many atoms come to a place where no atom of their kind was
    return old.filter(function (a) {
      var q = f(a.slice(1));
      return !old.some(function (b) { return b[0] === a[0] && Math.hypot(q[0] - b[1], q[1] - b[2], q[2] - b[3]) < 0.03; });
    }).length;
  }
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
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
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = wrong(LIST[v.pick - 1].atoms, function (p) { return flip(p, across(v.at)); });
      return { miss: miss, say: miss ? "wrong" : "move" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 150, scale: SIZE[v.pick - 1] }, one = LIST[v.pick - 1], w = across(v.at), k = WIDE[v.pick - 1];
      var pieces = S.molecule(one, o, t.f2).concat(axis([0, 1, 0], LONG[v.pick - 1], v.pick + 1, o, t, false, BLUE), sheet([k * w[2], 0, -k * w[0]], [0, 0.9 * k, 0], o, t));
      one.atoms.forEach(function (a) {
        var q = flip(a.slice(1), w);
        pieces.push(ring(q, a[0] === "H" ? 0.33 : 0.45, o, t, 'fill="none" stroke="' + ORANGE + '" stroke-width="2.2" stroke-dasharray="5 3"'));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
