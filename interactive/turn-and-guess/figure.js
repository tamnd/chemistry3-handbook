/* P1, chapter 11: eight molecules without a name. The reader turns one, counts, decides if it is polar, and then asks for the
   answer. The central atom stands first in each list. The places are those of the records in structures/: chlorine-trifluoride,
   dichloromethane, xenon-tetrafluoride, phosphorus-trifluoride, sulfur-tetrafluoride, bromine-pentafluoride,
   xenon-difluoride and boron-trifluoride. */
chbFigure("turn-and-guess", (function () {
  var S = chbSpace, W = 420, H = 280;
  var LIST = [
    { say: "tee", atoms: [["Cl", 0, 0, 0], ["F", 0, 1.598, 0], ["F", 1.696, 0.0741, 0], ["F", -1.696, 0.0741, 0]] },
    { say: "twotwo", atoms: [["C", 0, 0, 0], ["Cl", 1.467, -0.9856, 0], ["Cl", -1.467, -0.9856, 0], ["H", 0, 0.6059, -0.9], ["H", 0, 0.6059, 0.9]] },
    { say: "square", atoms: [["Xe", 0, 0, 0], ["F", 1.935, 0, 0], ["F", 0, 0, 1.935], ["F", -1.935, 0, 0], ["F", 0, 0, -1.935]] },
    { say: "pyramid", atoms: [["P", 0, 0, 0], ["F", 1.357, -0.7711, 0], ["F", -0.6786, -0.7711, 1.175], ["F", -0.6786, -0.7711, -1.175]] },
    { say: "seesaw", atoms: [["S", 0, 0, 0], ["F", 1.643, -0.0995, 0], ["F", -1.643, -0.0995, 0], ["F", 0, -0.977, 1.197], ["F", 0, -0.977, -1.197]] },
    { say: "pyramid4", atoms: [["Br", 0, 0, 0], ["F", 0, -1.689, 0], ["F", 1.767, -0.1608, 0], ["F", 0, -0.1608, -1.767], ["F", -1.767, -0.1608, 0], ["F", 0, -0.1608, 1.767]] },
    { say: "line", atoms: [["Xe", 0, 0, 0], ["F", 1.974, 0, 0], ["F", -1.974, 0, 0]] },
    { say: "triangle", atoms: [["B", 0, 0, 0], ["F", 1.307, 0, 0], ["F", -0.6535, 0, 1.132], ["F", -0.6535, 0, -1.132]] }
  ];

  function angle(p, q) {
    var dot = p[1] * q[1] + p[2] * q[2] + p[3] * q[3];
    var size = Math.hypot(p[1], p[2], p[3]) * Math.hypot(q[1], q[2], q[3]);
    return Math.acos(Math.max(-1, Math.min(1, dot / size))) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var one = LIST[v.n - 1], ends = one.atoms.slice(1), low = 180;
      ends.forEach(function (p, i) { ends.forEach(function (q, j) { if (j > i) low = Math.min(low, angle(p, q)); }); });
      return { atoms: one.atoms, bonds: ends.length, angle: low, say: v.show ? one.say : "hidden" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 58 };
      var bonds = m.atoms.slice(1).map(function (_, i) { return [0, i + 1, 1]; });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        S.paint(S.molecule({ atoms: m.atoms, bonds: bonds }, o, t.f2));
    },
  };
})());
