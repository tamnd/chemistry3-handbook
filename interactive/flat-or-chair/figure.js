/* S14, chapter 7: the ring of benzene and the ring of cyclohexane, carbon atoms only, to turn and to tilt. The sides and the
   angle are measured values (NIST CCCBDB). The still picture is figs/S14/s14-07-flat-or-chair.py. */
chbFigure("flat-or-chair", (function () {
  var S = chbSpace, W = 420, H = 280;
  var SIDE = [1.397, 1.530], ANGLE = [120, 111.28];

  function ring(kind) {
    var wide = 2 * SIDE[kind] * Math.sin(ANGLE[kind] * Math.PI / 360) / Math.sqrt(3);
    var up = Math.sqrt(Math.max(0, SIDE[kind] * SIDE[kind] - wide * wide)) / 2, atoms = [], bonds = [];
    if (up < 1e-6) up = 0;
    for (var k = 0; k < 6; k++) {
      atoms.push(["C", wide * Math.sin(k * Math.PI / 3), k % 2 ? -up : up, wide * Math.cos(k * Math.PI / 3)]);
      bonds.push([k, (k + 1) % 6, 1]);
    }
    return { atoms: atoms, bonds: bonds, up: up };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var r = ring(v.kind);
      return { height: 200 * r.up, angle: ANGLE[v.kind], ring: r, say: (v.kind ? "chair" : "flat") + (v.tilt === 0 ? "side" : "") };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 68 };
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(m.ring, o, t.f2));
    },
  };
})());
