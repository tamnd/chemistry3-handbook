/* P3, chapter 11: a box with a wall. Water passes through the gaps in both directions, sugar does not. See figure.yaml. */
chbFigure("p3-osmosis-in-box", (function () {
  var S = chbSpace, W = 440, H = 330, WALK = "RRLRRRLRLRRLRLRLRLRL";
  var SUGAR = [[1.42, -0.84, 0.3], [0.95, 0.02, -0.93], [1.24, 0.31, 0.9], [2.24, 0.48, -0.51], [1.96, -1.05, -0.87], [2.49, 1.17, 0.91]];
  var WATER = [[-1.94, -0.75, -0.63], [-2.34, -0.8, 0.29], [-0.68, 0.92, -0.05], [-1.27, 0.81, -0.96], [-1.25, 1.11, 0.65], [-1.04, -0.06, -0.74], [-0.95, -0.45, 0.69], [-0.52, -0.28, -0.23], [-0.58, 0.61, -0.76], [-2.5, -0.94, 0.93], [-1.51, -1.0, -1.12], [-0.86, -0.78, -0.57], [-2.19, -0.22, -0.85], [-1.43, 1.09, -0.18], [-1.57, -1.3, -0.14], [-2.39, -0.07, 0.52], [-1.49, -0.47, 0.04], [-0.99, 0.02, 0.14], [-2.63, -0.7, -0.98], [-2.44, 0.58, 0.37], [0.79, 1.03, 1.08], [0.97, 1.22, -0.23], [1.6, 1.32, 0.76], [0.83, -0.18, 0.04], [1.25, -0.82, -0.42], [2.15, -1.3, 0.12], [1.49, -1.3, -0.39], [1.92, 0.03, -1.0], [0.7, -0.63, -1.06], [1.06, -0.95, 0.96], [0.59, 0.51, -0.17], [0.62, 1.18, 0.31]];
  /* the molecule that passes in each step, and its new place */
  var MOVES = [[14, [2.33, -1.12, 0.82]], [18, [0.57, -0.81, -0.43]], [27, [-1.57, -1.3, -0.14]], [15, [1.17, 0.7, -0.48]], [19, [1.57, 1.17, -0.91]], [6, [2.37, -0.18, -0.01]], [21, [-2.63, -0.7, -0.98]], [13, [2.07, 1.3, -0.36]], [28, [-2.39, -0.07, 0.52]], [8, [2.41, 0.56, 0.31]], [12, [0.76, -1.16, 0.55]], [25, [-2.44, 0.58, 0.37]], [21, [1.74, -0.69, 1.07]], [14, [-0.95, -0.45, 0.69]], [1, [1.35, -0.07, 0.01]], [22, [-1.43, 1.09, -0.18]], [5, [2.76, -0.95, 0.52]], [12, [-0.58, 0.61, -0.76]], [2, [2.39, 0.23, 0.9]], [23, [-2.19, -0.22, -0.85]]];
  function count(k, w) { return WALK.slice(0, k).split(w).length - 1; }
  function where(p, v) { return S.place(p, { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 56 }); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { var r = count(v.k, "R"), l = count(v.k, "L"); return { right: r, left: l, net: r - l, say: v.k === 0 ? "start" : v.k <= 11 ? "more" : "even" }; },
    draw: function (v, m, t) {
      var pieces = [], at = WATER.slice(), last = -1, from = null, vi = t.lang === "vi";
      function line(a, b, colour, width, dash) {
        var p = where(a, v), q = where(b, v);
        pieces.push({ z: (p.z + q.z) / 2 - 0.3, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" stroke="' + colour + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + "/>" });
      }
      function ball(a, r, colour, rim) {
        var p = where(a, v);
        pieces.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + r + '" fill="' + colour + '" stroke="#1C1F26" stroke-width="' + (rim || 1) + '"/>' });
      }
      MOVES.slice(0, v.k).forEach(function (s) { from = at[s[0]]; at[s[0]] = s[1]; last = s[0]; });
      [-3, 3].forEach(function (x) { [[-1.5, -1.3, 1.5, -1.3], [1.5, -1.3, 1.5, 1.3], [1.5, 1.3, -1.5, 1.3], [-1.5, 1.3, -1.5, -1.3]].forEach(function (e) { line([x, e[0], e[1]], [x, e[2], e[3]], "#6B7280", 1.4); }); });
      [[-1.5, -1.3], [1.5, -1.3], [1.5, 1.3], [-1.5, 1.3]].forEach(function (e) { line([-3, e[0], e[1]], [0, e[0], e[1]], "#6B7280", 1.4); line([0, e[0], e[1]], [3, e[0], e[1]], "#6B7280", 1.4); });
      for (var k = 0; k < 6; k++) {                          /* the bars of the wall */
        var b = -1.3 + 2.6 * k / 5, c = [[b - 0.09, -1.5], [b + 0.09, -1.5], [b + 0.09, 1.5], [b - 0.09, 1.5]].map(function (e) { return where([0, e[1], e[0]], v); });
        pieces.push({ z: (c[0].z + c[2].z) / 2, svg: '<polygon points="' + c.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="#94A3B8" stroke="#1C1F26" stroke-width="1"/>' });
      }
      SUGAR.forEach(function (a) { ball(a, 23, "#E0637F"); });
      at.forEach(function (a, i) { ball(a, 8, i === last ? "#FACC15" : "#2A9D8F", i === last ? 2 : 1); });
      if (from) line(from, at[last], "#B45309", 2, true);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) +
        '<text class="num" x="8" y="16">' + (vi ? "xanh: nước, đỏ: đường, vàng: phân tử vừa đi qua" : "green: water, red: sugar, yellow: the one that has just passed") + "</text>";
    }
  };
})());
