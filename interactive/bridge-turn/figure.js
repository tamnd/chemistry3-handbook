/* O1, chapter 10: the bridge of ethene and bromine with the bromide ion on the free side, to turn. The places are built from
   round lengths, as in figs/O1/_o1_10.py: C to C 1.5, C to Br 2.1, C to H 1.09 angstroms. The carbon atoms are on x. */
chbFigure("bridge-turn", (function () {
  var S = chbSpace, W = 420, H = 270;
  var BRIDGE = { atoms: [["C", -0.75, 0, 0], ["C", 0.75, 0, 0], ["Br", 0, 1.96, 0], ["H", -1.22, -0.22, -0.96], ["H", -1.22, -0.22, 0.96], ["H", 1.22, -0.22, -0.96],
      ["H", 1.22, -0.22, 0.96], ["Br", 1.9, -3, 0]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 0, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1], [1, 6, 1]] };

  function bond(v) {                                            // the angle between the eye and the bond of the two carbon atoms
    return Math.acos(Math.min(1, Math.abs(S.view([1, 0, 0], v.turn, v.tilt)[2]))) * 180 / Math.PI;
  }

  // How much smaller the picture must be so that the sign of each charge, above its ball, stays inside.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) { return Math.min(s, room / Math.max(o.cy - S.place(a, o).y, 1)); }, 1);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = bond(v);
      return { angle: a, say: v.tilt >= 60 ? "above" : v.tilt <= -60 ? "below" : a <= 20 ? "front" : a >= 70 ? "side" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 112, scale: 38 };
      o.scale *= fit([[0, 1.96, 0], [1.9, -3, 0]], o, 87);
      function sign(at, text) {
        var p = S.place(at, o);
        return '<text class="lab" style="font-size:15px" text-anchor="middle" x="' + t.f2(p.x + 21) + '" y="' + t.f2(p.y - 11) + '">' + text + "</text>";
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(BRIDGE, o, t.f2)) + sign([0, 1.96, 0], "+") + sign([1.9, -3, 0], "\u2212");
    },
  };
})());
