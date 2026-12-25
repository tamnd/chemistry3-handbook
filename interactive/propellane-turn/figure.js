/* O3, chapter 2: [1.1.1]propellane; see figure.yaml. The axis of the two inside atoms is x. */
chbFigure("propellane-turn", (function () {
  var S = chbSpace, W = 420, H = 270, HALF = 0.80, SIDE = 1.501, CH = 1.083, WIDE = 57.25 * Math.PI / 180;
  var OUT = Math.sqrt(SIDE * SIDE - HALF * HALF), RED = "#BE123C", ORANGE = "#B45309";
  var CAGE = (function () {
    var atoms = [["C", -HALF, 0, 0], ["C", HALF, 0, 0]], bonds = [], k, a, n;
    function at(r, w) { return [0, r * Math.cos(w), r * Math.sin(w)]; }
    for (k = 0; k < 3; k++) {
      a = 2 * Math.PI * k / 3;
      n = atoms.length;
      atoms.push(["C"].concat(at(OUT, a)));
      [-1, 1].forEach(function (s) {
        var p = at(OUT + CH * Math.cos(WIDE), a), q = CH * Math.sin(WIDE) * s;
        atoms.push(["H", 0, p[1] - q * Math.sin(a), p[2] + q * Math.cos(a)]);
      });
      bonds.push([0, n, 1], [1, n, 1], [n, n + 1, 1], [n, n + 2, 1]);
    }
    return { atoms: atoms, bonds: bonds };
  })();

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var off = Math.acos(Math.min(1, Math.abs(S.view([1, 0, 0], v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { angle: Math.round(off * 100) / 100, say: off < 3 ? "along" : off > 77 ? "side" : "between" };
    },
    draw: function (v, m, t) {
      var a = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 50 }, parts = S.molecule(CAGE, a, t.f2);
      var p = S.place([-HALF, 0, 0], a), q = S.place([HALF, 0, 0], a);
      parts.push({ z: Math.min(p.z, q.z) - 0.01, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) +
        '" stroke="' + RED + '" stroke-width="2.4" stroke-dasharray="6 4"/>' });
      [p, q].forEach(function (s) {                                                // a ring round each inside atom
        parts.push({ z: s.z + 0.01, svg: '<circle cx="' + t.f2(s.x) + '" cy="' + t.f2(s.y) + '" r="' + t.f2(50 * s.f * 0.36 + 2) + '" fill="none" stroke="' + ORANGE + '" stroke-width="2.4"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
