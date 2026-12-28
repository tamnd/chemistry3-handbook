/* T4, chapter 2: five of the seven carriers side by side, turned together. In space x goes right, y up and z toward the reader. */
chbFigure("fed-seven-molecules", (function () {
  var S = chbSpace, W = 440, H = 200, SCALE = 20, MASS = { H: 1.008, C: 12.011, N: 14.007, O: 15.999 };
  var FIVE = [
    { key: "ammonia", x: 34, name: "ammonia", nameVi: "ammonia", tonnes: 185, atoms: [["N", 0, 0.286, 0], ["H", -0.938, -0.095, 0], ["H", 0.469, -0.095, 0.812], ["H", 0.469, -0.095, -0.812]],
      bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] },
    { key: "methanol", x: 100, name: "methanol", nameVi: "methanol", tonnes: 102,
      atoms: [["C", 0.341, -0.151, 0], ["O", -1.086, -0.151, 0], ["H", 0.714, -1.181, 0], ["H", 0.714, 0.364, 0.892], ["H", 0.714, 0.364, -0.892], ["H", -1.396, 0.754, 0]],
      bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1]] },
    { key: "ethene", x: 172, name: "ethene", nameVi: "ethene", tonnes: 162,
      atoms: [["C", 0.669, 0, 0], ["C", -0.669, 0, 0], ["H", 1.232, 0, 0.929], ["H", 1.232, 0, -0.929], ["H", -1.232, 0, 0.929], ["H", -1.232, 0, -0.929]],
      bonds: [[0, 1, 2], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]] },
    { key: "propene", x: 264, name: "propene", nameVi: "propene", tonnes: 113,
      atoms: [["C", 1.128, -0.138, 0], ["C", -0.22, 0.505, 0], ["C", -1.375, -0.172, 0], ["H", 1.688, 0.172, 0.887], ["H", 1.688, 0.172, -0.887], ["H", 1.065, -1.231, 0], ["H", -0.243, 1.592, 0],
        ["H", -1.402, -1.257, 0], ["H", -2.326, 0.353, 0]],
      bonds: [[0, 1, 1], [1, 2, 2], [0, 3, 1], [0, 4, 1], [0, 5, 1], [1, 6, 1], [2, 7, 1], [2, 8, 1]] },
    { key: "benzene", x: 376, name: "benzene", nameVi: "benzene", tonnes: 42,
      atoms: [["C", 1.397, 0, 0], ["C", 0.699, 0, 1.21], ["C", -0.699, 0, 1.21], ["C", -1.397, 0, 0], ["C", -0.699, 0, -1.21], ["C", 0.699, 0, -1.21], ["H", 2.481, 0, 0], ["H", 1.24, 0, 2.149],
        ["H", -1.24, 0, 2.149], ["H", -2.481, 0, 0], ["H", -1.24, 0, -2.149], ["H", 1.24, 0, -2.149]],
      bonds: [[0, 1, 2], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 5, 2], [5, 0, 1], [0, 6, 1], [1, 7, 1], [2, 8, 1], [3, 9, 1], [4, 10, 1], [5, 11, 1]] }];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var one = FIVE[v.which - 1], all = 0, carbon = 0;
      one.atoms.forEach(function (a) { all += MASS[a[0]]; if (a[0] === "C") carbon += MASS.C; });
      return { carbon: 100 * carbon / all, tonnes: one.tonnes, say: one.key };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      FIVE.forEach(function (one, k) {
        var o = { turn: v.turn, tilt: v.tilt, cx: one.x, cy: 84, scale: SCALE };
        if (k === v.which - 1) out += '<rect class="fill-soft" x="' + (one.x - 34) + '" y="163" width="68" height="22" rx="4"/>';
        out += S.paint(S.molecule({ atoms: one.atoms, bonds: one.bonds }, o, t.f2));
        out += '<text class="lab" x="' + one.x + '" y="178" text-anchor="middle">' + (t.lang === "vi" ? one.nameVi : one.name) + "</text>";
      });
      return out;
    },
  };
})());
