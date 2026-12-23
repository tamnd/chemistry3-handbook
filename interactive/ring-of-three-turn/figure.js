/* O1, chapter 13: oxirane beside oxolane, to one scale. The places of the atoms are those of the records in structures/. The bent bonds of the small ring are
   a model: a bow (a parabola) that stands off the straight line by v.bend hundredths of an angstrom at its middle. */
chbFigure("ring-of-three-turn", (function () {
  var S = chbSpace, W = 420, H = 210, SCALE = 34, ORANGE = "#C2570C";
  var SMALL = { atoms: [["C", 0.751, -0.407, 0], ["C", -0.751, -0.407, 0], ["O", 0, 0.814, 0], ["H", 1.267, -0.675, -0.913], ["H", 1.267, -0.675, 0.913],
    ["H", -1.267, -0.675, 0.913], ["H", -1.267, -0.675, -0.913]], bonds: [[0, 3, 1], [0, 4, 1], [1, 5, 1], [1, 6, 1]] };
  var RING = [[0, 1], [1, 2], [2, 0]];
  var LARGE = { atoms: [["C", -1.01, -0.721, 0.22], ["C", -1.01, 0.721, -0.22], ["C", 0.394, 1.156, 0.137], ["O", 1.233, 0, 0], ["C", 0.394, -1.156, -0.137],
    ["H", -1.782, -1.329, -0.259], ["H", -1.154, -0.776, 1.306], ["H", -1.782, 1.329, 0.259], ["H", -1.154, 0.776, -1.306], ["H", 0.763, 1.959, -0.507],
    ["H", 0.453, 1.489, 1.179], ["H", 0.453, -1.489, -1.179], ["H", 0.763, -1.959, 0.507]],
  bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 0, 1], [0, 5, 1], [0, 6, 1], [1, 7, 1], [1, 8, 1], [2, 9, 1], [2, 10, 1], [4, 11, 1], [4, 12, 1]] };

  function minus(a, b) { return [a[1] - b[1], a[2] - b[2], a[3] - b[3]]; }
  function size(u) { return Math.hypot(u[0], u[1], u[2]); }
  function angle(m, a, o, b) {
    var u = minus(m.atoms[a], m.atoms[o]), w = minus(m.atoms[b], m.atoms[o]);
    return Math.acos((u[0] * w[0] + u[1] * w[1] + u[2] * w[2]) / size(u) / size(w)) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      // Each bow leaves its atom at an angle to the straight line: the slope of the parabola at its end is 4 times the bend over the length.
      var length = size(minus(SMALL.atoms[0], SMALL.atoms[2])), off = Math.atan(4 * v.bend / 100 / length) * 180 / Math.PI;
      var leave = angle(SMALL, 0, 2, 1) + 2 * off;
      return { straight: angle(SMALL, 0, 2, 1), leave: leave, five: angle(LARGE, 2, 3, 4), say: v.bend < 1 ? "line" : leave < 100 ? "less" : leave <= 112 ? "good" : "more" };
    },
    draw: function (v, m, t) {
      var a = { turn: v.turn, tilt: v.tilt, cx: 110, cy: 96, scale: SCALE }, b = { turn: v.turn, tilt: v.tilt, cx: 305, cy: 96, scale: SCALE };
      var parts = S.molecule(SMALL, a, t.f2), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function spot(p) { var q = S.place(p, a); return t.f2(q.x) + " " + t.f2(q.y); }
      RING.forEach(function (r) {
        var p = SMALL.atoms[r[0]].slice(1), q = SMALL.atoms[r[1]].slice(1), mid = p.map(function (x, k) { return (x + q[k]) / 2; }), n = size(mid), d = [];
        for (var i = 0; i <= 24; i++) {
          var s = 0.2 + 0.6 * i / 24, up = 4 * v.bend / 100 * s * (1 - s) / n;       // the middle of the ring is at the origin
          d.push(spot(p.map(function (x, k) { return x + s * (q[k] - x) + up * mid[k]; })));
        }
        if (v.bend >= 1) parts.push({ z: -99, svg: '<path class="ref" d="M' + spot(p) + "L" + spot(q) + '"/>' });
        parts.push({ z: S.view(mid, v.turn, v.tilt)[2], svg: '<path d="M' + d.join("L") + '" fill="none" stroke="' + ORANGE + '" stroke-width="3.4" stroke-linecap="round"/>' });
      });
      out.push(S.paint(parts), S.paint(S.molecule(LARGE, b, t.f2)));
      [[110, "oxirane"], [305, "oxolane"]].forEach(function (s) {
        out.push('<text class="lab" x="' + s[0] + '" y="200" text-anchor="middle" style="font-size:13px">' + s[1] + "</text>");
      });
      return out.join("");
    },
  };
})());
