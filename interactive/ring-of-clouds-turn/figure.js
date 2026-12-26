/* O2, chapter 9: the six p orbitals of benzene and the cloud that they make together, to turn. See figure.yaml. */
chbFigure("ring-of-clouds-turn", (function () {
  var S = chbSpace, W = 460, H = 300, SCALE = 50, BLUE = "#1D4ED8", ORANGE = "#B45309", R = 1.397, OUTER = 2.481, HIGH = 0.64, WIDE = 0.27;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function at(r, h, degrees) { var a = Math.PI / 180 * degrees; return [r * Math.cos(a), h, r * Math.sin(a)]; }
  // The outline of a long round body with the middle p and the direction d in space (half lengths long and wide), seen from far away.
  function egg(p, d, long, wide, o, f2) {
    var q = S.place(p, o, true), e = S.view(d, o.turn, o.tilt), m = Math.hypot(e[0], e[1]), a = Math.sqrt(long * long * m * m + wide * wide * Math.max(0, 1 - m * m));
    return { z: q.z, svg: 'cx="0" cy="0" rx="' + f2(o.scale * wide) + '" ry="' + f2(o.scale * a) + '" transform="translate(' + f2(q.x) + " " + f2(q.y) + ") rotate(" +
      f2(m > 1e-9 ? Math.atan2(e[0], e[1]) * 180 / Math.PI : 0) + ')"' };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.abs(v.tilt);
      return { angle: a, say: a > 70 ? "face" : a < 6 ? "edge" : v.grow < 0.05 ? "six" : v.grow < 0.95 ? "half" : "one" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, ring = [], k, layers;
      function cloud(side, hex) {                                          // first all outlines and then all areas, so that the bodies melt into one
        var eggs = [], k, j, n = v.grow < 0.05 ? 0 : 6;
        for (k = 0; k < 6; k++)
          for (j = -n; j <= n; j++) eggs.push(egg(at(R, side * HIGH, 60 * k + 5 * j * v.grow), [0, 1, 0], 0.52 - 0.2 * v.grow, WIDE, o, t.f2));
        eggs.sort(function (a, b) { return a.z - b.z; });
        return '<g opacity="0.8">' + eggs.map(function (e) { return "<ellipse " + e.svg + ' fill="none" stroke-width="2.6" ' + ink("stroke", hex) + "/>"; }).join("") +
          eggs.map(function (e) { return "<ellipse " + e.svg + ' stroke="none" fill="' + hex + '" style="fill:color-mix(in srgb, ' + hex + ' 40%, var(--paper, #fff))"/>'; }).join("") + "</g>";
      }
      function stick(p, q, w) {
        var a = S.place(p, o, true), b = S.place(q, o, true);
        ring.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" style="stroke-width:' + w + ';stroke-linecap:round" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '"/>' });
      }
      function ball(p, r, c, letter) {
        var q = S.place(p, o, true), z = SCALE * r;
        ring.push({ z: q.z + 0.01, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(z) + '" fill="' + c[0] + '"/><text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.4 * z) +
          '" font-size="' + t.f2(1.1 * z) + '" fill="' + c[1] + '" text-anchor="middle">' + letter + "</text>" });
      }
      for (k = 0; k < 6; k++) {
        stick(at(R, 0, 60 * k), at(R, 0, 60 * k + 60), 5);
        stick(at(R, 0, 60 * k), at(OUTER, 0, 60 * k), 3);
        ball(at(R, 0, 60 * k), 0.2, S.COLOURS.C, "C");
        ball(at(OUTER, 0, 60 * k), 0.17, S.COLOURS.H, "H");
      }
      layers = [cloud(-1, ORANGE), S.paint(ring), cloud(1, BLUE)];
      if (v.tilt < 0) layers.reverse();
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + layers.join("");
    },
  };
})());
