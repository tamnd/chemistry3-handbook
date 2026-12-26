/* F7, chapter 3: methane and the four chloromethanes, each with the arrow of its measured dipole moment; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("chloromethanes-with-arrows", (function () {
  var S = chbSpace, W = 400, H = 290;
  var LIST = [
    { atoms: [["C", 0, 0, 0], ["H", 0.6276, 0.6276, 0.6276], ["H", -0.6276, -0.6276, 0.6276], ["H", 0.6276, -0.6276, -0.6276], ["H", -0.6276, 0.6276, -0.6276]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] },
    { atoms: [["C", 0, 0, 0], ["Cl", 0, -1.7854, 0], ["H", 1.0357, 0.3397, 0], ["H", -0.5179, 0.3397, -0.8969], ["H", -0.5179, 0.3397, 0.8969]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] },
    { atoms: [["C", 0, 0, 0], ["Cl", 1.4666, -0.9856, 0], ["Cl", -1.4666, -0.9856, 0], ["H", 0, 0.6059, -0.9], ["H", 0, 0.6059, 0.9]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] },
    { atoms: [["C", 0, 0, 0], ["Cl", 1.6759, -0.5438, 0], ["Cl", -0.838, -0.544, 1.4514], ["Cl", -0.838, -0.544, -1.4514], ["H", -0.0001, 1.073, 0]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] },
    { atoms: [["C", 0, 0, 0], ["Cl", 1.0202, 1.0202, 1.0202], ["Cl", -1.0202, 1.0202, -1.0202], ["Cl", 1.0202, -1.0202, -1.0202], ["Cl", -1.0202, -1.0202, 1.0202]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] }];
  var SIZE = [0, 1.87, 1.6, 1.01, 0], SAY = ["td", "three", "two", "three", "td"];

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
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { debye: SIZE[v.count], say: SAY[v.count] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 150, scale: 50 }, y = 1.3, long = 0.8 * m.debye;
      var pieces = S.molecule(LIST[v.count], o, t.f2);
      if (m.debye) pieces = pieces.concat(seg([0, -2.3, 0], [0, y, 0], o, t, 'stroke="#9CA3AF" stroke-width="1.4" stroke-dasharray="3 3"'), [shaft([0, y, 0], [0, y + long, 0], o, t, "#BE123C", 3.6)]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
