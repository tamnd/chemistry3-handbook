/* F4, chapter 6: methylcyclohexane as an ideal chair, to turn, in its two chairs. The corners are those of `chair` in
   figs/F4/_f4_06.py: bonds of 1.53 angstroms, C-H of 1.09 angstroms, all angles 109.47 degrees. In space y is the way up. */
chbFigure("chair-model", (function () {
  var S = chbSpace, W = 440, H = 240, B = 1.53, CH = 1.09, R = Math.sqrt(8 / 9), UP = "#B45309", OUT = "#0284C7";

  /* the six corners of chair 1 or 2, with the ends of the upright and the outward unit vector */
  function ring(which) {
    var out = [], k, a, s, u;
    for (k = 0; k < 6; k++) {
      a = (60 - 60 * k) * Math.PI / 180;
      s = (k + which) % 2 === 1 ? 1 : -1;                            /* chair 1: the corners 1, 3, 5 of the text are high */
      u = [Math.cos(a), 0, -Math.sin(a)];
      out.push({ at: [B * R * u[0], B * s / 6, B * R * u[2]], s: s, up: [0, s, 0], out: [R * u[0], -s / 3, R * u[2]] });
    }
    return out;
  }
  function along(c, d, len) { return [0, 1, 2].map(function (i) { return c.at[i] + len * d[i]; }); }
  /* the end of the line that goes up at a corner: the upright one at a high corner, the outward one at a low corner */
  function upper(c, len) { return along(c, c.s > 0 ? c.up : c.out, len); }
  function apart(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var r = ring(v.chair), c = upper(r[0], B);
      return { near: apart(c, upper(r[2], CH)), high: c[1] - r[0].at[1], say: v.tilt >= 70 ? "above" : v.chair === 1 ? "upright" : "outward" };
    },
    draw: function (v, m, t) {
      /* the second chair starts from the other side, as in the still picture, so that no corner hides another */
      var o = { turn: v.turn + (v.chair === 2 ? 30 : 0), tilt: v.tilt, cx: 168, cy: 119, scale: 35 }, r = ring(v.chair), all = [], vi = t.lang === "vi";
      function ln(p, q, color, w, r1, r2) {                          /* from the edge of one ball to the edge of the other */
        var len = apart(p, q), cut = function (s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); };
        var a = cut(r1 / o.scale / len), b = cut(1 - r2 / o.scale / len);
        all.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + color + '" stroke-width="' + w + '" stroke-linecap="round"/>' });
      }
      function ball(p, rad, fill, ink, words, size) {
        var a = S.place(p, o);
        all.push({ z: a.z + 0.05, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(rad * a.f) + '" fill="' + fill + '"/><text x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 0.36 * size) + '" text-anchor="middle" font-size="' + size + '" fill="' + ink + '">' + words + "</text>" });
      }
      r.forEach(function (c, k) {
        ln(c.at, r[(k + 1) % 6].at, "currentColor", 3, 9, 9);
        ball(c.at, 9, "#B9BEC6", "#1F2328", k + 1, 11);
        [[c.up, UP, 1], [c.out, OUT, -1]].forEach(function (d) {
          var methyl = k === 0 && d[2] * c.s > 0, p = along(c, d[0], methyl ? B : CH);
          ln(c.at, p, d[1], 2.6, 9, methyl ? 15 : 8);
          if (methyl) ball(p, 15, "#3A3D42", "#FFFFFF", "CH₃", 11);
          else ball(p, 8, "#FFFFFF", d[1], "H", 10);
        });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[UP, vi ? "đứng (axial)" : "upright (axial)"], [OUT, vi ? "hướng ra (equatorial)" : "outward (equatorial)"]].forEach(function (p, i) {
        out += '<line x1="318" x2="334" y1="' + (24 + 20 * i) + '" y2="' + (24 + 20 * i) + '" stroke="' + p[0] + '" stroke-width="3"/><text class="num" x="340" y="' + (27.5 + 20 * i) + '">' + p[1] + "</text>";
      });
      return out;
    },
  };
})());
