/* F7, chapter 1: one point of a brick and its partner on the other side of the middle; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("inversion-of-a-brick", (function () {
  var S = chbSpace, W = 400, H = 260, PURPLE = "#86198F";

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
      var ends = (Math.abs(v.x) === 3) + (Math.abs(v.y) === 1) + (Math.abs(v.z) === 2), far = 2 * Math.hypot(v.x, v.y, v.z);
      return { px: 0 - v.x, py: 0 - v.y, pz: 0 - v.z, apart: far, say: far === 0 ? "centre" : ["inside", "face", "edge", "corner"][ends] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 130, scale: 40 }, p = [v.x, v.y, v.z], q = [m.px, m.py, m.pz];
      var pieces = cube([3, 1, 2], o, t).concat(seg(p, q, o, t, 'stroke="' + PURPLE + '" stroke-width="2" stroke-dasharray="3 3"'));
      pieces.push(ring([0, 0, 0], 0.13, o, t, 'fill="#fff" stroke="' + PURPLE + '" stroke-width="2.4"'), ring(p, 0.15, o, t, 'fill="#334155"'), ring(q, 0.15, o, t, 'fill="' + PURPLE + '"'));
      if (m.apart > 0) pieces.push(word(p, "point", o, t, 0, -11), word(q, "partner", o, t, 0, 19));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
