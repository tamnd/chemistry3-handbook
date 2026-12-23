/* S14, chapter 8: the upper half of a metal and of a salt moves by one place, a tenth at a time. A ring marks one particle,
   and the two readings are its distances to the nearest charge of the other sign and to the nearest ion or core of its own
   sign in the layer below. The numbers are in figure.yaml. The still twin is figs/S14/s14-08-pool-and-salt.py. */
chbFigure("slide-a-layer", (function () {
  var W = 420, H = 250, D = 44, N = 6, X0 = 78, Y0 = 200, PLUS = "#BE123C", MINUS = "#1D4ED8", PULL = "#0F766E", PUSH = "#B45309", RING = "#F59E0B";
  /* the electrons of the pool: one for each core, at a place [x, y] from its core, in steps from core to core */
  var POOL = [[0.52, 0.3], [0.42, -0.36], [0.5, 0.12], [0.56, -0.24], [0.4, 0.4], [0.5, -0.05]];
  function soft(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function plusAt(i, j) { return (i + j) % 2 === 0; }
  function cloud(i, j) { var e = POOL[(j + 2 * i) % 6]; return [j + e[0], i + e[1]]; }
  function ball(x, y, r, colour, plus, f2) {
    var s = 0.45 * r;
    return '<circle cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + r + '" fill="' + colour + '" stroke="#fff"/><path d="M' + f2(x - s) + " " + f2(y) + "h" + f2(2 * s) +
      (plus ? "M" + f2(x) + " " + f2(y - s) + "v" + f2(2 * s) : "") + '" stroke="#fff" stroke-width="' + (r > 9 ? 2.4 : 1.6) + '"/>';
  }
  function arrow(a, b, w, colour) {                                  /* from a to b, with a head at b */
    var x = b[0] - a[0], y = b[1] - a[1], l = Math.hypot(x, y), u = x / l, v = y / l, h = 7, p = function (s, t) { return (b[0] - s * u - t * v).toFixed(1) + " " + (b[1] - s * v + t * u).toFixed(1); };
    var shaft = "M" + a[0].toFixed(1) + " " + a[1].toFixed(1) + "L" + p(h, 0), head = "M" + p(0, 0) + "L" + p(h + 2, 5) + "L" + p(h + 2, -5) + "Z";
    return '<path d="' + shaft + head + '" fill="none" stroke="#fff" stroke-width="' + (w + 3) + '" stroke-linejoin="round"/>' +
      '<path d="' + shaft + '" fill="none" stroke-width="' + w + '" ' + soft("stroke", colour) + '/><path d="' + head + '" ' + soft("fill", colour) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.push / 100, other = 99, same = 99, i, j;
      for (j = 0; j < N; j++) {
        var d = Math.hypot(j - 2 - s, 1);                            /* the marked particle is number 2 of row 2, and row 1 is below it */
        if (v.solid === 2 && plusAt(1, j) !== plusAt(2, 2)) other = Math.min(other, d); else same = Math.min(same, d);
      }
      if (v.solid === 1) {
        for (i = 0; i < 4; i++) for (j = 0; j < N; j++) {
          var e = cloud(i, j);
          other = Math.min(other, Math.hypot(e[0] + (i > 1 ? s : 0) - 2 - s, e[1] - 2));
        }
      }
      return { other: other, same: same, say: (v.solid === 1 ? "metal" : "salt") + (v.push === 0 ? "-start" : v.push === 100 ? "-end" : "-way") };
    },
    draw: function (v, m, t) {
      var s = v.push / 100, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], f2 = t.f2, vi = t.lang === "vi", metal = v.solid === 1;
      function at(i, j) { return [X0 + D * (j + (i > 1 ? s : 0)), Y0 - D * i]; }
      if (metal) [0, 2].forEach(function (i) {
        out.push('<rect x="' + f2(X0 - 24 + (i ? D * s : 0)) + '" y="' + (Y0 - D * (i + 1) - 22) + '" width="' + (D * (N - 1) + 58) + '" height="' + 2 * D + '" fill="#0D9488" fill-opacity="0.16"/>');
      });
      for (var i = 0; i < 4; i++) for (var j = 0; j < N; j++) {
        var p = at(i, j), plus = metal || plusAt(i, j);
        out.push(ball(p[0], p[1], metal ? 13 : plus ? 14 : 20, plus ? PLUS : MINUS, plus, f2));
        if (metal) {
          var e = cloud(i, j);
          out.push(ball(X0 + D * (e[0] + (i > 1 ? s : 0)), Y0 - D * e[1], 5.5, MINUS, false, f2));
        }
      }
      var q = at(2, 2), r = metal ? 17 : 18;
      out.push('<circle cx="' + f2(q[0]) + '" cy="' + f2(q[1]) + '" r="' + r + '" fill="none" stroke="' + RING + '" stroke-width="3.4"/>');
      if (!metal) {                                                  /* the pull or the push of the two nearest ions below, stronger when they are near */
        [2, 3].forEach(function (j) {
          var a = at(1, j), d = Math.hypot(j - 2 - s, 1), pull = plusAt(1, j) !== plusAt(2, 2), u = [(a[0] - q[0]) / (D * d), (a[1] - q[1]) / (D * d)], long = 34 / (d * d);
          var g = pull ? 1 : -1;
          out.push(arrow([q[0] + 20 * u[0] * g, q[1] + 20 * u[1] * g], [q[0] + (20 + long) * u[0] * g, q[1] + (20 + long) * u[1] * g], 3.2, pull ? PULL : PUSH));
        });
      }
      out.push('<text class="lab" x="14" y="24">' + (metal ? (vi ? "Kim loại: lõi trong bể electron" : "Metal: cores in a pool") : (vi ? "Muối: ion dương và ion âm" : "Salt: plus and minus ions")) + "</text>");
      return out.join("");
    },
  };
})());
