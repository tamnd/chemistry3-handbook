/* I1, chapter 1: CF4 and SF6 at one scale, to turn. Places in angstroms. See figure.yaml. */
chbFigure("first-member-3d", (function () {
  var S = chbSpace, W = 440, H = 260, A = 0.7593, B = 1.5607;
  var FOUR = { atoms: [["C", 0, 0, 0], ["F", A, A, A], ["F", -A, A, -A], ["F", A, -A, -A], ["F", -A, -A, A]], bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] };
  var SIX = { atoms: [["S", 0, 0, 0], ["F", B, 0, 0], ["F", -B, 0, 0], ["F", 0, B, 0], ["F", 0, -B, 0], ["F", 0, 0, B], ["F", 0, 0, -B]],
    bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [0, 6, 1]] };
  function far(m, i, j) { var p = m.atoms[i], q = m.atoms[j]; return Math.hypot(p[1] - q[1], p[2] - q[2], p[3] - q[3]); }
  // the shortest way between two fluorine atoms
  function near(m) {
    var best = 9, i, j;
    for (i = 1; i < m.atoms.length; i++) for (j = i + 1; j < m.atoms.length; j++) best = Math.min(best, far(m, i, j));
    return best;
  }
  function show(m, o, edges, f2) {
    var parts = S.molecule(m, o, f2), d = near(m), i, j, a, b;
    function on(p, q, s) { return S.place([1, 2, 3].map(function (k) { return p[k] + s * (q[k] - p[k]); }), o); }
    if (edges) for (i = 1; i < m.atoms.length; i++) for (j = i + 1; j < m.atoms.length; j++) if (far(m, i, j) < 1.01 * d) {
      a = on(m.atoms[i], m.atoms[j], 0.17); b = on(m.atoms[i], m.atoms[j], 0.83);       // from ball to ball, not from middle to middle
      parts.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + f2(a.x) + '" y1="' + f2(a.y) + '" x2="' + f2(b.x) + '" y2="' + f2(b.y) +
        '" stroke-width="2" stroke="#0D9488" style="stroke:color-mix(in srgb, #0D9488 74%, var(--ink, #1a1a1a))"/>' });
    }
    return S.paint(parts);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { cf: 100 * far(FOUR, 0, 1), cff: 100 * near(FOUR), sf: 100 * far(SIX, 0, 1), sff: 100 * near(SIX), say: v.edges ? "edges" : "sticks" };
    },
    draw: function (v, m, t) {
      function o(cx) { return { turn: v.turn, tilt: v.tilt, cx: cx, cy: 118, scale: 54 }; }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + show(FOUR, o(112), v.edges, t.f2) + show(SIX, o(318), v.edges, t.f2) +
        '<text class="lab" x="112" y="246" text-anchor="middle">CF₄</text><text class="lab" x="318" y="246" text-anchor="middle">SF₆</text>';
    },
  };
})());
