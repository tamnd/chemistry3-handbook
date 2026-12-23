/* A1, chapter 7: one EDTA round a cobalt ion, from entry 1551607 of the Crystallography Open Database, without the
   hydrogens. The reader turns it and lights one ring after the other. The still picture is figs/A1/a1-07-claw-in-space.py. */
chbFigure("claw-in-space", (function () {
  var S = chbSpace, W = 420, H = 300, SCALE = 34, BLUE = "#1D4ED8", COBALT = "#F090A0";
  var ATOMS = [
    ["Co", 0, 0, 0], ["N", -0.897, 0.971, 1.408], ["C", -2.282, 1.224, 0.88], ["C", -2.142, 1.609, -0.575],
    ["N", -1.377, 0.507, -1.243], ["C", -0.8, 0.097, 2.603], ["C", 0.579, -0.54, 2.588], ["O", 1.171, -0.559, 1.446],
    ["O", 1.049, -1.007, 3.625], ["C", -0.157, 2.258, 1.639], ["C", 0.959, 2.451, 0.654], ["O", 1.037, 1.564, -0.282],
    ["O", 1.724, 3.409, 0.764], ["C", -2.237, -0.695, -1.511], ["C", -1.987, -1.794, -0.502], ["O", -0.977, -1.588, 0.302],
    ["O", -2.677, -2.8, -0.493], ["C", -0.656, 0.893, -2.481], ["C", 0.5, -0.101, -2.641], ["O", 0.848, -0.736, -1.561],
    ["O", 1.026, -0.29, -3.743]];
  var RINGS = [[0, 1, 2, 3, 4], [0, 1, 5, 6, 7], [0, 1, 9, 10, 11], [0, 4, 13, 14, 15], [0, 4, 17, 18, 19]];             // the metal, and then four atoms of the claw

  function far(a, b) { return Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]); }
  // Two atoms of the claw nearer than 1.7 angstroms have a bond, and each atom nearer than 2.2 to the metal holds it.
  var BONDS = [], HANDS = [];
  ATOMS.forEach(function (a, i) {
    ATOMS.forEach(function (b, j) {
      if (j <= i) return;
      if (i === 0) { if (far(a, b) < 2.2) HANDS.push(j); } else if (far(a, b) < 1.7) BONDS.push([i - 1, j - 1, 1]);
    });
  });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var r = RINGS[v.ring - 1], p = ATOMS[r[1]], q = ATOMS[r[4]], a = far(p, ATOMS[0]), b = far(q, ATOMS[0]), c = far(p, q);
      return { angle: Math.acos((a * a + b * b - c * c) / (2 * a * b)) * 180 / Math.PI, atoms: r.length, hands: HANDS.length,
        say: v.ring === 1 ? "back" : "arm" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE };
      var spot = ATOMS.map(function (a) { return S.place([a[1], a[2], a[3]], o); });
      var patch = RINGS[v.ring - 1].map(function (i) { return t.f2(spot[i].x) + "," + t.f2(spot[i].y); }).join(" ");
      var parts = S.molecule({ atoms: ATOMS.slice(1), bonds: BONDS }, o, t.f2), r = SCALE * spot[0].f * 0.5;
      HANDS.forEach(function (i) {
        var a = ATOMS[i], d = far(a, ATOMS[0]), ends = [0.5 / d, 1 - 0.36 / d].map(function (f) { return S.place([f * a[1], f * a[2], f * a[3]], o); });
        parts.push({ z: (spot[0].z + spot[i].z) / 2, svg: '<line x1="' + t.f2(ends[0].x) + '" y1="' + t.f2(ends[0].y) + '" x2="' + t.f2(ends[1].x) + '" y2="' +
          t.f2(ends[1].y) + '" stroke="#8A94A3" stroke-width="5"/>' });
      });
      parts.push({ z: spot[0].z, svg: '<circle class="atom" cx="' + t.f2(spot[0].x) + '" cy="' + t.f2(spot[0].y) + '" r="' + t.f2(r) + '" fill="' + COBALT +
        '"/><text class="symbol" x="' + t.f2(spot[0].x) + '" y="' + t.f2(spot[0].y + 0.32 * r) + '" font-size="' + t.f2(0.9 * r) + '" fill="#1F2328" text-anchor="middle">Co</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><polygon points="' + patch + '" fill="' + BLUE + '" fill-opacity="0.25" stroke="' + BLUE +
        '" stroke-opacity="0.45" stroke-width="7" stroke-linejoin="round"/>' + S.paint(parts);
    },
  };
})());
