/* F4, chapter 2: ethanol and dimethyl ether turn together. The places are those of structures/ethanol.yaml and
   structures/dimethyl-ether.yaml, the shapes of least energy by the force field MMFF94. */
chbFigure("one-formula-two-models", (function () {
  var S = chbSpace;
  var ETHANOL = { atoms: [["C", -1.218, 0.267, 0], ["C", 0.046, -0.566, 0], ["O", 1.171, 0.3, 0], ["H", -1.25, 0.918, -0.88],
    ["H", -2.106, -0.371, 0], ["H", -1.25, 0.918, 0.88], ["H", 0.089, -1.199, 0.891], ["H", 0.089, -1.199, -0.891],
    ["H", 1.964, -0.263, 0]],
  bonds: [[0, 1, 1], [1, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [1, 6, 1], [1, 7, 1], [2, 8, 1]] };
  var ETHER = { atoms: [["C", 1.175, 0.266, 0], ["O", 0, -0.533, 0], ["C", -1.175, 0.266, 0], ["H", 1.213, 0.892, -0.897],
    ["H", 1.213, 0.892, 0.897], ["H", 2.044, -0.398, 0], ["H", -2.044, -0.398, 0], ["H", -1.213, 0.892, -0.897],
    ["H", -1.213, 0.892, 0.897]],
  bonds: [[0, 1, 1], [1, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [2, 6, 1], [2, 7, 1], [2, 8, 1]] };
  var W = 420, H = 210;

  function onOxygen(m) {
    return m.bonds.filter(function (b) {
      var pair = m.atoms[b[0]][0] + m.atoms[b[1]][0];
      return pair === "OH" || pair === "HO";
    }).length;
  }
  function name(x, text) {
    return '<text class="lab" x="' + x + '" y="' + (H - 26) + '" text-anchor="middle">' + text + '</text>' +
      '<text class="lab" x="' + x + '" y="' + (H - 8) + '" text-anchor="middle">C<tspan class="sub" dy="3">2</tspan>' +
      '<tspan dy="-3">H</tspan><tspan class="sub" dy="3">6</tspan><tspan dy="-3">O</tspan></text>';
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { atoms: ETHANOL.atoms.length, left: onOxygen(ETHANOL), right: onOxygen(ETHER),
        say: v.turn === 25 && v.tilt === 20 ? "front" : "other" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += S.paint(S.molecule(ETHANOL, { turn: v.turn, tilt: v.tilt, cx: 105, cy: 88, scale: 40 }, t.f2));
      out += S.paint(S.molecule(ETHER, { turn: v.turn, tilt: v.tilt, cx: 315, cy: 88, scale: 40 }, t.f2));
      return out + name(105, "ethanol") + name(315, "dimethyl ether");
    },
  };
})());
