/* M2, Chapter 1: the planes (hkl) in a cube; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("three-cuts-of-an-edge", (function () {
  var S = chbSpace, W = 440, H = 320;
  function at(p) { return [2.6 * (p[0] - 0.5), 2.6 * (p[2] - 0.5), -2.6 * (p[1] - 0.5)]; }      // x right, y away from the reader, z up
  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 10, a, b;
    function on(s) { return S.place(at([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); })), o); }
    for (k = 0; k < n; k++) {
      a = on(k / n);
      b = on((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function box(o0, E, o, t, look) {                             // the twelve edges of the box with the steps E that begins at o0
    var out = [];
    [0, 1, 2].forEach(function (i) { [0, 1].forEach(function (u) { [0, 1].forEach(function (v) {
      var j = (i + 1) % 3, m = (i + 2) % 3, a = o0.map(function (x, k) { return x + u * E[j][k] + v * E[m][k]; });
      out = out.concat(seg(a, a.map(function (x, k) { return x + E[i][k]; }), o, t, look));
    }); }); });
    return out;
  }
  function mark(p, o, t, colour) {                              // a point of the lattice
    var q = S.place(at(p), o), x = q.x, y = q.y, r = 7 * q.f;
    return { z: q.z + 0.2, svg: '<path d="M' + t.f2(x - r) + " " + t.f2(y) + "L" + t.f2(x) + " " + t.f2(y - r) + "L" + t.f2(x + r) + " " + t.f2(y) + "L" + t.f2(x) + " " + t.f2(y + r) + 'Z" fill="' + colour + '" stroke="#FFFFFF" stroke-width="1.5"/>' };
  }
  var CUBE = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  var A = 564.01, C = [];
  [0, 1].forEach(function (i) { [0, 1].forEach(function (j) { [0, 1].forEach(function (k) { C.push([i, j, k]); }); }); });
  function gcd(a, b) { return b ? gcd(b, a % b) : a; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cut(n, s) {                                          // the corners of the plane n.x = s inside the cube, in order
    var pts = [], mid, u, w;
    C.forEach(function (p) { [0, 1, 2].forEach(function (i) {
      var a = dot(n, p), q = p.slice(), x;
      if (p[i] || !n[i]) return;
      x = (s - a) / n[i];
      if (x < -1e-9 || x > 1 + 1e-9) return;
      q[i] = x;
      if (!pts.some(function (r) { return Math.abs(r[0] - q[0]) + Math.abs(r[1] - q[1]) + Math.abs(r[2] - q[2]) < 1e-6; })) pts.push(q);
    }); });
    if (pts.length < 3) return [];
    mid = [0, 1, 2].map(function (i) { return pts.reduce(function (a, p) { return a + p[i]; }, 0) / pts.length; });
    u = pts[0].map(function (x, i) { return x - mid[i]; });
    w = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]];
    function turn(p) { var d = p.map(function (x, i) { return x - mid[i]; }); return Math.atan2(dot(d, w) / Math.sqrt(dot(w, w)), dot(d, u) / Math.sqrt(dot(u, u))); }
    return pts.sort(function (a, b) { return turn(a) - turn(b); });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = [v.h, v.k, v.l], z = n.filter(function (x) { return !x; }).length, q = dot(n, n);
      return { d: q ? A / Math.sqrt(q) : 0, sets: v.h + v.k + v.l, say: z === 3 ? "none" : gcd(gcd(v.h, v.k), v.l) > 1 ? "common" : ["zero", "one", "two"][z] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 165, scale: 60 }, n = [v.h, v.k, v.l], pieces = box([0, 0, 0], CUBE, o, t, 'stroke="#64748B" stroke-width="1.5"'), s, pts, z;
      CUBE.forEach(function (e) { pieces = pieces.concat(seg([0, 0, 0], e, o, t, 'stroke="#111827" stroke-width="3"')); });
      for (s = 1; s <= m.sets; s++) {
        pts = cut(n, s).map(function (p) { return S.place(at(p), o); });
        if (!pts.length) continue;
        z = pts.reduce(function (a, p) { return a + p.z; }, 0) / pts.length;
        pieces.push({ z: z, svg: '<polygon points="' + pts.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="#1D4ED8" fill-opacity="' + (s === 1 ? 0.5 : 0.13) + '" stroke="#1D4ED8" stroke-width="' + (s === 1 ? 2.5 : 1) + '"/>' });
      }
      pieces.push(mark([0, 0, 0], o, t, "#B45309"));
      [["a", [1.12, 0, 0]], ["b", [0, 1.12, 0]], ["c", [0, 0, 1.12]]].forEach(function (e) {
        var q = S.place(at(e[1]), o);
        pieces.push({ z: q.z + 1, svg: '<text class="lab" x="' + t.f2(q.x) + '" y="' + t.f2(q.y) + '" text-anchor="middle">' + e[0] + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="16" y="28">(' + n.join(" ") + ")</text>";
    },
  };
})());
