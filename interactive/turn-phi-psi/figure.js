/* B1, chapter 4: an alanine between two flat links. The atoms are placed from ideal lengths and angles, as in figs/B1/_b1_04.py, and each pair of atoms with
   four or more bonds between them is compared with the limits of refs/ramachandran1963.yaml. See figure.yaml. */
chbFigure("turn-phi-psi", (function () {
  var S = chbSpace, W = 440, H = 345;
  var ELEMENT = "C C O N H C H C C O N H C".split(" ");       // A0 C0 O0 N HN A HA B C O N2 H2 A2
  var BONDS = [[3, 5, 1], [5, 8, 1], [1, 3, 1], [0, 1, 1], [2, 1, 2], [4, 3, 1], [9, 8, 2], [10, 8, 1], [12, 10, 1], [11, 10, 1], [7, 5, 1], [6, 5, 1]];
  var FAR = [[0, 12], [0, 7], [0, 8], [0, 11], [0, 6], [0, 10], [0, 9], [12, 7], [12, 1], [12, 6], [12, 4], [12, 3], [12, 2], [7, 11], [7, 2], [8, 2],
    [1, 11], [1, 10], [1, 9], [11, 6], [11, 4], [11, 3], [11, 2], [6, 2], [4, 10], [4, 9], [10, 2], [9, 2]];
  // the smallest distances in Å: usual, outer
  var LIMIT = { CC: [3.2, 3.0], CO: [2.8, 2.7], CN: [2.9, 2.8], CH: [2.4, 2.2], OO: [2.8, 2.7], NO: [2.7, 2.6], HO: [2.4, 2.2], NN: [2.7, 2.6], HN:
    [2.4, 2.2], HH: [2.0, 1.9] };

  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { var n = Math.hypot(a[0], a[1], a[2]); return [a[0] / n, a[1] / n, a[2] / n]; }
  function sum() {                                         // sum(k, a, l, b, ...) is k a + l b + ...
    var out = [0, 0, 0], i, j;
    for (i = 0; i < arguments.length; i += 2) for (j = 0; j < 3; j++) out[j] += arguments[i] * arguments[i + 1][j];
    return out;
  }
  function place(a, b, c, r, angle, twist) {               // the atom at r from c, with the angle at c and the twist about b-c
    var t = angle * Math.PI / 180, w = twist * Math.PI / 180, u = unit(sub(c, b)), n = unit(cross(sub(b, a), u));
    return sum(1, c, -r * Math.cos(t), u, r * Math.sin(t) * Math.cos(w), cross(n, u), r * Math.sin(t) * Math.sin(w), n);
  }
  function atoms(phi, psi) {
    var t = 110 * Math.PI / 180, h = 54.75 * Math.PI / 180, n = [0, 0, 0], a = [1.4734, 0, 0];
    var c = sum(1, a, 1.5216, [-Math.cos(t), Math.sin(t), 0]);
    var c0 = place(c, a, n, 1.3192, 121.4, phi), n2 = place(n, a, c, 1.3192, 116.8, psi);
    var p = unit(sub(n, a)), q = unit(sub(c, a)), b = sum(-1, unit(sum(1, p, 1, q))), s = unit(cross(p, q));
    return [place(a, n, c0, 1.5216, 116.8, 180), c0, place(a, n, c0, 1.245, 123.5, 0), n, place(c, a, n, 1.01, 119.3, phi + 180), a,
      sum(1, a, 1.09 * Math.cos(h), b, -1.09 * Math.sin(h), s), sum(1, a, 1.53 * Math.cos(h), b, 1.53 * Math.sin(h), s), c,
      place(n, a, c, 1.245, 119.7, psi + 180), n2, place(a, c, n2, 1.01, 119.3, 0), place(a, c, n2, 1.4734, 121.4, 180)];
  }
  function close(x, which) {
    return FAR.filter(function (f) {
      return Math.hypot.apply(null, sub(x[f[0]], x[f[1]])) < LIMIT[[ELEMENT[f[0]], ELEMENT[f[1]]].sort().join("")][which] - 1e-9;
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var x = atoms(v.phi, v.psi), usual = close(x, 0).length, outer = close(x, 1).length;
      return { usual: usual, outer: outer, say: outer ? "bump" : usual ? "tight" : "fits" };
    },
    draw: function (v, m, t) {
      var x = atoms(v.phi, v.psi), mid = x[5], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 6, scale: 40 };
      x = x.map(function (p) { return sub(p, mid); });
      var parts = S.molecule({ atoms: x.map(function (p, i) { return [ELEMENT[i]].concat(p); }), bonds: BONDS }, o, t.f2);
      var outer = close(x, 1).map(String);
      close(x, 0).forEach(function (f) {
        var p = S.place(x[f[0]], o), q = S.place(x[f[1]], o), hard = outer.indexOf(String(f)) >= 0;
        parts.push({ z: 50, svg: '<line stroke="' + (hard ? "#DC2626" : "#D97706") + '" stroke-width="' + (hard ? 4 : 2) + '" stroke-linecap="round" x1="' +
          t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        '<text class="lab" x="12" y="22">φ = ' + String(v.phi).replace("-", "−") + "°, ψ = " + String(v.psi).replace("-", "−") + "°</text>";
    }
  };
})());
