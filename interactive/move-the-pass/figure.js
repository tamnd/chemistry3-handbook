/* O3, chapter 6: the map of an elimination. You lower two edges, and the pass goes to its new place. See figure.yaml. */
chbFigure("move-the-pass", (function () {
  var W = 420, H = 320, X0 = 66, Y1 = 282, SIZE = 254, ROAD = "#6B4E8A", GREY = "#6B7280", LOW = [228, 239, 231], HIGH = [183, 158, 114];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function height(x, y, v) {
    return (150 - v.e) * x * (1 - y) + (150 - v.d) * (1 - x) * y + (-20 - v.d - v.e) * x * y + 80 * (x * (1 - x) + y * (1 - y));
  }
  function slope(x, y, v) {
    var right = 150 - v.e, up = 150 - v.d, end = -20 - v.d - v.e;
    return [right * (1 - y) - up * y + end * y + 80 * (1 - 2 * x), -right * x + up * (1 - x) + end * x + 80 * (1 - 2 * y)];
  }
  function pass(v) { return [23 / 48 - v.d / 240 + v.e / 480, 23 / 48 + v.d / 480 - v.e / 240]; }
  function X(x) { return X0 + SIZE * x; }
  function Y(y) { return Y1 - SIZE * y; }
  // down from the pass, first in the direction s (1 to the alkene, -1 to the start)
  function down(p, s, v) {
    var x = p[0] + 0.01 * s, y = p[1] + 0.01 * s, out = [], i, g, n, goal = s > 0 ? 1 : 0;
    for (i = 0; i < 600; i++) {
      out.push(X(x).toFixed(1) + "," + Y(y).toFixed(1));
      if (Math.abs(x - goal) + Math.abs(y - goal) < 0.015) break;
      g = slope(x, y, v).map(function (q) { return -q; });
      if ((x <= 0 && g[0] < 0) || (x >= 1 && g[0] > 0)) g[0] = 0;
      if ((y <= 0 && g[1] < 0) || (y >= 1 && g[1] > 0)) g[1] = 0;
      n = Math.sqrt(g[0] * g[0] + g[1] * g[1]);
      if (n < 1e-9) break;
      x = Math.min(1, Math.max(0, x + 0.008 * g[0] / n));
      y = Math.min(1, Math.max(0, y + 0.008 * g[1] / n));
    }
    out.push(X(goal) + "," + Y(goal));
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pass(v);
      return { x: 100 * p[0], y: 100 * p[1], high: height(p[0], p[1], v), say: v.d > v.e ? "cation" : v.e > v.d ? "carbanion" : v.d > 0 ? "early" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], N = 64, c = SIZE / N, i, j, from, band, now, k, p = pass(v), old = pass({ d: 0, e: 0 });
      function text(x, y, words, side, more) { return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (side || "middle") + '"' + (more || "") + ">" + words + "</text>"; }
      // bands of 20 kJ/mol, one row of the map after the other
      for (j = 0; j < N; j++) {
        from = 0;
        band = null;
        for (i = 0; i <= N; i++) {
          now = i < N ? Math.floor(height((i + 0.5) / N, (j + 0.5) / N, v) / 20) : null;
          if (i > 0 && now !== band) {
            k = Math.min(1, Math.max(0, (20 * band + 30) / 160));
            out.push('<rect x="' + t.f2(X0 + c * from) + '" y="' + t.f2(Y1 - c * (j + 1)) + '" width="' + t.f2(c * (i - from) + 0.4) + '" height="' + t.f2(c + 0.4) + '" fill="rgb(' +
              LOW.map(function (a, q) { return Math.round(a + k * (HIGH[q] - a)); }).join(",") + ')"/>');
            from = i;
          }
          band = now;
        }
      }
      out.push('<rect x="' + X0 + '" y="' + (Y1 - SIZE) + '" width="' + SIZE + '" height="' + SIZE + '" style="fill:none;stroke-width:1.2;stroke:var(--ink, #1a1a1a)"/>');
      out.push('<polyline points="' + down(p, -1, v).reverse().concat(down(p, 1, v)).join(" ") + '" style="fill:none;stroke-width:3;stroke:' + ROAD + '"/>');
      out.push('<circle r="7" cx="' + t.f2(X(old[0])) + '" cy="' + t.f2(Y(old[1])) + '" style="fill:none;stroke-width:1.6;stroke-dasharray:3 2;stroke:#374151"/>');
      out.push('<circle r="7" cx="' + t.f2(X(p[0])) + '" cy="' + t.f2(Y(p[1])) + '" style="fill:#FFFFFF;stroke-width:3;stroke:' + ROAD + '"/>');
      out.push(text(X0, Y1 + 18, vi ? "đầu" : "start"), text(X0 + SIZE, Y1 + 18, "carbanion"), text(X0, 20, "cation"), text(X0 + SIZE, 20, "alkene"));
      out.push(text(X0 + SIZE / 2, Y1 + 18, vi ? "C-H đứt →" : "C-H breaks →"), text(24, Y1 - SIZE / 2, vi ? "C-X đứt →" : "C-X breaks →", "middle", ' transform="rotate(-90 24 ' + (Y1 - SIZE / 2) + ')"'));
      out.push('<circle r="6" cx="342" cy="150" style="fill:none;stroke-width:1.6;stroke-dasharray:3 2;' + ink("stroke", GREY) + '"/>', text(354, 154, vi ? "chỗ cũ" : "old place", "start"));
      return out.join("");
    }
  };
})());
