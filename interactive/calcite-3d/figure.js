/* P2, chapter 10: a piece of calcite, layer by layer, to turn. The places are those of figs/P2/p2-10-calcite-3d.py, in
   angstroms: the long axis of the cell goes up, and a layer comes every twelfth of it. */
chbFigure("calcite-3d", (function () {
  var S = chbSpace, W = 440, H = 300, A = 4.9869, C = 17.0335, X = 0.26569, GAP = C / 12, WIDE = 5.6;
  var CENTRES = [[0, 0, 0], [2 / 3, 1 / 3, 1 / 3], [1 / 3, 2 / 3, 2 / 3]];
  var CA = "#A7E0FE", CARBON = "#43474D", OXYGEN = "#C30503", LAYERS = [];

  function place(u, v) { return [A * (u - v / 2), A * v * Math.sqrt(3) / 2]; }
  /* the ions of layer k = 0, 1, 2 ... : even is calcium, odd is carbonate */
  function layer(k) {
    var out = [], i, j;
    CENTRES.forEach(function (c) {
      [0, 0.25, 0.5, 0.75].forEach(function (z, q) {
        var step = Math.round(12 * (z + c[2])) % 12;
        if (step !== k % 12) return;
        for (i = -4; i <= 4; i++) {
          for (j = -4; j <= 4; j++) {
            var p = place(c[0] + i, c[1] + j);
            if (Math.hypot(p[0], p[1]) > WIDE) continue;
            out.push({ at: p, sign: q === 1 ? 1 : q === 3 ? -1 : 0 });
          }
        }
      });
    });
    return out;
  }
  for (var n = 0; n < 7; n++) LAYERS.push(layer(n));

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { ca: Math.ceil(v.n / 2), co: Math.floor(v.n / 2), high: 100 * GAP * (v.n - 1),
        say: v.n === 1 ? "one" : v.tilt >= 60 && v.n >= 4 ? "above" : "flat" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 158, cy: H / 2, scale: 22 }, all = [], vi = t.lang === "vi", k;
      function ball(p, r, fill) {
        var q = S.place(p, o, true);
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(o.scale * q.f * r) + '" fill="' + fill + '" stroke="#1a1a1a" stroke-width="0.8"/>' });
        return q;
      }
      for (k = 0; k < v.n; k++) {
        LAYERS[k].forEach(function (ion) {
          var y = GAP * (k - 3), mid = [ion.at[0], y, -ion.at[1]], c;
          if (!ion.sign) { ball(mid, 0.45, CA); return; }
          c = ball(mid, 0.2, CARBON);
          [[X, 0], [0, X], [-X, -X]].forEach(function (d) {
            var p = place(ion.sign * d[0], ion.sign * d[1]), q = ball([mid[0] + p[0], y, mid[2] - p[1]], 0.33, OXYGEN);
            all.push({ z: (q.z + c.z) / 2 - 0.01, svg: '<line stroke="#1a1a1a" stroke-width="3" x1="' + t.f2(c.x) + '" y1="' + t.f2(c.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
          });
        });
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[CA, "calcium"], [CARBON, "carbon"], [OXYGEN, "oxygen"]].forEach(function (r, i) {
        out += '<circle cx="352" cy="' + (26 + 24 * i) + '" r="7" fill="' + r[0] + '" stroke="#1a1a1a" stroke-width="0.8"/><text class="lab" x="366" y="' + (30 + 24 * i) + '">' + r[1] + "</text>";
      });
      return out + '<text class="tick" x="284" y="' + (H - 12) + '">' + (vi ? "lớp cách lớp 142 pm" : "142 pm from layer to layer") + "</text>";
    },
  };
})());
