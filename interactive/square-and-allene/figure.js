/* F7, chapter 7: bromine pentafluoride and allene after one of their eight moves; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("square-and-allene", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", GREEN = "#0D9488";
  var THING = [
    { atoms: [["F", 0, 1.4266, 0], ["Br", 0, -0.2624, 0], ["F", 1.7667, -0.1016, 0], ["F", 0, -0.1016, 1.7667], ["F", -1.7667, -0.1016, 0], ["F", 0, -0.1016, -1.7667]],
    bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1], [1, 5, 1]] },
    { atoms: [["C", 0, 1.308, 0], ["C", 0, 0, 0], ["C", 0, -1.308, 0], ["H", 0.6595, 1.8662, -0.6595], ["H", -0.6595, 1.8662, 0.6595], ["H", 0.6595, -1.8662, 0.6595], ["H", -0.6595, -1.8662, -0.6595]],
    bonds: [[0, 1, 2], [1, 2, 2], [0, 3, 1], [0, 4, 1], [2, 5, 1], [2, 6, 1]] }];
  var FOLLOW = [2, 3], ACROSS = [[0, 0, 1], [1, 0, 0], [1, 0, 1], [1, 0, -1]];
  function moved(p, thing, k) {
    var q;
    if (k < 4) {
      q = spin(p, [0, 90, 270, 180][k]);
      return thing === 2 && (k === 1 || k === 2) ? [q[0], -q[1], q[2]] : q;
    }
    return thing === 2 && k < 6 ? about(p, ACROSS[5 - k], 180) : flip(p, ACROSS[k - 4]);
  }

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
  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }
  function flip(p, w) {                                         // the mirror picture of p in the plane that stands on the direction w
    var n = w[0] * w[0] + w[1] * w[1] + w[2] * w[2], d = 2 * (w[0] * p[0] + w[1] * p[1] + w[2] * p[2]) / n;
    return [0, 1, 2].map(function (i) { return p[i] - d * w[i]; });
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
  function axis(w, half, n, o, t, open, colour) {               // an axis through the middle with its sign at one end
    var k = half / Math.hypot(w[0], w[1], w[2]), a = w.map(function (x) { return k * x; }), b = a.map(function (x) { return -x; });
    return seg(b, a, o, t, 'stroke="' + colour + '" stroke-width="2"').concat([sign(a.map(function (x) { return x * (1 + 0.12 / half); }), n, o, t, open, colour)]);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      function f(p) { return moved(p, v.thing, v.do); }
      var up = Math.round(f([0, 1, 0])[1]), pair = Math.round(f([1, 0, 0])[0] + f([0, 0, 1])[2]);
      return { pair: pair + 0, up: up, say: v.do === 0 ? "start" : up === 1 ? "stays" : "over" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 42 }, a = THING[v.thing - 1], pieces, w;
      function f(p) { return moved(p, v.thing, v.do); }
      pieces = model(f, a.atoms, a.bonds, o, t);
      pieces.push(dot(f(a.atoms[FOLLOW[v.thing - 1]].slice(1)), o, t));
      if (v.do > 0 && v.do < 4) pieces = pieces.concat(axis([0, 1, 0], 2.55, v.do < 3 ? 4 : 2, o, t, v.thing === 2 && v.do < 3, v.thing === 2 && v.do < 3 ? GREEN : BLUE));
      if (v.do > 3) {
        if (v.thing === 2 && v.do < 6) pieces = pieces.concat(axis(ACROSS[5 - v.do], 2.3, 2, o, t, false, BLUE));
        else {
          w = ACROSS[v.do - 4];
          pieces = pieces.concat(sheet([1.9 * w[2] / Math.hypot(w[0], w[2]), 0, -1.9 * w[0] / Math.hypot(w[0], w[2])], [0, 2.2, 0], o, t));
        }
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
