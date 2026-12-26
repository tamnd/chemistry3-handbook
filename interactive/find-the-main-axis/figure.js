/* F7, chapter 2: five molecules that turn about the upright axis or about a line from left to right; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("find-the-main-axis", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  var LIST = [
    { atoms: [["O", 0, 0.391, 0], ["H", -0.7572, -0.1955, 0], ["H", 0.7572, -0.1955, 0]],
    bonds: [[0, 1, 1], [0, 2, 1]] },
    { atoms: [["N", 0, 0.2862, 0], ["H", -0.9377, -0.0954, 0], ["H", 0.4689, -0.0954, 0.8121], ["H", 0.4689, -0.0954, -0.8121]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] },
    { atoms: [["F", 0, 1.3003, 0], ["Br", 0, -0.3887, 0], ["F", 1.7667, -0.2279, 0], ["F", 0, -0.2279, 1.7667], ["F", -1.7667, -0.2279, 0], ["F", 0, -0.2279, -1.7667]],
    bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1], [1, 5, 1]] },
    { atoms: [["C", 1.397, 0, 0], ["C", 0.6985, 0, 1.2098], ["C", -0.6985, 0, 1.2098], ["C", -1.397, 0, 0], ["C", -0.6985, 0, -1.2098], ["C", 0.6985, 0, -1.2098], ["H", 2.481, 0, 0], ["H", 1.2405, 0, 2.1486], ["H", -1.2405, 0, 2.1486], ["H", -2.481, 0, 0], ["H", -1.2405, 0, -2.1486], ["H", 1.2405, 0, -2.1486]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 0, 1]] },
    { atoms: [["C", 0, 1.308, 0], ["C", 0, 0, 0], ["C", 0, -1.308, 0], ["H", 0.6595, 1.8662, -0.6595], ["H", -0.6595, 1.8662, 0.6595], ["H", 0.6595, -1.8662, 0.6595], ["H", -0.6595, -1.8662, -0.6595]],
    bonds: [[0, 1, 2], [1, 2, 2], [0, 3, 1], [0, 4, 1], [2, 5, 1], [2, 6, 1]] }];
  var WAYS = [[0, 1, 0], [1, 0, 0]], SIZE = [92, 88, 52, 46, 56], LONG = [1.3, 1.3, 2.4, 2.6, 2.2];

  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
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
    if (n < 2) return { z: a.z, svg: "" };                      // no turn, so no sign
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
  function wrong(old, f) {                                      // how many atoms come to a place where no atom of their kind was
    return old.filter(function (a) {
      var q = f(a.slice(1));
      return !old.some(function (b) { return b[0] === a[0] && Math.hypot(q[0] - b[1], q[1] - b[2], q[2] - b[3]) < 0.03; });
    }).length;
  }
  function model(f, old, bonds, o, t) {                         // the molecule after the move f, over rings at the old places
    var now = old.map(function (a) { return [a[0]].concat(f(a.slice(1))); }), out = S.molecule({ atoms: now, bonds: bonds }, o, t.f2);
    old.forEach(function (a) { out.push(ring(a.slice(1), a[0] === "H" ? 0.33 : 0.45, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="5 4"')); });
    return out;
  }
  function dot(p, o, t) {                                       // a red dot on the outside of one atom, to follow it
    var a = ring(p.map(function (x) { return x * (1 + 0.32 / Math.hypot(p[0], p[1], p[2])); }), 0.07, o, t, 'fill="#BE123C"');
    a.z += 0.5;
    return a;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var old = LIST[v.pick - 1].atoms, w = WAYS[v.axis - 1], order = 1, n;
      function after(deg) { return wrong(old, function (p) { return about(p, w, deg); }); }
      for (n = 2; n <= 6; n++) if (after(360 / n) === 0) order = n;
      return { order: order, miss: after(v.by), say: v.by % 360 === 0 ? "start" : after(v.by) ? "wrong" : "move" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 150, scale: SIZE[v.pick - 1] }, one = LIST[v.pick - 1], w = WAYS[v.axis - 1];
      function f(p) { return about(p, w, v.by); }
      var pieces = model(f, one.atoms, one.bonds, o, t).concat(axis(w, LONG[v.pick - 1], m.order, o, t, false, BLUE), [dot(f(one.atoms[one.atoms.length - 1].slice(1)), o, t)]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
