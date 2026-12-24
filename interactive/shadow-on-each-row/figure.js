/* F7, chapter 7: a set as an arrow, and its three shadows on the rows of the table of ammonia; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("shadow-on-each-row", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", ORANGE = "#B45309", PURPLE = "#86198F";
  var ROWS = [[1, 1, 1], [1, 1, -1], [2, -1, 0]], WAY = [[1, 0, 0], [0, 0, 1], [0, 1, 0]];      // A1 to the right, A2 to the reader, E up
  var NAME = ["A<tspan dy='4' font-size='10'>1</tspan>", "A<tspan dy='4' font-size='10'>2</tspan>", "E"];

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
  function shaft(p, q, o, t, colour, wide, dash) {              // an arrow in space from p to q
    var a = S.place(p, o), b = S.place(q, o), n = Math.hypot(b.x - a.x, b.y - a.y), h = Math.min(11, 0.6 * n), x = (b.x - a.x) / (n || 1), y = (b.y - a.y) / (n || 1);
    var c = [b.x - h * x, b.y - h * y], w = 0.45 * h;
    return { z: (a.z + b.z) / 2 + 0.3, svg: '<path d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(c[0]) + " " + t.f2(c[1]) + '" stroke="' + colour + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + "/>" +
      '<path d="M' + t.f2(b.x) + " " + t.f2(b.y) + "L" + t.f2(c[0] - w * y) + " " + t.f2(c[1] + w * x) + "L" + t.f2(c[0] + w * y) + " " + t.f2(c[1] - w * x) + 'Z" fill="' + colour + '"/>' };
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = [v.one, v.two, v.pair], on = n.filter(function (k) { return k > 0; }).length;
      function sum(c) { return n[0] * ROWS[0][c] + n[1] * ROWS[1][c] + n[2] * ROWS[2][c]; }
      return { e: sum(0), c: sum(1), s: sum(2), say: ["none", "single", "flat", "all"][on] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 22 }, pieces = [], n = [v.one, v.two, v.pair], end = [v.one, v.pair, v.two], look = 'stroke="#6B7280" stroke-width="1.3" stroke-dasharray="3 2"';
      WAY.forEach(function (e, k) {
        var colour = [BLUE, ORANGE, PURPLE][k], j;
        function far(s) { return e.map(function (x) { return s * x; }); }
        pieces = pieces.concat(seg([0, 0, 0], far(4.5), o, t, 'stroke="#9CA3AF" stroke-width="1.4"'), [word(far(5.2), "<tspan fill='" + colour + "'>" + NAME[k] + "</tspan>", o, t, 0, 5)]);
        for (j = 0; j < n[k]; j++) pieces = pieces.concat(seg(far(j + 0.06), far(j + 0.94), o, t, 'stroke="' + colour + '" stroke-width="5"'));
      });
      if (m.say === "flat" || m.say === "all") {
        pieces = pieces.concat(seg(end, [end[0], 0, end[2]], o, t, look), seg([end[0], 0, end[2]], [end[0], 0, 0], o, t, look), seg([end[0], 0, end[2]], [0, 0, end[2]], o, t, look), seg(end, [0, end[1], 0], o, t, look));
      }
      if (m.say !== "none") pieces.push(shaft([0, 0, 0], end, o, t, "#1F2937", 3));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
