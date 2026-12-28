/* I3, chapter 1: ferrocene, one ring turned against the other. Lengths are in angstroms, the axis of the molecule goes up. See figure.yaml. */
chbFigure("ferrocene-in-space", (function () {
  var S = chbSpace, W = 440, H = 320, FAR = 2.064, SIDE = 1.44, OUT = 1.08, R = 0.5;
  var WIDE = SIDE / (2 * Math.sin(Math.PI / 5)), HIGH = Math.sqrt(FAR * FAR - WIDE * WIDE);

  function molecule(ring) {                                     // the lower ring first, then the upper one; carbon atoms before hydrogen atoms
    var atoms = [], bonds = [];
    [[-HIGH, 0], [HIGH, ring]].forEach(function (s) {
      var first = atoms.length;
      ["C", "H"].forEach(function (kind) {
        for (var k = 0; k < 5; k += 1) {
          var a = (s[1] + 72 * k) * Math.PI / 180, r = kind === "C" ? WIDE : WIDE + OUT;
          atoms.push([kind, r * Math.sin(a), s[0], r * Math.cos(a)]);
        }
      });
      for (var j = 0; j < 5; j += 1) {
        bonds.push([first + j, first + (j + 1) % 5, 1]);
        bonds.push([first + j, first + 5 + j, 1]);
      }
    });
    return { atoms: atoms, bonds: bonds };
  }

  function apart(p, q) { return 100 * Math.hypot(p[1] - q[1], p[2] - q[2], p[3] - q[3]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = v.ring % 72, m = molecule(v.ring).atoms, carbon = m.filter(function (p) { return p[0] === "C"; });
      var d = carbon.map(function (p) { return apart(p, ["Fe", 0, 0, 0]); }), near = Infinity;
      for (var i = 0; i < 5; i += 1) for (var j = 5; j < 10; j += 1) near = Math.min(near, apart(carbon[i], carbon[j]));
      a = Math.min(a, 72 - a);
      return { angle: a, near: Math.min.apply(null, d), far: Math.max.apply(null, d), rings: near, say: a === 0 ? "over" : a === 36 ? "gap" : "between" };
    },
    draw: function (v, m, t) {
      var mol = molecule(v.ring), o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 50 }, out = S.molecule(mol, o, t.f2), fe = S.place([0, 0, 0], o);
      mol.atoms.forEach(function (p) {                          // from iron to each carbon atom, from surface to surface
        if (p[0] !== "C") return;
        var q = p.slice(1), e = [R / FAR, 1 - 0.36 / FAR].map(function (s) { return S.place(q.map(function (x) { return s * x; }), o); });
        out.push({ z: (S.place(q, o).z + fe.z) / 2, svg: '<line class="stick" style="opacity:0.45" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) +
          '" y2="' + t.f2(e[1].y) + '"/>' });
      });
      var r = R * o.scale;
      out.push({ z: fe.z, svg: '<circle class="atom" cx="' + t.f2(fe.x) + '" cy="' + t.f2(fe.y) + '" r="' + t.f2(r) + '" fill="#CBD2DA"/><text class="symbol" x="' + t.f2(fe.x) +
        '" y="' + t.f2(fe.y + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="#1F2328" text-anchor="middle">Fe</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
