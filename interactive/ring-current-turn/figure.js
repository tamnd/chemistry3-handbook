/* A2, chapter 7: benzene with field lines of its ring current. The reader turns it and looks from the edge or from above. See figure.yaml. */
chbFigure("ring-current-turn", (function () {
  var S = chbSpace, W = 460, H = 300, SCALE = 42, RED = "#BE123C", BLUE = "#1D4ED8";
  // Two closed lines as pairs (distance from the axis, height) in angstroms, in the direction of the field.
  var LINES = [
    [[1.00, 0.00], [0.97, -0.30], [0.95, -0.60], [1.00, -0.84], [1.15, -1.10], [1.38, -1.29], [1.66, -1.41], [1.95, -1.46], [2.20, -1.47],
    [2.50, -1.42], [2.79, -1.33], [3.05, -1.20], [3.29, -1.01], [3.49, -0.79], [3.62, -0.58], [3.72, -0.29], [3.75, 0.00], [3.72, 0.29],
    [3.62, 0.58], [3.49, 0.79], [3.29, 1.01], [3.05, 1.20], [2.79, 1.33], [2.50, 1.42], [2.20, 1.47], [1.95, 1.46], [1.66, 1.41],
    [1.38, 1.29], [1.15, 1.10], [1.00, 0.84], [0.95, 0.60], [0.97, 0.30], [1.00, 0.00]],
    [[1.24, 0.00], [1.20, -0.20], [1.13, -0.38], [1.09, -0.58], [1.13, -0.77], [1.20, -0.90], [1.36, -1.03], [1.55, -1.09], [1.75, -1.09],
    [1.94, -1.04], [2.12, -0.94], [2.27, -0.82], [2.37, -0.70], [2.47, -0.53], [2.55, -0.35], [2.59, -0.15], [2.60, 0.00], [2.59, 0.15],
    [2.55, 0.35], [2.47, 0.53], [2.37, 0.70], [2.27, 0.82], [2.12, 0.94], [1.94, 1.04], [1.75, 1.09], [1.55, 1.09], [1.36, 1.03],
    [1.20, 0.90], [1.13, 0.77], [1.09, 0.58], [1.13, 0.38], [1.20, 0.20], [1.24, 0.00]],
  ];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function corner(r, k) { var a = Math.PI / 3 * k; return [r * Math.cos(a), 0, r * Math.sin(a)]; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.abs(v.tilt);
      return { angle: a, say: a < 6 ? "edge" : a > 70 ? "face" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, out = [], k;
      var at = function (p) { return S.place(p, o); };
      function stick(p, q, w, n) {                                        // short pieces, so that each is painted at its own depth
        for (var i = 0; i < n; i++) {
          var a = at(p.map(function (x, j) { return x + (q[j] - x) * i / n; })), b = at(p.map(function (x, j) { return x + (q[j] - x) * (i + 1) / n; }));
          out.push({ z: (a.z + b.z) / 2, svg: line("stick", a.x, a.y, b.x, b.y, ' style="stroke-width:' + w + ';stroke-linecap:round"') });
        }
      }
      function ball(p, r, fill, letter, dark, edge) {
        var q = at(p), z = SCALE * q.f * r;
        out.push({ z: q.z + 0.01, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(z) + '" fill="' + fill + '"' + (edge || "") + "/>" +
          (letter ? '<text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.36 * 1.1 * z) + '" font-size="' + t.f2(1.1 * z) + '" fill="' + dark + '" text-anchor="middle">' + letter + "</text>" : "") });
      }
      for (k = 0; k < 6; k++) {
        stick(corner(1.397, k), corner(1.397, k + 1), 4, 2);
        stick(corner(1.397, k), corner(2.481, k), 3, 2);
        ball(corner(1.397, k), 0.36, S.COLOURS.C[0], "C", S.COLOURS.C[1]);
        ball(corner(2.481, k), 0.25, S.COLOURS.H[0], "H", S.COLOURS.H[1]);
        LINES.forEach(function (l, n) {
          var a = Math.PI / 3 * k, p = l.map(function (q) { return at([q[0] * Math.cos(a), q[1], q[0] * Math.sin(a)]); }), i, b, c, d, u;
          for (i = 1; i < p.length; i++)
            out.push({ z: (p[i].z + p[i - 1].z) / 2, svg: line("", p[i - 1].x, p[i - 1].y, p[i].x, p[i].y, ' stroke-width="1.6" stroke-linecap="round" stroke-opacity="' + (p[i].z < -0.6 ? 0.45 : 1) + '" ' + ink("stroke", RED)) });
          if (!n) {                                                      // the arrow head where the line comes up
            b = p[15]; c = p[17]; u = Math.hypot(c.x - b.x, c.y - b.y);
            if (u > 4) {
              d = [(c.x - b.x) / u, (c.y - b.y) / u];
              out.push({ z: b.z + 0.02, svg: '<path d="M' + t.f2(b.x + 9 * d[0]) + " " + t.f2(b.y + 9 * d[1]) + "L" + t.f2(b.x - 4 * d[1]) + " " + t.f2(b.y + 4 * d[0]) + "L" +
                t.f2(b.x + 4 * d[1]) + " " + t.f2(b.y - 4 * d[0]) + 'Z" ' + ink("fill", RED) + "/>" });
            }
          }
        });
      }
      [1.75, -1.75].forEach(function (y) { ball([0, y, 0], 0.17, "#FFFFFF", "", "", ' style="stroke:' + BLUE + ';stroke-width:3"'); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
