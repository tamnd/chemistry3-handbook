/* B2, chapter 3: ATP and two magnesium ions, from the coordinates of the crystal 4DH3 of the Protein Data Bank, without hydrogens. The
   molecule is turned so that its long axis lies across. The reader turns it and lights a part. The still picture is figs/B2/b2-03-space.py. */
chbFigure("turn-atp", (function () {
  var S = chbSpace, W = 420, H = 380, SCALE = 20, METAL = "#4D7C0F", INKS = ["#0F766E", "#86198F", METAL];
  var ATOMS = [
    ["Mg", 6.018, -1.562, 0.736], ["Mg", 3.598, 1.662, 1.545], ["P", 6.384, 1.291, 0.119], ["O", 6.925, 2.333, -0.835], ["O", 6.108, 1.879, 1.487],
    ["O", 7.356, 0.156, 0.174], ["P", 4.519, -0.306, -1.717], ["O", 4.694, -1.702, -1.25], ["O", 5.178, 0.121, -2.99], ["O", 4.906, 0.751, -0.474],
    ["P", 1.686, -0.417, -0.818], ["O", 1.366, -1.886, -0.822], ["O", 1.931, 0.235, 0.493], ["O", 2.907, -0.113, -1.885], ["O", 0.465, 0.382, -1.506],
    ["C", 0.65, 1.754, -1.852], ["C", -0.589, 2.578, -1.533], ["O", -1.783, 1.988, -2.094], ["C", -0.915, 2.761, -0.046], ["O", -0.048, 3.717, 0.592],
    ["C", -2.366, 3.159, -0.157], ["O", -2.478, 4.548, -0.529], ["C", -2.907, 2.278, -1.258], ["N", -3.486, 0.978, -0.783],
    ["C", -2.837, -0.177, -0.438], ["N", -3.708, -1.15, -0.063], ["C", -4.943, -0.618, -0.165], ["C", -6.34, -1.06, 0.064],
    ["N", -6.595, -2.321, 0.495], ["N", -7.356, -0.168, -0.165], ["C", -7.136, 1.097, -0.595], ["N", -5.894, 1.572, -0.831],
    ["C", -4.783, 0.787, -0.639]];
  var CHAIN = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], IONS = [0, 1], REST = ATOMS.map(function (a, i) { return i; }).slice(14);
  var PARTS = [REST, CHAIN, IONS];

  function far(a, b) { return Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]); }
  // Two atoms nearer than 1.75 angstroms have a bond, and an oxygen nearer than 2.7 to a metal ion holds it.
  var BONDS = [], HOLD = [];
  ATOMS.forEach(function (a, i) {
    ATOMS.forEach(function (b, j) {
      if (j <= i) return;
      if (i > 1) { if (far(a, b) < 1.75) BONDS.push([i - 2, j - 2, 1]); } else if (j > 1 && far(a, b) < 2.7) HOLD.push([i, j]);
    });
  });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = PARTS[v.part - 1], span = 0;
      p.forEach(function (i) { p.forEach(function (j) { span = Math.max(span, far(ATOMS[i], ATOMS[j])); }); });
      return { atoms: p.length, span: span, say: ["body", "chain", "metal"][v.part - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE };
      var spot = ATOMS.map(function (a) { return S.place([a[1], a[2], a[3]], o); });
      var glow = PARTS[v.part - 1].map(function (i) {
        return '<circle cx="' + t.f2(spot[i].x) + '" cy="' + t.f2(spot[i].y) + '" r="' + t.f2(SCALE * spot[i].f * (i < 2 ? 0.95 : 0.72)) + '" fill="' + INKS[v.part - 1] + '" fill-opacity="0.3"/>';
      }).join("");
      var parts = S.molecule({ atoms: ATOMS.slice(2), bonds: BONDS }, o, t.f2);
      HOLD.forEach(function (h) {
        var a = spot[h[0]], b = spot[h[1]];
        parts.push({ z: Math.min(a.z, b.z) - 0.4, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) +
          '" stroke="' + METAL + '" stroke-width="2" stroke-dasharray="3 3"/>' });
      });
      IONS.forEach(function (i) {
        var p = spot[i], r = SCALE * p.f * 0.55;
        parts.push({ z: p.z, svg: '<circle class="atom" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="#A3C76D"/><text class="symbol" x="' + t.f2(p.x) + '" y="' +
          t.f2(p.y + 0.32 * r) + '" font-size="' + t.f2(0.9 * r) + '" fill="#1F2328" text-anchor="middle">Mg</text>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + glow + S.paint(parts);
    },
  };
})());
