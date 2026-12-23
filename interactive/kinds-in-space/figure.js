/* A2, chapter 6: the three dimethylbenzenes as balls and sticks. Each carbon atom has the letter of its kind (0 is a), and -1 is hydrogen. The places in angstroms are
   those of the records in structures/ (rdkit, ETKDGv3 and MMFF94). All is drawn without perspective, so that an atom can hide another one exactly. */
chbFigure("kinds-in-space", (function () {
  var S = chbSpace, W = 420, H = 286, KINDS = ["#4D7C0F", "#C2410C", "#7C3AED", "#0369A1", "#A16207"], PALE = ["#DBE5CF", "#F3D9CE", "#E5D8FB", "#CDE1EC", "#ECE0CD"];
  var NAME = ["1,2-dimethylbenzene", "1,3-dimethylbenzene", "1,4-dimethylbenzene"];
  var THREE = [
    { atoms: [[0, -1.49, 2.04, 0.0], [1, -0.7, 0.75, 0.0], [2, -1.39, -0.47, 0.0], [3, -0.69, -1.68, 0.0], [3, 0.69, -1.68, 0.0], [2, 1.39, -0.47, 0.0], [1, 0.7, 0.75, 0.0], [0, 1.49, 2.04, 0.0], [-1, -2.57, 1.85, 0.0], [-1, -1.26, 2.62, 0.89], [-1, -1.26, 2.62, -0.89], [-1, -2.48, -0.49, 0.0], [-1, -1.24, -2.62, 0.0], [-1, 1.24, -2.62, 0.0], [-1, 2.48, -0.49, 0.0], [-1, 1.26, 2.62, -0.89], [-1, 1.26, 2.62, 0.89], [-1, 2.57, 1.85, 0.0]],
      bonds: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 1], [6, 7], [0, 8], [0, 9], [0, 10], [2, 11], [3, 12], [4, 13], [5, 14], [7, 15], [7, 16], [7, 17]] },
    { atoms: [[0, -2.52, -1.45, -0.26], [1, -1.22, -0.7, -0.29], [2, -1.21, 0.7, -0.27], [3, 0.0, 1.39, -0.27], [2, 1.21, 0.7, -0.27], [1, 1.22, -0.7, -0.29], [0, 2.52, -1.45, -0.26], [4, 0.0, -1.39, -0.28], [-1, -3.31, -0.88, -0.75], [-1, -2.43, -2.41, -0.78], [-1, -2.81, -1.64, 0.78], [-1, -2.14, 1.25, -0.26], [-1, 0.0, 2.48, -0.25], [-1, 2.14, 1.25, -0.26], [-1, 3.31, -0.88, -0.75], [-1, 2.43, -2.41, -0.78], [-1, 2.81, -1.64, 0.78], [-1, 0.0, -2.48, -0.27]],
      bonds: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [5, 7], [7, 1], [0, 8], [0, 9], [0, 10], [2, 11], [3, 12], [4, 13], [6, 14], [6, 15], [6, 16], [7, 17]] },
    { atoms: [[0, 2.91, 0.0, 0.26], [1, 1.41, 0.0, 0.3], [2, 0.7, 1.21, 0.28], [2, -0.7, 1.21, 0.28], [1, -1.41, 0.0, 0.3], [0, -2.91, 0.0, 0.26], [2, -0.7, -1.21, 0.28], [2, 0.7, -1.21, 0.28], [-1, 3.31, 0.88, 0.77], [-1, 3.31, -0.88, 0.77], [-1, 3.26, 0.0, -0.77], [-1, 1.23, 2.15, 0.27], [-1, -1.23, 2.15, 0.27], [-1, -3.26, 0.0, -0.77], [-1, -3.31, 0.88, 0.77], [-1, -3.31, -0.88, 0.77], [-1, -1.23, -2.15, 0.27], [-1, 1.23, -2.15, 0.27]],
      bonds: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [4, 6], [6, 7], [7, 1], [0, 8], [0, 9], [0, 10], [2, 11], [3, 12], [5, 13], [5, 14], [5, 15], [6, 16], [7, 17]] }
  ];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var all = THREE[v.number - 1].atoms.filter(function (a) { return a[0] >= 0; }), pairs = 0, odd = 0, kinds = {}, mirror;
      var at = all.map(function (a) { kinds[a[0]] = 1; return S.view([a[1], a[2], a[3]], v.turn, v.tilt); });
      at.forEach(function (p, i) {
        for (var k = 0; k < i; k++) {
          if (Math.hypot(p[0] - at[k][0], p[1] - at[k][1]) >= 0.2) continue;
          pairs++;
          if (all[i][0] !== all[k][0]) odd++;
        }
      });
      // a mirror stands across the line of sight when each atom has one as far in front of the middle as it lies behind it
      mirror = pairs > 0 && at.every(function (p) { return at.some(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] + q[2]) < 0.3; }); });
      return { kinds: Object.keys(kinds).length, pairs: pairs, say: mirror ? "mirror" : odd ? "other" : "free" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 128, scale: 36 }, mol = THREE[v.number - 1], f2 = t.f2, out = [];
      var at = mol.atoms.map(function (a) { return S.place([a[1], a[2], a[3]], o, true); });
      mol.bonds.forEach(function (b) {
        var p = at[b[0]], q = at[b[1]];
        out.push({ z: Math.min(p.z, q.z) - 0.01, svg: '<line class="stick" x1="' + f2(p.x) + '" y1="' + f2(p.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '"/>' });
      });
      mol.atoms.forEach(function (a, i) {
        var k = a[0], p = at[i];
        out.push({ z: p.z, svg: k < 0 ? '<circle fill="#FFFFFF" fill-opacity="0.6" stroke="#6B7280" cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="6.5"/>' :
          '<circle fill="' + PALE[k] + '" stroke="' + KINDS[k] + '" stroke-width="1.6" cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="12"/><text x="' + f2(p.x) + '" y="' + f2(p.y + 4.6) +
          '" font-size="14" fill="' + KINDS[k] + '" text-anchor="middle">' + "abcde".charAt(k) + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) +
        '<text class="lab" x="' + W / 2 + '" y="274" text-anchor="middle" style="font-size:16px">' + v.number + ". " + NAME[v.number - 1] + "</text>";
    },
  };
})());
