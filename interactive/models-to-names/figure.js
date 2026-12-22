/* F4, chapter 8: four chains of six carbons that turn, without their hydrogens. The places are those that
   figs/F4/f4-08-problem-models-to-names.py prints: each bond has 1.53 angstroms and each angle 109.5 degrees. */
chbFigure("models-to-names", (function () {
  var S = chbSpace, W = 420, H = 240, SCALE = 34;
  var FOUR = [
    { atoms: [["C", -0.147, -1.914, -1.619], ["C", 0.736, -1.031, -0.736], ["C", -0.147, -0.147, 0.147], ["C", -1.031, 0.736, -0.736], ["C", 0.736, 0.736, 1.031], ["C", -0.147, 1.619, 1.914]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [2, 4, 1], [4, 5, 1]] },
    { atoms: [["C", -1.178, -0.883, -1.767], ["C", -0.294, -0, -0.883], ["C", -1.178, 0.883, -0], ["C", 0.589, -0.883, -0], ["C", 1.472, -0, 0.883], ["C", 0.589, 0.883, 1.767]],
      bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [3, 4, 1], [4, 5, 1]] },
    { atoms: [["C", 1.325, -1.031, -0.442], ["C", 0.442, -0.147, -1.325], ["C", -0.442, 0.736, -0.442], ["C", 0.442, 1.619, 0.442], ["C", -1.325, -0.147, 0.442], ["C", -0.442, -1.031, 1.325]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [2, 4, 1], [4, 5, 1]] },
    { atoms: [["C", -1.031, -0.442, -1.619], ["C", -0.147, 0.442, -0.736], ["C", -1.031, 1.325, 0.147], ["C", 0.736, -0.442, 0.147], ["C", 1.619, 0.442, 1.031], ["C", -0.147, -1.325, 1.031]],
      bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [3, 4, 1], [3, 5, 1]] }
  ];

  function ends(m) {                                             // the carbons with one neighbour
    return m.atoms.filter(function (a, i) {
      return m.bonds.filter(function (b) { return b[0] === i || b[1] === i; }).length === 1;
    }).length;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = FOUR[v.pick - 1];
      return { n: m.atoms.length, ends: ends(m), say: "work" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE };
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(FOUR[v.pick - 1], o, t.f2));
    },
  };
})());
