/* F7, chapter 2: ethane with its lower end turned about the bond, and the axes across and the mirrors that are left; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("ethane-turned-by-degrees", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8";
  function line(a) { return [Math.cos(a * Math.PI / 180), 0, -Math.sin(a * Math.PI / 180)]; }
  function place(a, y) { return ["H", 1.019 * line(a)[0], y, 1.019 * line(a)[2]]; }
  function ethane(twist) {
    return { atoms: [["C", 0, 0.768, 0], ["C", 0, -0.768, 0]].concat([90, 210, 330].map(function (a) { return place(a, 1.157); }), [90, 210, 330].map(function (a) { return place(a + twist, -1.157); })),
      bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1], [1, 6, 1], [1, 7, 1]] };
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
  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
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
  function count(old) {                                         // every turn, mirror and improper turn that ethane could have
    var out = { moves: 0, axes: [], mirrors: [], flat: false }, k, a;
    function fits(f) { return wrong(old, f) === 0; }
    for (k = 0; k < 6; k++) {
      if (fits(function (p) { return about(p, [0, 1, 0], 60 * k); })) out.moves += 1;
      if (fits(function (p) { return flip(about(p, [0, 1, 0], 60 * k), [0, 1, 0]); })) out.moves += 1;
    }
    for (a = 0; a < 180; a += 2.5) {
      if (fits(function (p) { return about(p, line(a), 180); })) out.axes.push(a);
      if (fits(function (p) { return flip(p, line(a + 90)); })) out.mirrors.push(a);
    }
    out.moves += out.axes.length + out.mirrors.length;
    out.flat = fits(function (p) { return flip(p, [0, 1, 0]); });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var c = count(ethane(v.twist).atoms);
      return { moves: c.moves, axes: c.axes.length, mirrors: c.mirrors.length + (c.flat ? 1 : 0), say: v.twist === 0 ? "eclipsed" : v.twist === 60 ? "staggered" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 60 }, mol = ethane(v.twist), c = count(mol.atoms);
      var pieces = S.molecule(mol, o, t.f2).concat(axis([0, 1, 0], 1.8, 3, o, t, false, BLUE));
      c.axes.forEach(function (a) { pieces = pieces.concat(axis(line(a), 1.75, 2, o, t, false, BLUE)); });
      c.mirrors.forEach(function (a) { pieces = pieces.concat(sheet(line(a).map(function (x) { return 1.4 * x; }), [0, 1.5, 0], o, t)); });
      if (c.flat) pieces = pieces.concat(sheet([1.4, 0, 0], [0, 0, 1.4], o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
