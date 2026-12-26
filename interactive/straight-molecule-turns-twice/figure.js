/* F7, chapter 8: carbon dioxide with a turn about one of its three axes; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("straight-molecule-turns-twice", (function () {
  var S = chbSpace, W = 440, H = 280, R = 1.16, BLUE = "#1D4ED8";
  var AXIS = [[0, 1, 0], [0, 0, 1], [1, 0, 0]];                 // upright, to the reader, along the molecule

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
  function sign(p, n, o, t, open, colour) {                     // the sign at the end of an axis: filled for a turn, open for an improper turn
    var a = S.place(p, o), d = [], k, b;
    if (n === 2) d = [[0, -9], [4, -3], [4, 3], [0, 9], [-4, 3], [-4, -3]];
    for (k = 0; n > 2 && k < n; k++) {
      b = 2 * Math.PI * k / n - Math.PI / 2 + (n % 2 ? 0 : Math.PI / n);
      d.push([8 * Math.cos(b), 8 * Math.sin(b)]);
    }
    return { z: a.z, svg: '<path d="M' + d.map(function (q) { return t.f2(a.x + q[0]) + " " + t.f2(a.y + q[1]); }).join("L") + 'Z" stroke="' + colour + '" stroke-width="2" fill="' + (open ? "#fff" : colour) + '"/>' };
  }
  function end(v, s) {                                          // the oxygen atom at the right (s = 1) or at the left
    var a = v.by * Math.PI / 180, c = Math.cos(a), n = Math.sin(a);
    return v.axis === 1 ? [s * R * c, 0, -s * R * n] : v.axis === 2 ? [s * R * c, s * R * n, 0] : [s * R, 0, 0];
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = end(v, 1), d = Math.hypot(p[0] - R, p[1], p[2]), full = v.by % 360 === 0;
      return { way: full || d < 1e-9 ? 0 : d, say: full ? "rest" : v.axis === 3 ? "line" : "moves" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 140, scale: 72 }, u = AXIS[v.axis - 1], far = v.axis === 3 ? 1.62 : 1.35;
      var mol = { atoms: [["C", 0, 0, 0], ["O"].concat(end(v, 1)), ["O"].concat(end(v, -1))], bonds: [[0, 1, 2], [0, 2, 2]] }, pieces = S.molecule(mol, o, t.f2);
      function along(k) { return u.map(function (x) { return k * x; }); }
      pieces = pieces.concat(seg(along(-far), along(far), o, t, 'stroke="' + BLUE + '" stroke-width="2"'));
      [1, -1].forEach(function (s) {
        var a = S.place([s * R, 0, 0], o);
        pieces.push({ z: -9, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="29" fill="none" stroke="#94A3B8" stroke-dasharray="4 4"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
