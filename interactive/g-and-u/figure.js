/* F7, chapter 6: two patterns of signs on trans-1,2-dichloroethene, and the way from an atom through the centre; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("g-and-u", (function () {
  var S = chbSpace, W = 400, H = 290, BLUE = "#1D4ED8", ORANGE = "#B45309", PURPLE = "#86198F";
  var FLAT = { atoms: [["Cl", -1.6327, 1.4276, 0], ["C", -0.677, 0, 0], ["C", 0.677, 0, 0], ["Cl", 1.6327, -1.4276, 0], ["H", -1.1833, -0.9483, 0], ["H", 1.1833, 0.9483, 0]],
    bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 1], [1, 4, 1], [2, 5, 1]] };
  var OUTER = [0, 3, 4, 5], SIGNS = [[1, 1, -1, -1], [1, -1, 1, -1]];      // the two chlorine atoms, then the two hydrogen atoms
  function place(k) { return FLAT.atoms[OUTER[k]].slice(1); }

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
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = SIGNS[v.pattern - 1], k = v.atom - 1, n = s[k] * s[k % 2 ? k - 1 : k + 1];
      return { product: n, say: v.go < 100 ? "way" : n === 1 ? "g" : "u" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 40 }, pieces = S.molecule(FLAT, o, t.f2), a = place(v.atom - 1), s = 1 - v.go / 50;
      function far(p, k) { return p.map(function (q) { return k * q; }); }
      pieces = pieces.concat(seg(far(a, 0.8), far(a, -0.8), o, t, 'stroke="' + PURPLE + '" stroke-width="1.6" stroke-dasharray="3 2"'), [ring([0, 0, 0], 0.09, o, t, 'fill="' + PURPLE + '"')]);
      SIGNS[v.pattern - 1].forEach(function (n, k) {
        var p = place(k), d = Math.hypot(p[0], p[1], p[2]);
        pieces.push(word(far(p, 1 + 0.6 / d), "<tspan font-size='22' fill='" + (n > 0 ? BLUE : ORANGE) + "'>" + (n > 0 ? "+" : "−") + "</tspan>", o, t, 0, 7));
      });
      a = ring(far(a, s), 0.15, o, t, 'fill="#BE123C" stroke="#fff" stroke-width="1.5"');
      a.z += 0.6;
      pieces.push(a);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
