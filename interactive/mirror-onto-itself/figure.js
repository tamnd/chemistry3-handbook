/* O1, chapter 6: a molecule and its mirror image on one place. The places are those of structures/2-bromopropane.yaml and
   2-bromobutane.yaml, calculated shapes, with the middle at zero, without hydrogen. The two halves of 2-bromopropane are made equal. */
chbFigure("mirror-onto-itself", (function () {
  var S = chbSpace, W = 420, H = 230;
  var TWO = [
    { name: "2-bromopropane", partner: [2, 1, 0, 3], bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1]],
      atoms: [["C", -0.798, 0.147, -1.261], ["C", -0.148, -0.395, -0], ["C", -0.798, 0.147, 1.261], ["Br", 1.744, 0.101, -0]] },
    { name: "2-bromobutane", partner: [0, 1, 2, 3, 4], bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [2, 4, 1]],
      atoms: [["C", 2.098, 0.16, -0.121], ["C", 0.85, -0.377, 0.571], ["C", -0.43, 0.352, 0.163], ["C", -1.599, -0.018, 1.065], ["Br", -0.919, -0.117, -1.678]] }
  ];
  TWO.forEach(function (m) {
    var n = m.atoms.length, mid = [1, 2, 3].map(function (k) { return m.atoms.reduce(function (s, a) { return s + a[k]; }, 0) / n; });
    m.atoms = m.atoms.map(function (a) { return [a[0], a[1] - mid[0], a[2] - mid[1], a[3] - mid[2]]; });
    /* the mirror image, with its atoms in the order of the atoms on which they may lie */
    m.image = { atoms: m.partner.map(function (i) { var a = m.atoms[i]; return [a[0], -a[1], a[2], a[3]]; }), bonds: m.bonds };
    m.fit = S.fit(m, m.image);
  });
  function image(m, v) {
    if (v.help) return m.fit.molecule;
    return { atoms: m.image.atoms.map(function (a) { return [a[0]].concat(S.view([a[1], a[2], a[3]], v.turn, 0)); }), bonds: m.bonds };
  }
  function apart(m, q) {
    var sum = 0;
    m.atoms.forEach(function (a, i) { for (var k = 1; k < 4; k++) sum += Math.pow(a[k] - q.atoms[i][k], 2); });
    return Math.sqrt(sum / m.atoms.length);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn" },
    model: function (v) {
      var m = TWO[v.which - 1], now = apart(m, image(m, v));
      return { now: now, best: m.fit.misfit, say: now < 0.01 ? "match" : v.help ? "never" : "search" };
    },
    draw: function (v, r, t) {
      var m = TWO[v.which - 1], o = { turn: 25, tilt: 22, cx: W / 2, cy: 100, scale: 60 };
      var large = S.molecule(m, o, t.f2), small = S.molecule(image(m, v), Object.assign({ ghost: true }, o), t.f2);
      small.forEach(function (p) { p.z += 0.6; });      // a small ball in the middle of a large one stays in sight
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(large.concat(small)) +
        '<text class="lab" x="' + W / 2 + '" y="' + (H - 10) + '" text-anchor="middle">' + m.name + "</text>";
    },
  };
})());
