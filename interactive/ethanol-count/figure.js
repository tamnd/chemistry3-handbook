/* P2, chapter 1: molecules of ethanol that turn, with a coefficient. The places are those of structures/ethanol.yaml,
   the shape of least energy by the force field MMFF94; `chb model ethanol` prints them. */
chbFigure("ethanol-count", (function () {
  var S = chbSpace;
  var ETHANOL = { atoms: [["C", -1.218, 0.267, 0], ["C", 0.046, -0.566, 0], ["O", 1.171, 0.3, 0], ["H", -1.25, 0.918, -0.88],
    ["H", -2.106, -0.371, 0], ["H", -1.25, 0.918, 0.88], ["H", 0.089, -1.199, 0.891], ["H", 0.089, -1.199, -0.891],
    ["H", 1.964, -0.263, 0]],
  bonds: [[0, 1, 1], [1, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [1, 6, 1], [1, 7, 1], [2, 8, 1]] };
  // The farthest atom is 2.42 of the units of a scale from the middle, so a molecule stays in the picture at every turn when its scale is 42 or less.
  var W = 420, H = 230;

  function count(e) { return ETHANOL.atoms.filter(function (a) { return a[0] === e; }).length; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { c: v.n * count("C"), h: v.n * count("H"), o: v.n * count("O"), say: v.n === 1 ? "one" : "more" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', scale = [41, 40, 28][v.n - 1];
      for (var i = 0; i < v.n; i++) {
        out += S.paint(S.molecule(ETHANOL, { turn: v.turn, tilt: v.tilt, cx: W * (i + 0.5) / v.n, cy: 102, scale: scale }, t.f2));
      }
      out += '<text class="lab" x="' + W / 2 + '" y="' + (H - 8) + '" text-anchor="middle">' + (v.n === 1 ? "" : v.n + " ") +
        'C<tspan class="sub" dy="3">2</tspan><tspan dy="-3">H</tspan><tspan class="sub" dy="3">5</tspan><tspan dy="-3">OH</tspan></text>';
      return out;
    },
  };
})());
