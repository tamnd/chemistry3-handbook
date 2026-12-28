/* I3, chapter 7: hydrogen comes to IrI(CO)(PPh3)2. Typical distances in angstroms; the way between the first and the last picture is drawn and was
   not computed. The same rule as coming() in figs/I3/i3-07-hydrogen.py. See figure.yaml. */
chbFigure("h2-comes-in", (function () {
  var S = chbSpace, W = 440, H = 330, METAL = ["#CBD2DA", "#1F2328"], R = 0.55;

  function places(way) {
    var w = way / 100, half = 0.37 + 0.77 * w * w * w, high = 1.14 + 1.86 * (1 - w) * (1 - w), a = w * Math.PI / 4, c = Math.cos(a), s = Math.sin(a);
    return { half: half, high: high, atoms: [["C", -1.85 * c, -1.85 * s, 0], ["O", -2.99 * c, -2.99 * s, 0], ["I", 2.7 * c, -2.7 * s, 0], ["P", 0, 0, 2.32], ["P", 0, 0, -2.32],
      ["H", -half, high, 0], ["H", half, high, 0]] };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn" },
    model: function (v) {
      var p = places(v.way);
      return { hh: 200 * p.half, mh: 100 * Math.hypot(p.half, p.high), say: v.way <= 30 ? "far" : v.way < 75 ? "triangle" : "arrived" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: 12, cx: W / 2, cy: 190, scale: 38 }, p = places(v.way), out;
      out = S.molecule({ atoms: p.atoms, bonds: v.way < 60 ? [[0, 1, 2], [5, 6, 1]] : [[0, 1, 2]] }, o, t.f2);
      function stick(k, hue) {
        var q = p.atoms[k].slice(1), d = Math.hypot(q[0], q[1], q[2]);
        var e = [R / d, 1 - (k > 4 ? 0.25 : 0.36) / d].map(function (s) { return S.place([s * q[0], s * q[1], s * q[2]], o); });
        out.push({ z: S.place(q, o).z / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) + '"' +
          (hue ? ' style="stroke:' + hue + '"' : "") + "/>" });
      }
      [0, 2, 3, 4].forEach(function (k) { stick(k, ""); });
      if (v.way > 35) { stick(5, "#1D4ED8"); stick(6, "#1D4ED8"); }
      var r = R * o.scale;
      out.push({ z: 0, svg: '<circle class="atom" cx="' + o.cx + '" cy="' + o.cy + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + o.cx + '" y="' +
        t.f2(o.cy + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="' + METAL[1] + '" text-anchor="middle">Ir</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
