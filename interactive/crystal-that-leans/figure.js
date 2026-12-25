/* F7, chapter 12: a cell of barium titanate with a titanium ion that you move; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("crystal-that-leans", (function () {
  var S = chbSpace, W = 400, H = 290;
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1], [1, 0, 0], [-1, 0, 0]];
  var AT = [2, 0, 1], CORNER = [];
  [1, -1].forEach(function (i) { [1, -1].forEach(function (j) { [1, -1].forEach(function (k) { CORNER.push([i, j, k]); }); }); });
  function ti(v) { return [0, 1, 2].map(function (i) { return i === AT[v.axis - 1] ? v.shift : 0; }); }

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
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function letters(r, o, t) {                                   // the names of the axes at their plus ends
    return [["x", [0, 0, r]], ["y", [r, 0, 0]], ["z", [0, r, 0]]].map(function (a) { var w = word(a[1], "<tspan font-style='italic'>" + a[0] + "</tspan>", o, t, a[0] === "x" ? 9 : 0, a[0] === "x" ? 11 : 4); w.z = 90; return w; });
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
  var ALL = (function () {                                      // the 48 moves of the octahedron: each axis goes to an axis, with a sign
    var out = [];
    [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].forEach(function (a) {
      [1, -1].forEach(function (i) { [1, -1].forEach(function (j) { [1, -1].forEach(function (k) { out.push(function (p) { return [i * p[a[0]], j * p[a[1]], k * p[a[2]]]; }); }); }); });
    });
    return out;
  })();
  function stays(list, f) {                                     // does the move f carry each place [x, y, z, kind] to a place of the same kind?
    return list.every(function (p) {
      var q = f(p);
      return list.some(function (r) { return r[3] === p[3] && Math.hypot(q[0] - r[0], q[1] - r[1], q[2] - r[2]) < 1e-6; });
    });
  }
  function left(list) { return ALL.filter(function (f) { return stays(list, f); }).length; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = CORNER.map(function (p) { return p.concat([0]); }).concat(PLACES.map(function (p) { return p.concat([1]); }), [ti(v).concat([2])]);
      return { left: left(a), near: 100 * (1 - Math.abs(v.shift)), far: 100 * (1 + Math.abs(v.shift)), say: v.shift === 0 ? "middle" : "away" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 66 }, m = ti(v), pieces = cube([1, 1, 1], o, t).concat(letters(1.45, o, t)), k = v.shift < 0 ? -1 : 1, a, b, n;
      CORNER.forEach(function (p) { pieces.push(ring(p, 0.17, o, t, 'fill="#86EFAC" stroke="#15803D" stroke-width="1.5"')); });
      PLACES.forEach(function (p) { pieces.push(ring(p, 0.15, o, t, 'fill="#FCA5A5" stroke="#B91C1C" stroke-width="1.5"')); pieces = pieces.concat(seg(m, p, o, t, 'stroke="#CBD5E1" stroke-width="1.8"')); });
      pieces.push(ring(m, 0.21, o, t, 'fill="#94A3B8" stroke="#1F2937" stroke-width="1.6"'));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
