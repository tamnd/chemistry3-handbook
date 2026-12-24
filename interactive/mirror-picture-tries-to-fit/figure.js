/* F7, chapter 3: the mirror picture of bromochlorofluoromethane that turns over the molecule, with one atom held at its partner; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("mirror-picture-tries-to-fit", (function () {
  var S = chbSpace, W = 400, H = 290;
  var WAYS = [[0, 1, 0], [0.942809, -0.333333, 0], [-0.471405, -0.333333, 0.816497], [-0.471405, -0.333333, -0.816497]];
  var NAMES = ["H", "Br", "Cl", "F"], LONG = [1.088, 1.928, 1.745, 1.356];
  var OLD = WAYS.map(function (w, i) { return w.map(function (x) { return LONG[i] * x; }); });
  function picture(v) {                                         // the mirror holds the chosen atom and one more; then the turn about the bond to the chosen atom
    var a = WAYS[v.pick - 1], b = WAYS[v.pick === 1 ? 1 : 0], n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
    return OLD.map(function (p) { return about(flip(p, n), a, v.by); });
  }

  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function flip(p, w) {                                         // the mirror picture of p in the plane that stands on the direction w
    var n = w[0] * w[0] + w[1] * w[1] + w[2] * w[2], d = 2 * (w[0] * p[0] + w[1] * p[1] + w[2] * p[2]) / n;
    return [0, 1, 2].map(function (i) { return p[i] - d * w[i]; });
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = picture(v).filter(function (p, i) { return Math.hypot(p[0] - OLD[i][0], p[1] - OLD[i][1], p[2] - OLD[i][2]) > 0.05; }).length;
      return { miss: miss, say: v.apart > 0 ? "beside" : miss === 2 ? "two" : "three" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200 - 9.8 * v.apart, cy: 145, scale: 43 }, q = { turn: v.turn, tilt: v.tilt, cx: 200 + 9.8 * v.apart, cy: 145, scale: 43 };
      function made(list) { return { atoms: [["C", 0, 0, 0]].concat(list.map(function (p, i) { return [NAMES[i]].concat(p); })), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] }; }
      var now = picture(v), pieces = S.molecule(made(now), q, t.f2);
      if (v.apart > 0) return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(made(OLD), o, t.f2)) + S.paint(pieces) +
        '<text class="lab" x="' + t.f2(o.cx) + '" y="280" text-anchor="middle">1</text><text class="lab" x="' + t.f2(q.cx) + '" y="280" text-anchor="middle">2</text>';
      OLD.forEach(function (p, i) {
        var right = Math.hypot(p[0] - now[i][0], p[1] - now[i][1], p[2] - now[i][2]) < 0.05, look = right ? 'stroke="#15803D"' : 'stroke="#BE123C"';
        pieces.push(ring(p, 0.48, o, t, 'fill="none" stroke-width="2.4" stroke-dasharray="5 4" ' + look));
        if (!right) pieces.push(word(p.map(function (x) { return x * (1 + 1.05 / LONG[i]); }), NAMES[i], o, t, 0, 5));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
