/* P1, chapter 11: an atom A with two to six groups at their best places, and some of them are lone pairs. The reader chooses
   both numbers and turns the shape. The directions are those of chb/figlib/domains.py: a lone pair among five groups sits on
   the triangle, and the second one among six is across from the first. */
chbFigure("shape-gallery", (function () {
  var S = chbSpace, W = 420, H = 280, BOND = 1.3;
  var NAMES = { 20: "linear", 30: "triangle", 31: "bent3", 40: "tetrahedron", 41: "pyramid3", 42: "bent4", 50: "bipyramid",
    51: "seesaw", 52: "tee", 53: "line5", 60: "octahedron", 61: "pyramid4", 62: "square" };

  function ring(k, y, start) {
    var s = Math.sqrt(1 - y * y), out = [];
    for (var i = 0; i < k; i++) {
      var a = (start + 360 / k * i) * Math.PI / 180;
      out.push([s * Math.sin(a), y, s * Math.cos(a)]);
    }
    return out;
  }
  function directions(n, lone) {
    if (n === 2) return [[1, 0, 0], [-1, 0, 0]];
    if (n === 3) return [0, 120, 240].map(function (d) { var a = d * Math.PI / 180; return [Math.sin(a), Math.cos(a), 0]; });
    if (n === 4 && lone === 2) {
      var s = Math.sqrt(2 / 3), k = Math.sqrt(1 / 3);
      return [[0, k, s], [0, k, -s], [-s, -k, 0], [s, -k, 0]];
    }
    if (n === 4) return [[0, 1, 0]].concat(ring(3, -1 / 3, -10));
    if (n === 5) return ring(3, 0, 70).concat([[0, 1, 0], [0, -1, 0]]);
    return [[0, 1, 0], [0, -1, 0]].concat(ring(4, 0, 0));
  }
  function angle(p, q) {
    return Math.acos(Math.max(-1, Math.min(1, p[0] * q[0] + p[1] * q[1] + p[2] * q[2]))) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var name = NAMES[10 * v.n + v.lone], all = directions(v.n, v.lone), atoms = all.slice(v.lone), low = 180;
      if (!name) return { atoms: Math.max(0, v.n - v.lone), angle: 0, all: all, say: "none" };
      atoms.forEach(function (p, i) { atoms.forEach(function (q, j) { if (j > i) low = Math.min(low, angle(p, q)); }); });
      return { atoms: atoms.length, angle: low, all: all, say: name };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 80 }, parts = [], mid = S.place([0, 0, 0], o);
      function ball(p, r, letter) {
        var a = S.place(p, o), size = r * o.scale * a.f;
        return { z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(size) +
          '" fill="#ffffff" stroke="#1a1a1a"/><text class="lab" style="fill:#1a1a1a" x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 4) +
          '" text-anchor="middle">' + letter + "</text>" };
      }
      function pair(p) {                               // a lone pair: a drop from the centre with two electrons
        var end = S.place(p.map(function (x) { return 0.79 * x; }), o), r = 0.36 * o.scale * end.f, f = t.f2;
        var dx = mid.x - end.x, dy = mid.y - end.y, far = Math.hypot(dx, dy), u = far > 1 ? [-dy / far, dx / far] : [1, 0];
        function dot(s) {
          return '<circle cx="' + f(end.x + s * r * u[0]) + '" cy="' + f(end.y + s * r * u[1]) + '" r="2.5" fill="#1a1a1a"/>';
        }
        var drop = "";
        if (far > 1.02 * r) {
          var back = Math.atan2(dy, dx), half = Math.acos(r / far);
          var on = [back + half, back - half].map(function (a) { return f(end.x + r * Math.cos(a)) + " " + f(end.y + r * Math.sin(a)); });
          drop = '<path d="M' + f(mid.x) + " " + f(mid.y) + "L" + on[0] + "A" + f(r) + " " + f(r) + " 0 1 1 " + on[1] +
            'Z" fill="#e8c9b8" stroke="#1a1a1a"/>';
        } else drop = '<circle cx="' + f(end.x) + '" cy="' + f(end.y) + '" r="' + f(r) + '" fill="#e8c9b8" stroke="#1a1a1a"/>';
        return { z: end.z, svg: drop + dot(0.4) + dot(-0.4) };
      }
      m.all.forEach(function (p, i) {
        if (i < v.lone) { parts.push(pair(p)); return; }
        var end = p.map(function (x) { return BOND * x; }), b = S.place(p.map(function (x) { return (BOND - 0.22) * x; }), o);
        parts.push({ z: b.z / 2, svg: '<line class="stick" x1="' + t.f2(mid.x) + '" y1="' + t.f2(mid.y) + '" x2="' + t.f2(b.x) +
          '" y2="' + t.f2(b.y) + '"/>' });
        parts.push(ball(end, 0.22, "X"));
      });
      parts.push(ball([0, 0, 0], 0.25, "A"));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
