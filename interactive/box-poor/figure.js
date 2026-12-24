/* F7, chapter 2: three molecules without an axis, to try a mirror and a centre on them; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("box-poor", (function () {
  var S = chbSpace, W = 400, H = 290, PURPLE = "#86198F";
  var LIST = [
    { atoms: [["C", -0.0532, 0.0857, 0.0897], ["Br", 1.7151, -0.5458, -0.3479], ["Cl", -1.2915, -1.0469, -0.3887], ["F", -0.258, 1.2794, -0.5201], ["H", -0.1124, 0.2274, 1.1668]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] },
    { atoms: [["C", 0, -0.1508, 0.3406], ["O", 0, -0.1508, -1.0864], ["H", 0, -1.1812, 0.7138], ["H", 0.8924, 0.3645, 0.7138], ["H", -0.8924, 0.3645, 0.7138], ["H", 0, 0.7539, -1.3956]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1]] },
    { atoms: [["C", 0, 0.77, 0], ["C", 0, -0.77, 0], ["H", 1.0275, 1.1338, 0], ["F", -0.641, 1.224, 1.1102], ["Cl", -0.8295, 1.3575, -1.4368], ["H", -1.0275, -1.1338, 0], ["F", 0.641, -1.224, -1.1102], ["Cl", 0.8295, -1.3575, 1.4368]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1], [1, 6, 1], [1, 7, 1]] }];
  function moved(p, way) { return way === 1 ? flip(p, [1, 0, 0]) : way === 2 ? p.map(function (x) { return -x; }) : p; }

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
      var miss = wrong(LIST[v.pick - 1].atoms, function (p) { return moved(p, v.do); });
      return { miss: miss, say: v.do === 0 ? "start" : miss ? "wrong" : "move" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 55 }, one = LIST[v.pick - 1];
      function f(p) { return moved(p, v.do); }
      var pieces = model(f, one.atoms, one.bonds, o, t).concat([dot(f(one.atoms[one.atoms.length - 1].slice(1)), o, t)]);
      if (v.do === 1) pieces = pieces.concat(sheet([0, 1.7, 0], [0, 0, 1.7], o, t));
      if (v.do === 2) pieces.push(ring([0, 0, 0], 0.12, o, t, 'fill="#fff" stroke="' + PURPLE + '" stroke-width="2.4"'));
      if (v.do === 2) pieces[pieces.length - 1].z += 1;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
