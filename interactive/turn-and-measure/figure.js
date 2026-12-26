/* A2, chapter 11: carvacrol with an OH group that turns, and its two distances. See figure.yaml. */
chbFigure("turn-and-measure", (function () {
  var S = chbSpace, W = 460, H = 330, NEAR = "#1D4ED8", RAD = Math.PI / 180;
  /* the places in angstroms, in the order of structures/carvacrol.yaml */
  var AT = [["C", -2.988, 0.367, -1.261], ["C", -2.428, -0.297, 0], ["C", -2.988, 0.367, 1.261], ["C", -0.91, -0.304, 0], ["C", -0.22, -1.525, 0], ["C", 1.178, -1.558, 0],
    ["C", 1.919, -0.372, 0], ["C", 3.419, -0.41, 0], ["C", 1.231, 0.844, 0], ["O", 1.953, 2.004, 0], ["C", -0.165, 0.885, 0], ["H", -4.08, 0.288, -1.284], ["H", -2.731, 1.43, -1.313],
    ["H", -2.597, -0.116, -2.163], ["H", -2.782, -1.337, 0], ["H", -2.731, 1.43, 1.313], ["H", -2.597, -0.116, 2.163], ["H", -4.08, 0.288, 1.284], ["H", -0.766, -2.466, 0],
    ["H", 1.683, -2.521, 0], ["H", 3.794, -1.439, 0], ["H", 3.811, 0.087, -0.893], ["H", 3.811, 0.087, 0.893], ["H", 1.336, 2.753, 0], ["H", -0.68, 1.841, 0]];
  var BONDS = [[0, 1, 1], [1, 2, 1], [1, 3, 1], [3, 4, 2], [4, 5, 1], [5, 6, 2], [6, 7, 1], [6, 8, 1], [8, 9, 1], [8, 10, 2], [10, 3, 1], [0, 11, 1], [0, 12, 1], [0, 13, 1], [1, 14, 1],
    [2, 15, 1], [2, 16, 1], [2, 17, 1], [4, 18, 1], [5, 19, 1], [7, 20, 1], [7, 21, 1], [7, 22, 1], [9, 23, 1], [10, 24, 1]];
  function minus(a, b) { return [a[1] - b[1], a[2] - b[2], a[3] - b[3]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function far(a, b) { var d = minus(a, b); return Math.sqrt(dot(d, d)); }
  function atoms(angle) {                                             // the H of the OH goes round the line from carbon 1 to the oxygen atom
    var u = minus(AT[9], AT[8]), n = Math.sqrt(dot(u, u)), v = minus(AT[23], AT[9]), c = Math.cos(angle * RAD), s = Math.sin(angle * RAD), w, d;
    u = u.map(function (q) { return q / n; }); d = dot(u, v);
    w = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
    var h = [0, 1, 2].map(function (i) { return AT[9][i + 1] + d * u[i] + (v[i] - d * u[i]) * c + w[i] * s; });
    return AT.map(function (a, i) { return i === 23 ? ["H"].concat(h) : a; });
  }
  function nearest(at) { return [20, 21, 22].reduce(function (a, b) { return far(at[b], at[23]) < far(at[a], at[23]) ? b : a; }); }

  // Moves the picture, and makes it smaller when that is not enough, so that every ball stays inside. pts has [x, y, z, radius]; box has the left, right, upper and lower border.
  function fit(pts, o, box) {
    var q = pts.map(function (a) { var p = S.place(a, o), r = o.scale * p.f * a[3]; return [p.x - o.cx - r, p.y - o.cy - r, p.x - o.cx + r, p.y - o.cy + r]; });
    function end(k) { return (k < 2 ? Math.min : Math.max).apply(null, q.map(function (b) { return b[k]; })); }
    var s = Math.min(1, (box[1] - box[0]) / (end(2) - end(0)), (box[3] - box[2]) / (end(3) - end(1)));
    o.scale *= s;
    o.cx = Math.min(Math.max(o.cx, box[0] - s * end(0)), box[1] - s * end(2));
    o.cy = Math.min(Math.max(o.cy, box[2] - s * end(1)), box[3] - s * end(3));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var at = atoms(v.oh), toc = far(at[23], at[24]), tome = far(at[23], at[nearest(at)]);
      return { toc: toc, tome: tome, say: toc < 2.55 ? "c" : tome < 2.4 ? "me" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 6, scale: 44 }, at = atoms(v.oh), parts, f = t.f2;
      fit(at.map(function (a) { return a.slice(1).concat(0.36); }), o, [2, W - 2, 2, H - 2]);
      parts = S.molecule({ atoms: at, bonds: BONDS }, o, t.f2);
      function put(i) { return S.place(at[i].slice(1), o); }
      var color = "color-mix(in srgb, " + NEAR + " 78%, var(--ink, #1a1a1a))";
      [[24, m.toc], [nearest(at), m.tome]].forEach(function (b) {      // a thread for each distance; the shorter one is thick
        var p = put(23), q = put(b[0]), strong = b[1] === Math.min(m.toc, m.tome);
        parts.push({ z: 90, svg: '<line x1="' + f(p.x) + '" y1="' + f(p.y) + '" x2="' + f(q.x) + '" y2="' + f(q.y) + '" style="stroke:' + color + ";stroke-width:" + (strong ? 3 : 1.4) + ';stroke-dasharray:4 4"/>' });
      });
      var c = put(24);
      parts.push({ z: 91, svg: '<text class="lab" text-anchor="end" x="' + f(c.x - 16) + '" y="' + f(c.y + 4) + '" style="font-weight:bold">c</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
