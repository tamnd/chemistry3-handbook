/* F7, chapter 6: the three rows of the table of ammonia as arrows, with one axis for each class; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("rows-as-arrows", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", ORANGE = "#B45309", PURPLE = "#86198F";
  var ROWS = [[1, 1, 1], [1, 1, -1], [2, -1, 0]], SIZE = [1, 2, 3];
  var NAME = ["A<tspan dy='4' font-size='10'>1</tspan>", "A<tspan dy='4' font-size='10'>2</tspan>", "E"], AXIS = ["E", "2C<tspan dy='4' font-size='10'>3</tspan>", "3σ<tspan dy='4' font-size='10'>v</tspan>"];
  function arrow(r) { var p = ROWS[r].map(function (x, k) { return x * Math.sqrt(SIZE[k]); }); return [p[0], p[2], p[1]]; }   // the mirrors go up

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
      var sum = 0;
      SIZE.forEach(function (n, k) { sum += n * ROWS[v.first - 1][k] * ROWS[v.second - 1][k]; });
      return { sum: sum, angle: Math.round(Math.acos(sum / 6) * 180 / Math.PI), say: v.first === v.second ? "itself" : "right" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 36 }, pieces = [];
      [[1, 0, 0], [0, 0, 1], [0, 1, 0]].forEach(function (e, k) {
        function far(s) { return e.map(function (x) { return s * x; }); }
        pieces = pieces.concat(seg(far(-0.7), far(2.3), o, t, 'stroke="#9CA3AF" stroke-width="1.4"'), [word(far(2.75), "<tspan fill='#6B7280'>" + AXIS[k] + "</tspan>", o, t, 0, 5)]);
      });
      [BLUE, ORANGE, PURPLE].forEach(function (colour, k) {
        var p = arrow(k), on = k === v.first - 1 || k === v.second - 1;
        pieces.push(shaft([0, 0, 0], p, o, t, colour, on ? 4.6 : 1.8), word(p.map(function (x) { return 1.18 * x; }), "<tspan fill='" + colour + "'>" + NAME[k] + "</tspan>", o, t, 0, 5));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
