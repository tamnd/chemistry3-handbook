/* I3, chapter 7: iodomethane comes to [Rh(CO)2I2]- from above, methyl turns over, iodide goes round to the other side. Typical distances in angstroms;
   the way is drawn as the model foretells it and was not computed. See figure.yaml. */
chbFigure("iodomethane-from-behind", (function () {
  var S = chbSpace, W = 440, H = 365, METAL = ["#CBD2DA", "#1F2328"], R = 0.55;

  function places(way) {
    var u = Math.min(1, way / 60), v = Math.max(0, (way - 60) / 40), high = 3.3 - 1.2 * u, d = 0.36 * (2 * u * u * (3 - 2 * u) - 1), r = Math.sqrt(1.1905 - d * d);
    var far = 5.44 + 0.06 * u - 2.8 * v * v, a = Math.PI * (0.5 - v), atoms, k, b;
    atoms = [["C", -1.85, 0, 0], ["O", -2.99, 0, 0], ["C", 0, 0, -1.85], ["O", 0, 0, -2.99], ["I", 2.7, 0, 0], ["I", 0, 0, 2.7], ["C", 0, high, 0]];
    for (k = 0; k < 3; k += 1) { b = 2 * Math.PI * k / 3 + 0.5; atoms.push(["H", r * Math.cos(b), high + d, r * Math.sin(b)]); }
    atoms.push(["I", far * Math.cos(a), far * Math.sin(a), 0]);
    return { atoms: atoms, high: high, apart: Math.hypot(far * Math.cos(a), far * Math.sin(a) - high) };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn" },
    model: function (v) {
      var p = places(v.way);
      return { mc: 100 * p.high, ci: 100 * p.apart, say: v.way < 15 ? "far" : v.way < 60 ? "line" : v.way < 100 ? "free" : "arrived" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: 10, cx: W / 2, cy: 222, scale: 33 }, p = places(v.way), out, r = R * o.scale;
      out = S.molecule({ atoms: p.atoms, bonds: [[0, 1, 2], [2, 3, 2], [6, 7, 1], [6, 8, 1], [6, 9, 1]].concat(v.way < 40 ? [[6, 10, 1]] : []) }, o, t.f2);
      function stick(k, hue) {
        var q = p.atoms[k].slice(1), d = Math.hypot(q[0], q[1], q[2]);
        var e = [R / d, 1 - 0.36 / d].map(function (s) { return S.place([s * q[0], s * q[1], s * q[2]], o); });
        out.push({ z: S.place(q, o).z / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) + '"' +
          (hue ? ' style="stroke:' + hue + '"' : "") + "/>" });
      }
      [0, 2, 4, 5].forEach(function (k) { stick(k, ""); });
      if (v.way > 30) { stick(6, "#1D4ED8"); }
      if (v.way > 95) { stick(10, "#1D4ED8"); }
      out.push({ z: 0, svg: '<circle class="atom" cx="' + o.cx + '" cy="' + o.cy + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + o.cx + '" y="' +
        t.f2(o.cy + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="' + METAL[1] + '" text-anchor="middle">Rh</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
