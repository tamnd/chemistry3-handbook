/* P2, chapter 5: N2O4 as balls and sticks that turn and open. The places are those of the record in structures/. */
chbFigure("n2o4-3d", (function () {
  var S = chbSpace, W = 400, H = 220, NN = 178.2;
  function mol(nn) {
    var h = nn / 200, a = [["N", h, 0, 0], ["O", h + 0.4516, 1.101, 0], ["O", h + 0.4516, -1.101, 0],
      ["N", -h, 0, 0], ["O", -h - 0.4516, 1.101, 0], ["O", -h - 0.4516, -1.101, 0]];
    var b = [[0, 1, 2], [0, 2, 1], [3, 4, 2], [3, 5, 1]];
    return { atoms: a, bonds: nn < 220 ? b.concat([[0, 3, 1]]) : b };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var nn = Math.round(10 * (NN + v.away)) / 10;
      return { nn: nn, say: v.away === 0 ? "pair" : nn < 220 ? "stretched" : "two" };
    },
    draw: function (v, m, t) {
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        S.paint(S.molecule(mol(m.nn), { turn: v.turn, tilt: v.tilt, cx: 200, cy: 112, scale: 58 }, t.f2));
    },
  };
})());
