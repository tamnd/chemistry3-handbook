/* E2, chapter 2: octan-1-ol to turn, with its long end or its short end in view; see figure.yaml. The places are those of
   structures/octan-1-ol.yaml, a calculated shape; `chb model octan-1-ol` prints them. */
chbFigure("octanol-molecule", (function () {
  var S = chbSpace, W = 460, H = 296;
  var OCTANOL = { atoms: [["O", 4.154, 1.013, 0.38], ["C", 3.92, -0.211, -0.302], ["C", 2.586, -0.82, 0.114], ["C", 1.401, 0.077, -0.254], ["C", 0.071, -0.569, 0.14], ["C",
      -1.113, 0.325, -0.228], ["C", -2.442, -0.321, 0.165], ["C", -3.626, 0.573, -0.202], ["C", -4.95, -0.066, 0.187], ["H", 4.137, 0.825, 1.334],
      ["H", 4.742, -0.896, -0.068], ["H", 3.941, -0.013, -1.378], ["H", 2.583, -0.983, 1.199], ["H", 2.473, -1.798, -0.369], ["H", 1.409, 0.27,
      -1.334], ["H", 1.497, 1.047, 0.249], ["H", -0.03, -1.538, -0.364], ["H", 0.063, -0.764, 1.219], ["H", -1.105, 0.52, -1.308], ["H", -1.013,
      1.294, 0.276], ["H", -2.543, -1.29, -0.339], ["H", -2.451, -0.516, 1.245], ["H", -3.532, 1.541, 0.302], ["H", -3.625, 0.767, -1.281], ["H",
      -4.996, -0.245, 1.266], ["H", -5.782, 0.59, -0.085], ["H", -5.089, -1.023, -0.326]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [0, 9, 1], [1, 10, 1], [1, 11, 1], [2, 12, 1], [2, 13, 1],
      [3, 14, 1], [3, 15, 1], [4, 16, 1], [4, 17, 1], [5, 18, 1], [5, 19, 1], [6, 20, 1], [6, 21, 1], [7, 22, 1], [7, 23, 1], [8, 24, 1], [8, 25, 1],
      [8, 26, 1]] };
  var MASS = { C: 12.011, H: 1.008, O: 15.999 };
  function short(i) { return i === 0 || i === 9; }                                        // the oxygen atom and its hydrogen atom
  function seen(i, pick) { return pick === 0 || (pick === 2) === short(i); }
  function mass(pick) { return OCTANOL.atoms.reduce(function (s, a, i) { return s + (seen(i, pick) ? MASS[a[0]] : 0); }, 0); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = OCTANOL.atoms.filter(function (a, i) { return seen(i, v.pick); }).length;
      return { n: n, share: 100 * mass(v.pick) / mass(0), say: ["all", "long", "short"][v.pick] };
    },
    draw: function (v, m, t) {
      var parts = S.molecule(OCTANOL, { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 33 }, t.f2), first = OCTANOL.bonds.length;
      parts = parts.map(function (p, i) {                                                  // each bond is single, so the atoms begin at `first`
        var b = i < first ? OCTANOL.bonds[i] : null, on = b ? seen(b[0], v.pick) && seen(b[1], v.pick) : seen(i - first, v.pick);
        return on ? p : { z: p.z, svg: '<g opacity="0.22">' + p.svg + "</g>" };
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
