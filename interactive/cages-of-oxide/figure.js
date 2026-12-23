/* I1, chapter 9: the cages P4, P4O6 and P4O10 to turn, in angstroms. See figure.yaml. */
chbFigure("cages-of-oxide", (function () {
  var S = chbSpace, W = 440, H = 344, FOUR = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], NAME = [["P", 4], ["P", 4, "O", 6], ["P", 4, "O", 10]];

  function far(p, q) { return Math.hypot(p[1] - q[1], p[2] - q[2], p[3] - q[3]); }
  function cage(edge, arm, out) {                 // the corners lie in a cube, and an oxygen lies over the middle of each edge
    var s = edge / Math.sqrt(8), top = s + Math.sqrt(Math.max(0, arm * arm - 2 * s * s)), atoms = FOUR.map(function (c) { return ["P", s * c[0], s * c[1], s * c[2]]; }), bonds = [], i, j;
    if (arm) [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach(function (c) { [1, -1].forEach(function (g) { atoms.push(["O", g * top * c[0], g * top * c[1], g * top * c[2]]); }); });
    if (out) FOUR.forEach(function (c) { var r = s + out / Math.sqrt(3); atoms.push(["O", r * c[0], r * c[1], r * c[2]]); });
    for (i = 0; i < atoms.length; i++) for (j = 0; j < i; j++) if (far(atoms[i], atoms[j]) < (arm ? 1.7 : 2.3) && (!arm || atoms[i][0] !== atoms[j][0])) bonds.push([j, i, 1]);
    return { atoms: atoms, bonds: bonds };
  }
  var ALL = [cage(2.199, 0, 0), cage(2.95, 1.64, 0), cage(2.79, 1.604, 1.43)];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = ALL[v.step], pp = m.bonds.filter(function (b) { return m.atoms[b[1]][0] === "P"; }).length;
      return { pp: pp, po: m.bonds.length - pp, far: 100 * far(m.atoms[0], m.atoms[1]), number: 2 * (m.atoms.length - 4) / 4, say: ["p4", "p4o6", "p4o10"][v.step] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 46 }, mol = ALL[v.step], parts = S.molecule(mol, o, t.f2), i, j, p, q;
      if (v.step) for (i = 0; i < 4; i++) for (j = 0; j < i; j++) {        // where the six edges were
        p = S.place(mol.atoms[i].slice(1), o); q = S.place(mol.atoms[j].slice(1), o);
        parts.push({ z: (p.z + q.z) / 2 - 0.01, svg: '<line class="ref" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) + '<text class="lab" style="font-size:15px" x="14" y="26">' +
        NAME[v.step].map(function (s, k) { return k % 2 ? '<tspan dy="4" font-size="11">' + s + "</tspan>" : "<tspan" + (k ? ' dy="-4"' : "") + ">" + s + "</tspan>"; }).join("") + "</text>";
    },
  };
})());
