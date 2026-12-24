/* F7, chapter 13: the fourteen lattices in space, one box at a time; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("fourteen-lattices", (function () {
  var S = chbSpace, W = 440, H = 320;
  var EDGE = {"tric": [[1.5, 0.0, 0.0], [0.4686, 0.0, -1.6341], [-0.508, 1.9688, -0.525]], "mono": [[1.5, 0.0, 0.0], [0.0, 0.0, -1.8], [-0.6489, 1.9972, 0.0]], "orth": [[1.4, 0.0, 0.0], [0.0, 0.0, -1.8], [0.0, 2.3, 0.0]], "tetr": [[1.6, 0.0, 0.0], [0.0, 0.0, -1.6], [0.0, 2.4, 0.0]], "rhom": [[0.0, 1.2584, 1.2161], [1.0532, 1.2584, -0.6081], [-1.0532, 1.2584, -0.6081]], "hexa": [[1.6, 0.0, 0.0], [-0.8, 0.0, -1.3856], [0.0, 2.3, 0.0]], "cube": [[1.9, 0.0, 0.0], [0.0, 0.0, -1.9], [0.0, 1.9, 0.0]]};
  var MORE = {"P": [], "R": [], "I": [[0.5, 0.5, 0.5]], "C": [[0.5, 0.5, 0], [0.5, 0.5, 1]], "F": [[0.5, 0.5, 0], [0.5, 0.5, 1], [0.5, 0, 0.5], [0.5, 1, 0.5], [0, 0.5, 0.5], [1, 0.5, 0.5]]};
  var LIST = [["tric", "P"], ["mono", "P"], ["mono", "C"], ["orth", "P"], ["orth", "C"], ["orth", "I"], ["orth", "F"], ["tetr", "P"], ["tetr", "I"], ["rhom", "R"], ["hexa", "P"], ["cube", "P"], ["cube", "I"], ["cube", "F"]];
  var ORDER = { tric: 1, mono: 2, orth: 2, tetr: 4, rhom: 3, hexa: 6, cube: 4 };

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
  function at(E, p) { return [0, 1, 2].map(function (k) { return (p[0] - 0.5) * E[0][k] + (p[1] - 0.5) * E[1][k] + (p[2] - 0.5) * E[2][k]; }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var l = LIST[v.which - 1], points = 1;                    // eight corners, each shared by eight boxes
      MORE[l[1]].forEach(function (p) { points += p.some(function (x) { return x === 0 || x === 1; }) ? 0.5 : 1; });
      return { points: points, order: ORDER[l[0]], say: l[0] };
    },
    draw: function (v, m, t) {
      var l = LIST[v.which - 1], E = EDGE[l[0]], o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 160, scale: 62 }, pieces = [], corners = [];
      [0, 1].forEach(function (a) { [0, 1].forEach(function (b) {
        pieces = pieces.concat(seg(at(E, [0, a, b]), at(E, [1, a, b]), o, t, 'stroke="#475569" stroke-width="2"'), seg(at(E, [a, 0, b]), at(E, [a, 1, b]), o, t, 'stroke="#475569" stroke-width="2"'),
          seg(at(E, [a, b, 0]), at(E, [a, b, 1]), o, t, 'stroke="#475569" stroke-width="2"'));
        corners.push([a, b, 0], [a, b, 1]);
      }); });
      function ball(p, r, colour) { var q = S.place(at(E, p), o); pieces.push({ z: q.z + 0.1, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r * q.f) + '" fill="' + colour + '" stroke="#111827"/>' }); }
      corners.forEach(function (p) { ball(p, 7, "#111827"); });
      MORE[l[1]].forEach(function (p) { ball(p, 8, "#BE123C"); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="16" y="28">' + l[1] + "</text>";
    },
  };
})());
