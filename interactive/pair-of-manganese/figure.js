/* I3, chapter 2: Mn2(CO)10 from a crystal, COD record 2103865, to turn. The two metals are on x, the places are in angstroms. See figure.yaml. */
chbFigure("pair-of-manganese", (function () {
  var S = chbSpace, W = 440, H = 320, METAL = ["#CBD2DA", "#1F2328"], R = 0.5;
  var METALS = [[1.451, 0, 0], [-1.451, 0, 0]];
  var ATOMS = [["C", 3.269, 0.105, 0.092], ["C", 1.233, -0.08, 1.844], ["C", 1.468, -1.853, -0.099], ["C", 1.339, 0.008, -1.857], ["C", 1.269, 1.86, 0.016],
    ["O", 4.406, 0.181, 0.171], ["O", 1.118, -0.131, 2.978], ["O", 1.531, -2.988, -0.218], ["O", 1.269, -0.026, -2.995], ["O", 1.174, 2.993, 0],
    ["C", -3.269, 0.005, -0.14], ["C", -1.233, -1.404, -1.199], ["C", -1.468, -1.191, 1.423], ["C", -1.339, 1.364, 1.26], ["C", -1.269, 1.256, -1.371],
    ["O", -4.406, -0.002, -0.25], ["O", -1.118, -2.268, -1.935], ["O", -1.53, -1.878, 2.334], ["O", -1.269, 2.173, 2.061], ["O", -1.173, 2.041, -2.189]];
  var BONDS = [];                                               // from each carbon atom to its oxygen atom
  [0, 10].forEach(function (s) { for (var k = 0; k < 5; k += 1) BONDS.push([s + k, s + k + 5, 1]); });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.acos(Math.min(1, Math.abs(S.view([1, 0, 0], v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { angle: a, say: a <= 20 ? "end" : a >= 75 ? "side" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 32 }, out = S.molecule({ atoms: ATOMS, bonds: BONDS }, o, t.f2);
      function stick(p, q, ra, rb, wide) {
        var d = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        var e = [ra / d, 1 - rb / d].map(function (s) { return S.place([0, 1, 2].map(function (k) { return p[k] + s * (q[k] - p[k]); }), o); });
        out.push({ z: (S.place(p, o).z + S.place(q, o).z) / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' +
          t.f2(e[1].y) + '"' + (wide ? ' style="stroke:#BE123C"' : "") + "/>" });
      }
      stick(METALS[0], METALS[1], R, R, true);
      METALS.forEach(function (p, i) {
        var a = S.place(p, o), r = R * o.scale * a.f;
        for (var k = 0; k < 5; k += 1) stick(p, ATOMS[10 * i + k].slice(1), R, 0.36, false);
        out.push({ z: a.z, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + t.f2(a.x) +
          '" y="' + t.f2(a.y + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="' + METAL[1] + '" text-anchor="middle">Mn</text>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
