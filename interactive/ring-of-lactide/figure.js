/* M1, chapter 12: L-lactide in space, a boat that turns. The places are those of structures/l-lactide.yaml, a calculated shape,
   turned as a whole: the two CH groups stand at the left and at the right, and up is up. */
chbFigure("ring-of-lactide", (function () {
  var S = chbSpace, W = 420, H = 250, SCALE = 31;
  var MOL = { atoms: [["C", -2.78, -0.031, -0.019], ["C", -1.327, 0.43, 0], ["C", -0.632, -0.028, 1.28], ["O", -1.215, -0.312,
      2.319], ["O", 0.722, -0.059, 1.201], ["C", 1.327, 0.43, 0], ["C", 2.78, -0.032, 0.019], ["C", 0.632, -0.028,
      -1.28], ["O", 1.215, -0.312, -2.319], ["O", -0.722, -0.059, -1.201], ["H", -3.338, 0.362, 0.836], ["H",
      -3.276, 0.295, -0.939], ["H", -2.841, -1.126, 0.006], ["H", -1.308, 1.526, -0.024], ["H", 1.308, 1.526,
      0.024], ["H", 3.338, 0.362, -0.836], ["H", 3.276, 0.295, 0.939], ["H", 2.841, -1.126, -0.006]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 2], [2, 4, 1], [4, 5, 1], [5, 6, 1], [5, 7, 1], [7, 8, 2], [7, 9, 1], [9, 1, 1],
      [0, 10, 1], [0, 11, 1], [0, 12, 1], [1, 13, 1], [5, 14, 1], [6, 15, 1], [6, 16, 1], [6, 17, 1]] };
  var CH = [1, 5], REST = [2, 4, 7, 9];                         // the atoms of the ring

  function mean(list) { return list.reduce(function (s, i) { return s + MOL.atoms[i][2]; }, 0) / list.length; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { height: 100 * (mean(CH) - mean(REST)), say: Math.abs(v.tilt) >= 65 ? "top" : "boat" }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE };
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(MOL, o, t.f2));
    },
  };
})());
