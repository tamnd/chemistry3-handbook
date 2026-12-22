/* P1, chapter 3: salicylic acid and aspirin that turn. The two lie on each other by their rings, so a move of the first
   slider changes only the place where the reaction happens. The places are those of structures/salicylic-acid.yaml and
   structures/aspirin.yaml, calculated shapes; aspirin is turned as a whole. */
chbFigure("aspirin-turn", (function () {
  var S = chbSpace, W = 420, H = 264, SCALE = 23;
  var ACID = { atoms: [["O", 2.617, -1.061, 0.27], ["C", 1.983, -0.019, 0.278], ["O", 2.578, 1.169, 0.474],
      ["C", 0.52, 0.068, 0.08], ["C", -0.145, 1.302, 0.102], ["C", -1.528, 1.359, -0.088], ["C", -2.253,
      0.187, -0.3], ["C", -1.599, -1.044, -0.324], ["C", -0.219, -1.105, -0.135], ["O", 0.34, -2.355, -0.174],
      ["H", 3.527, 0.955, 0.588], ["H", 0.404, 2.226, 0.267], ["H", -2.04, 2.319, -0.069], ["H", -3.329,
      0.232, -0.448], ["H", -2.163, -1.959, -0.49], ["H", 1.307, -2.274, -0.03]],
    bonds: [[0, 1, 2], [1, 2, 1], [1, 3, 1], [3, 4, 2], [4, 5, 1], [5, 6, 2], [6, 7, 1], [7, 8, 2], [8, 3, 1],
      [8, 9, 1], [2, 10, 1], [4, 11, 1], [5, 12, 1], [6, 13, 1], [7, 14, 1], [9, 15, 1]] };
  var ASPIRIN = { atoms: [["C", 1.624, -4.009, -1.274], ["C", 0.939, -2.679, -1.387], ["O", 0.895, -2.008,
      -2.41], ["O", 0.36, -2.367, -0.162], ["C", -0.224, -1.097, -0.153], ["C", -1.612, -1.04, -0.325], ["C",
      -2.261, 0.193, -0.298], ["C", -1.528, 1.36, -0.087], ["C", -0.144, 1.298, 0.104], ["C", 0.525, 0.065,
      0.081], ["C", 1.992, -0.011, 0.312], ["O", 2.671, -1.017, 0.397], ["O", 2.559, 1.204, 0.437], ["H",
      2.371, -3.976, -0.477], ["H", 2.133, -4.234, -2.215], ["H", 0.886, -4.789, -1.077], ["H", -2.181,
      -1.951, -0.489], ["H", -3.337, 0.244, -0.444], ["H", -2.034, 2.323, -0.068], ["H", 0.402, 2.223, 0.275],
      ["H", 3.51, 1.006, 0.566]],
    bonds: [[0, 1, 1], [1, 2, 2], [1, 3, 1], [3, 4, 1], [4, 5, 2], [5, 6, 1], [6, 7, 2], [7, 8, 1], [8, 9, 2],
      [9, 4, 1], [9, 10, 1], [10, 11, 2], [10, 12, 1], [0, 13, 1], [0, 14, 1], [0, 15, 1], [5, 16, 1], [6, 17,
      1], [7, 18, 1], [8, 19, 1], [12, 20, 1]] };
  var NEW = { 1: [15], 2: [0, 1, 2, 13, 14, 15] };             // the atoms on the patch
  var MASS = { C: 12.011, H: 1.008, O: 15.999 };                // g/mol

  function pick(v) { return v.pick === 1 ? ACID : ASPIRIN; }
  function molar(m) { return m.atoms.reduce(function (s, a) { return s + MASS[a[0]]; }, 0); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var g = molar(pick(v));
      return { n: pick(v).atoms.length, g: g, gram: 2 * g / molar(ACID), say: v.pick === 1 ? "acid" : "aspirin" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 119, scale: SCALE };
      var patch = NEW[v.pick].map(function (i) {
        var a = pick(v).atoms[i], p = S.place([a[1], a[2], a[3]], o);
        return '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(SCALE * (a[0] === "H" ? 0.55 : 0.75)) + '" fill="#F5C518"/>';
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><g opacity="0.4">' + patch.join("") + "</g>" + S.paint(S.molecule(pick(v), o, t.f2));
    },
  };
})());
