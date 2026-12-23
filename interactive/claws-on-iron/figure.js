/* E1, chapter 9: one iron ion with water or oxalate ions round it; see figure.yaml. An ideal shape: the six oxygen atoms at the
   iron stand on the corners of an octahedron, and each oxalate ion lies flat in the plane of its two corners. */
chbFigure("claws-on-iron", (function () {
  var S = chbSpace, W = 420, H = 290, FAR = 2.0;               // FAR: from the iron to an oxygen atom, in angstroms, rounded
  var PAIRS = [[[1, 0, 0], [0, 1, 0]], [[-1, 0, 0], [0, 0, 1]], [[0, -1, 0], [0, 0, -1]]];   // the two corners of each claw
  var AXIS = [1, -1, 1], IRON = "#E57936", HELD = "#86198F";
  var CORNER = FAR / Math.SQRT2;
  // One oxalate ion in its own plane: (along the way out from the iron, across it). The first two atoms are at the iron.
  var OXALATE = [["O", CORNER, CORNER], ["O", CORNER, -CORNER], ["C", 2.51, 0.78], ["C", 2.51, -0.78], ["O", 3.57, 1.39], ["O", 3.57, -1.39]];
  var BONDS = [[0, 2, 1], [1, 3, 1], [2, 3, 1], [2, 4, 2], [3, 5, 2]];

  function claw(p) {
    return { atoms: OXALATE.map(function (a) {
      return [a[0]].concat([0, 1, 2].map(function (k) {
        return (a[1] * (p[0][k] + p[1][k]) + a[2] * (p[0][k] - p[1][k])) / Math.SQRT2;
      }));
    }), bonds: BONDS };
  }
  // A water molecule at the corner u, with its two hydrogen atoms away from the iron, in the plane of u and w.
  function water(u, w) {
    var atoms = [["O"].concat(u.map(function (x) { return FAR * x; }))];
    [1, -1].forEach(function (s) {
      atoms.push(["H"].concat(u.map(function (x, k) { return (FAR + 0.59) * x + s * 0.76 * w[k]; })));
    });
    return { atoms: atoms, bonds: [[0, 1, 1], [0, 2, 1]] };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var q = S.view(AXIS, v.turn, v.tilt), off = Math.acos(Math.min(1, Math.abs(q[2]) / Math.sqrt(3))) * 180 / Math.PI;
      return { held: 2 * v.claws, free: 6 - 2 * v.claws,
        say: v.claws === 0 ? "water" : v.claws < 3 ? "some" : off <= 8 ? "flat" : "closed" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 31 }, out = [];
      function hold(u, held) {                                   // from the skin of the iron to the skin of the oxygen
        var a = S.place(u.map(function (x) { return 0.62 * x; }), o), b = S.place(u.map(function (x) { return (FAR - 0.36) * x; }), o);
        out.push({ z: 0.55 * FAR * S.view(u, v.turn, v.tilt)[2], svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) +
          '" y2="' + t.f2(b.y) + '" stroke="' + (held ? HELD : "#6B7280") + '" stroke-width="' + (held ? 2.4 : 1.2) + '" stroke-dasharray="4 3"/>' });
      }
      PAIRS.forEach(function (p, i) {
        var held = i < v.claws;
        if (held) out = out.concat(S.molecule(claw(p), o, t.f2));
        p.forEach(function (u, k) {
          hold(u, held);
          if (!held) out = out.concat(S.molecule(water(u, p[1 - k]), o, t.f2));
        });
      });
      var c = S.place([0, 0, 0], o), r = 0.62 * o.scale;
      out.push({ z: 0, svg: '<circle class="atom" cx="' + t.f2(c.x) + '" cy="' + t.f2(c.y) + '" r="' + t.f2(r) + '" fill="' + IRON + '"/>' +
        '<text x="' + t.f2(c.x) + '" y="' + t.f2(c.y + 5) + '" font-size="14" fill="#1F2328" text-anchor="middle">Fe<tspan dy="-5" font-size="10">3+</tspan></text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
