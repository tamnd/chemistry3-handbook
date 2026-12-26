/* O2, chapter 9: the ring of eight as a tub, with its p orbitals, and a flat ring to compare. See figure.yaml. */
chbFigure("bent-ring-of-eight", (function () {
  var S = chbSpace, W = 460, H = 300, BLUE = "#1D4ED8", ORANGE = "#B45309", ANGLE = 126.1, DOUBLE = 1.34, SINGLE = 1.47, LONG = 0.36, WIDE = 0.2, AWAY = 0.52;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  // The outline of a long round body with the middle p and the direction d in space (half lengths long and wide), seen from far away.
  function egg(p, d, long, wide, o, f2) {
    var q = S.place(p, o, true), e = S.view(d, o.turn, o.tilt), m = Math.hypot(e[0], e[1]), a = Math.sqrt(long * long * m * m + wide * wide * Math.max(0, 1 - m * m));
    return { z: q.z, svg: 'cx="0" cy="0" rx="' + f2(o.scale * wide) + '" ry="' + f2(o.scale * a) + '" transform="translate(' + f2(q.x) + " " + f2(q.y) + ") rotate(" +
      f2(m > 1e-9 ? Math.atan2(e[0], e[1]) * 180 / Math.PI : 0) + ')"' };
  }
  // The places of the eight atoms and the directions of their p orbitals. The double bonds join the atoms 0 and 1, 2 and 3, and so on.
  function tub() {
    var b = DOUBLE / 2, k = -Math.cos(ANGLE * Math.PI / 180) * SINGLE, h = Math.sqrt((SINGLE * SINGLE - 2 * k * k) / 4), n = Math.hypot(2 * h, k), out = [], q;
    for (q = 0; q < 4; q++) [-1, 1].forEach(function (s) {
      var w = Math.PI / 2 * q, up = q % 2 ? -1 : 1, x = b + k, z = s * b;
      out.push({ p: [x * Math.cos(w) - z * Math.sin(w), up * h, x * Math.sin(w) + z * Math.cos(w)], d: [-up * 2 * h / n * Math.cos(w), k / n, -up * 2 * h / n * Math.sin(w)] });
    });
    return out;
  }
  function flat() {
    var r = 1.4 / (2 * Math.sin(Math.PI / 8)), out = [], k, a;
    for (k = 0; k < 8; k++) { a = Math.PI / 4 * (k + 0.5); out.push({ p: [r * Math.cos(a), 0, r * Math.sin(a)], d: [0, 1, 0] }); }
    return out;
  }
  function cosine(a, b) { return a.d.reduce(function (s, x, i) { return s + x * b.d[i]; }, 0); }

  function ring(atoms, o, double, f2) {
    var out = [];
    function piece(p, q, s) {
      var a = S.place(p, o, true), b = S.place(q, o, true), n = Math.hypot(b.x - a.x, b.y - a.y) || 1, x = -s * (b.y - a.y) / n, y = s * (b.x - a.x) / n;
      out.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" style="stroke-width:2.6;stroke-linecap:round" x1="' + f2(a.x + x) + '" y1="' + f2(a.y + y) + '" x2="' + f2(b.x + x) + '" y2="' + f2(b.y + y) + '"/>' });
    }
    atoms.forEach(function (a, k) {
      var q = atoms[(k + 1) % 8], c;
      (double && k % 2 === 0 ? [-2.6, 2.6] : [0]).forEach(function (s) { piece(a.p, q.p, s); });
      [[1, BLUE], [-1, ORANGE]].forEach(function (e) {
        var g = egg(a.p.map(function (x, i) { return x + e[0] * AWAY * a.d[i]; }), a.d, LONG, WIDE, o, f2);
        out.push({ z: g.z, svg: "<ellipse " + g.svg + ' stroke-width="1.2" fill-opacity="0.9" fill="' + e[1] + '" stroke="' + e[1] + '" style="fill:color-mix(in srgb, ' + e[1] + " 45%, var(--paper, #fff));stroke:color-mix(in srgb, " + e[1] + ' 78%, var(--ink, #1a1a1a))"/>' });
      });
      c = S.place(a.p, o, true);
      out.push({ z: c.z + 0.01, svg: '<circle class="atom" fill="' + S.COLOURS.C[0] + '" cx="' + f2(c.x) + '" cy="' + f2(c.y) + '" r="' + f2(0.12 * o.scale) + '"/>' });
    });
    return S.paint(out);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var r = Math.round(v.show), a = r === 2 ? flat() : tub(), c = cosine(a[1], a[2]);
      return { angle: Math.acos(Math.min(1, c)) * 180 / Math.PI, share: c, say: ["tub", "flat", "both"][r - 1] };
    },
    draw: function (v, m, t) {
      var r = Math.round(v.show), vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function one(cx, scale, real) {
        out.push(ring(real ? tub() : flat(), { turn: v.turn, tilt: v.tilt, cx: cx, cy: 138, scale: scale }, real, t.f2));
        out.push('<text class="lab" text-anchor="middle" x="' + cx + '" y="284">' + (real ? (vi ? "vòng có thật" : "the real ring") : (vi ? "vòng phẳng, tưởng tượng" : "a flat ring, imagined")) + "</text>");
      }
      if (r === 3) { one(118, 40, true); one(342, 40, false); } else one(W / 2, 50, r === 1);
      return out.join("");
    },
  };
})());
