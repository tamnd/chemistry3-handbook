/* I3, chapter 3: Fe2(CO)9 from a crystal, COD record 1010480, to turn. The two metals are on x, the places are in angstroms. See figure.yaml. */
chbFigure("iron-with-three-bridges", (function () {
  var S = chbSpace, W = 440, H = 320, METAL = ["#CBD2DA", "#1F2328"], R = 0.5;
  var METALS = [[-1.2305, 0, 0], [1.2305, 0, 0]];
  // carbon and oxygen in turn: three bridges, the three ends of the first iron atom, the three ends of the second
  var ATOMS = [["C", 0, -0.818, -1], ["O", 0, -1.589, -2.014], ["C", 0, -0.456, 1.209], ["O", 0, -0.949, 2.384], ["C", 0, 1.275, -0.208], ["O", 0, 2.539, -0.369],
    ["C", -2.237, 1.004, 1.224], ["O", -2.877, 1.618, 1.974], ["C", -2.237, 0.558, -1.481], ["O", -2.877, 0.9, -2.388], ["C", -2.237, -1.562, 0.258], ["O", -2.877, -2.517, 0.414],
    ["C", 2.237, 1.004, 1.224], ["O", 2.876, 1.618, 1.974], ["C", 2.237, 0.558, -1.481], ["O", 2.876, 0.9, -2.388], ["C", 2.237, -1.562, 0.258], ["O", 2.876, -2.517, 0.414]];
  var BONDS = [];                                               // from each carbon atom to its oxygen atom
  for (var b = 0; b < 18; b += 2) BONDS.push([b, b + 1, 1]);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.acos(Math.min(1, Math.abs(S.view([1, 0, 0], v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { angle: a, say: a <= 20 ? "end" : a >= 75 ? "side" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 35 }, out = S.molecule({ atoms: ATOMS, bonds: BONDS }, o, t.f2);
      function stick(p, q, ra, rb, wide) {
        var d = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        var e = [ra / d, 1 - rb / d].map(function (s) { return S.place([0, 1, 2].map(function (k) { return p[k] + s * (q[k] - p[k]); }), o); });
        out.push({ z: (S.place(p, o).z + S.place(q, o).z) / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' +
          t.f2(e[1].y) + '"' + (wide ? ' style="stroke:#BE123C"' : "") + "/>" });
      }
      stick(METALS[0], METALS[1], R, R, false);
      METALS.forEach(function (p, i) {
        var a = S.place(p, o), r = R * o.scale * a.f;
        [0, 2, 4, 6 + 6 * i, 8 + 6 * i, 10 + 6 * i].forEach(function (k) { stick(p, ATOMS[k].slice(1), R, 0.36, k < 6); });
        out.push({ z: a.z, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + t.f2(a.x) +
          '" y="' + t.f2(a.y + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="' + METAL[1] + '" text-anchor="middle">Fe</text>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
