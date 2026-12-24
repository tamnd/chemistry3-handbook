/* O2, chapter 11: the trans and the cis form of azobenzene, turned together. The still twin is figs/O2/o2-11-azo-turn.py, and the lengths and angles are
   the same. The list is closed: only this molecule. */
chbFigure("azo-turn", (function () {
  var S = chbSpace, W = 420, H = 220, D = Math.PI / 180, GREEN = "#0F6868", BROWN = "#B45309";
  function add(p, s, q) { return [p[0] + s * q[0], p[1] + s * q[1], p[2] + s * q[2]]; }
  function around(axis, degrees, p) {                                  // the point p after a turn around a unit axis
    var c = Math.cos(degrees * D), s = Math.sin(degrees * D), k = axis, d = k[0] * p[0] + k[1] * p[1] + k[2] * p[2];
    var x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return c * p[i] + s * x[i] + (1 - c) * d * k[i]; });
  }

  // Azobenzene from its lengths and angles. torsion is the angle C-N=N-C, corner the angle C-N=N, twist the turn of each ring.
  function azobenzene(torsion, corner, twist) {
    var atoms = [["N", 0, 0, 0], ["N", 1.25, 0, 0]], bonds = [[0, 1, 2]], a = (180 - corner) * D;
    [-1, 1].forEach(function (side, i) {
      var d = around([1, 0, 0], side * torsion / 2, [side * Math.cos(a), Math.sin(a), 0]);
      var flat = around(d, twist, around([1, 0, 0], side * torsion / 2, [-side * Math.sin(a), Math.cos(a), 0]));
      var first = atoms.length, middle = add([1.25 * i, 0, 0], 2.81, d);
      function put(symbol, r, k) { atoms.push([symbol].concat(add(add(middle, -r * Math.cos(60 * k * D), d), -r * Math.sin(60 * k * D), flat))); }
      for (var k = 0; k < 6; k++) { put("C", 1.39, k); bonds.push([first + k, first + (k + 1) % 6, 1]); }
      bonds.push([i, first, 1]);
      for (k = 1; k < 6; k++) { bonds.push([first + k, atoms.length, 1]); put("H", 2.47, k); }
    });
    return { atoms: atoms, bonds: bonds };
  }
  function move(m, how) {                                              // the middle of the molecule goes to the origin, then how() turns each point
    var c = [1, 2, 3].map(function (k) { return m.atoms.reduce(function (s, a) { return s + a[k]; }, 0) / m.atoms.length; });
    return { bonds: m.bonds, atoms: m.atoms.map(function (a) { return [a[0]].concat(how([a[1] - c[0], a[2] - c[1], a[3] - c[2]])); }) };
  }
  // The trans form lies in the plane of the page at the start, with its two far carbon atoms on one level.
  var TRANS = move(azobenzene(180, 114, 0), function (p) { return [p[0], p[2], -p[1]]; });
  var far = [1, 2].map(function (k) { return TRANS.atoms[16][k] - TRANS.atoms[5][k]; }), lie = Math.atan2(far[1], far[0]) / D;
  TRANS = move(TRANS, function (p) { return around([0, 0, 1], -lie, p); });
  var CIS = move(azobenzene(10, 122, 55), function (p) { return p; });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = v.turn * D, b = v.tilt * D, open = 100 * Math.abs(Math.cos(a) * Math.cos(b)), z = Math.sin(a) * Math.cos(b);
      var long = 100 * Math.sqrt(Math.max(0, 1 - z * z));
      return { open: open, long: long, say: long < 35 ? "end" : open < 12 ? "edge" : open > 80 ? "face" : "between" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [[TRANS, 118, "trans", GREEN], [CIS, 324, "cis", BROWN]].forEach(function (one) {
        out += S.paint(S.molecule(one[0], { turn: v.turn, tilt: v.tilt, cx: one[1], cy: 100, scale: 18.5 }, t.f2)) +
          '<text class="lab" x="' + one[1] + '" y="212" text-anchor="middle" fill="' + one[3] + '" style="font-size:15px;font-style:italic;fill:color-mix(in srgb, ' + one[3] + ' 78%, var(--ink, #1a1a1a))">' + one[2] + "</text>";
      });
      return out;
    },
  };
})());
