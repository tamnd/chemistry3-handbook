/* F7, chapter 2: the two forms of 1,2-dichloroethene, with a half turn about the line across the plane, a flat mirror and an inversion; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("box-c-n-h", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", PURPLE = "#86198F";
  var LIST = [
    { atoms: [["Cl", -1.6327, 0, -1.4276], ["C", -0.677, 0, 0], ["C", 0.677, 0, 0], ["Cl", 1.6327, 0, 1.4276], ["H", -1.1833, 0, 0.9483], ["H", 1.1833, 0, -0.9483]],
    bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 1], [1, 4, 1], [2, 5, 1]] },
    { atoms: [["Cl", 1.6244, 0, -1.2537], ["C", 0.6587, 0, 0.1662], ["C", -0.6587, 0, 0.1662], ["Cl", -1.6244, 0, -1.2537], ["H", 1.261, 0, 1.0874], ["H", -1.261, 0, 1.0874]],
    bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 1], [1, 4, 1], [2, 5, 1]] }];
  var SIGNS = [[1, 1, 1], [-1, 1, -1], [1, -1, 1], [-1, -1, -1]];         // what the three moves do to x, y and z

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
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = SIGNS[v.do], miss = wrong(LIST[v.pick - 1].atoms, function (p) { return [s[0] * p[0], s[1] * p[1], s[2] * p[2]]; });
      return { miss: miss, say: miss ? "wrong" : ["start", "turn", "mirror", "centre"][v.do] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 54 }, one = LIST[v.pick - 1], s = SIGNS[v.do];
      function f(p) { return [s[0] * p[0], s[1] * p[1], s[2] * p[2]]; }
      var pieces = model(f, one.atoms, one.bonds, o, t).concat([dot(f(one.atoms[0].slice(1)), o, t)]);
      if (v.do === 1) pieces = pieces.concat(axis([0, 1, 0], 1.7, 2, o, t, false, BLUE));
      if (v.do === 2) pieces = pieces.concat(sheet([2.1, 0, 0], [0, 0, 2.1], o, t));
      if (v.do === 3) pieces.push(ring([0, 0, 0], 0.12, o, t, 'fill="#fff" stroke="' + PURPLE + '" stroke-width="2.4"'));
      if (v.do === 3) pieces[pieces.length - 1].z += 1;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
