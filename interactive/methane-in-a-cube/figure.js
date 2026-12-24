/* F7, chapter 2: methane in a cube, with a turn about one of seven lines and a mirror across this line that you can switch on; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("methane-in-a-cube", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", GREEN = "#0D9488";
  var LIST = [
    { atoms: [["C", 0, 0, 0], ["H", 0.6276, 0.6276, 0.6276], ["H", -0.6276, -0.6276, 0.6276], ["H", 0.6276, -0.6276, -0.6276], ["H", -0.6276, 0.6276, -0.6276]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] }];
  var WAYS = [[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1], [0, 1, 0], [1, 0, 0], [0, 0, 1]], EDGE = 0.6276;
  function moved(p, v) {                                        // the turn, and then the mirror across the axis when flat is 1
    var q = about(p, WAYS[v.pick - 1], v.by);
    return v.flat ? flip(q, WAYS[v.pick - 1]) : q;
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
  function cube(half, o, t) {                                   // the twelve edges of a box
    var out = [];
    [0, 1, 2].forEach(function (i) {
      [[-1, -1], [-1, 1], [1, -1], [1, 1]].forEach(function (s) {
        var p = [0, 0, 0], q;
        p[(i + 1) % 3] = s[0] * half[(i + 1) % 3];
        p[(i + 2) % 3] = s[1] * half[(i + 2) % 3];
        q = p.slice();
        p[i] = -half[i];
        q[i] = half[i];
        out = out.concat(seg(p, q, o, t, 'stroke="#94A3B8" stroke-width="1.3"'));
      });
    });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = wrong(LIST[0].atoms, function (p) { return moved(p, v); });
      return { miss: miss, say: v.by % 360 === 0 && !v.flat ? "start" : miss ? "wrong" : v.flat ? "both" : "turn" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 147, scale: 95 }, w = WAYS[v.pick - 1];
      function f(p) { return moved(p, v); }
      var one = LIST[0], face = v.pick > 4, u = [w[1], w[2], w[0]], a, b;
      var pieces = model(f, one.atoms, one.bonds, o, t).concat(cube([EDGE, EDGE, EDGE], o, t), axis(w, face ? 1.15 : 1.35, face ? (v.flat ? 4 : 2) : 3, o, t, v.flat === 1, v.flat ? GREEN : BLUE), [dot(f(one.atoms[1].slice(1)), o, t)]);
      if (v.flat) {                                             // two directions across the axis, both with the length 1
        a = face ? u : [w[0], -w[1], 0].map(function (x) { return x / Math.SQRT2; });
        b = [w[1] * a[2] - w[2] * a[1], w[2] * a[0] - w[0] * a[2], w[0] * a[1] - w[1] * a[0]];
        b = b.map(function (x) { return x / Math.hypot(b[0], b[1], b[2]); });
        pieces = pieces.concat(sheet(a, b, o, t));
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
