/* P1, chapter 6: 100 simulated dots on a sheet with rings, and the two graphs that come from them; see figure.yaml. The dots
   are those of figs/P1/_p1_06_lab.py. The still picture is figs/P1/p1-06-darts-turn.py. */
chbFigure("darts-turn", (function () {
  var W = 420, H = 190, DOT = "#1D4ED8", DENS = "#0F6868", CX = 74, CY = 96, K = 8, FLOOR = 150, TOP = 34;
  var DOTS = (function () {
    var x = 21, u = [], i, out = [];
    for (i = 0; i < 220; i++) { x = x * 16807 % 2147483647; u.push(x / 2147483647); }
    for (i = 20; i < 220; i += 2) out.push([2.5 * Math.sqrt(-2 * Math.log(u[i])), 2 * Math.PI * u[i + 1]]);
    return out;
  })();

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function rings(w) {
    var n = [], k;
    for (k = 0; k * w < 8; k++) n.push(0);
    DOTS.forEach(function (d) { n[Math.floor(d[0] / w)]++; });
    return n;
  }
  function room(k, w) { return Math.PI * w * w * (2 * k + 1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = rings(v.w), top = Math.max.apply(null, n), at = n.indexOf(top);
      return { most: top, place: (at + 0.5) * v.w, dense: n[0] / room(0, v.w), say: v.w < 1 ? "narrow" : at === 0 ? "wide" : "fair" };
    },
    draw: function (v, m, t) {
      var out = [], n = rings(v.w), vi = t.lang === "vi", k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 1; k * v.w <= 8.01; k++) {
        out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + t.f2(K * k * v.w) + '" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="0.7"/>');
      }
      DOTS.forEach(function (d) {
        out.push('<circle cx="' + t.f2(CX + K * d[0] * Math.cos(d[1])) + '" cy="' + t.f2(CY - K * d[0] * Math.sin(d[1])) + '" r="1.5" ' + ink("fill", DOT) + "/>");
      });
      function bars(x0, wide, hex, value, most, ticks, words) {
        var sx = wide / 8.5, sy = (FLOOR - TOP) / most, i, y;
        ticks.forEach(function (q) {
          y = FLOOR - sy * q;
          out.push('<line class="grid" x1="' + x0 + '" y1="' + t.f2(y) + '" x2="' + (x0 + wide) + '" y2="' + t.f2(y) + '"/>' + text("num", x0 - 5, t.f2(y + 3.5), q, "end"));
        });
        for (i = 0; i < n.length; i++) {
          y = sy * value(i);
          if (y > 0) {
            out.push('<rect x="' + t.f2(x0 + sx * i * v.w) + '" y="' + t.f2(FLOOR - y) + '" width="' + t.f2(Math.min(sx * v.w, wide - sx * i * v.w)) + '" height="' + t.f2(y) +
              '" fill="' + hex + '" fill-opacity="0.35" ' + ink("stroke", hex) + ' stroke-width="1"/>');
          }
        }
        out.push('<line class="axis" x1="' + x0 + '" y1="' + FLOOR + '" x2="' + (x0 + wide) + '" y2="' + FLOOR + '"/>');
        [0, 2, 4, 6, 8].forEach(function (r) { out.push(text("num", t.f2(x0 + sx * r), FLOOR + 14, r)); });
        out.push(text("lab", x0 + wide / 2, 20, words));
        out.push(text("lab", x0 + wide / 2, FLOOR + 31, vi ? "cách tâm, cm" : "from the centre, cm"));
      }
      bars(172, 104, DOT, function (i) { return n[i]; }, 48, [0, 20, 40], vi ? "chấm trong vành" : "dots in the ring");
      bars(306, 104, DENS, function (i) { return n[i] / room(i, v.w); }, 6.8, [0, 2, 4, 6], vi ? "chấm trên mỗi cm²" : "dots for each cm²");
      return out.join("");
    },
  };
})());
