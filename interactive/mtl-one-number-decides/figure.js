/* T4, chapter 12: what one chance to grow makes of all chain lengths. */
chbFigure("mtl-one-number-decides", (function () {
  var W = 440, H = 290, L = 40, R = 272, FOOT = 236, TOP = 44, N = 30, X = 296;
  var GROUPS = [[1, 1, "#6B7280"], [2, 4, "#1D4ED8"], [5, 11, "#0F6868"], [12, 20, "#B45309"], [21, 0, "#86198F"]];

  function share(n, a) { return 100 * n * (1 - a) * (1 - a) * Math.pow(a, n - 1); }
  function above(m, a) { return 100 * (1 + m * (1 - a)) * Math.pow(a, m); }
  function group(g, a) { return above(g[0] - 1, a) - (g[1] ? above(g[1], a) : 0); }
  function px(n) { return L + (R - L) * (n - 0.5) / N; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { petrol: group(GROUPS[2], v.a), mean: 1 / (1 - v.a), say: v.a < 0.67 ? "short" : v.a < 0.83 ? "petrol" : v.a < 0.91 ? "between" : "wax" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, big = 0, top, ink, y;
      for (n = 1; n <= N; n++) big = Math.max(big, share(n, v.a));
      top = [4, 8, 12, 20, 40].filter(function (q) { return q >= big; })[0];
      [0, 0.25, 0.5, 0.75, 1].forEach(function (q) {
        y = FOOT - (FOOT - TOP) * q;
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(y) + '" x2="' + R + '" y2="' + t.f2(y) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(y + 4) + '" text-anchor="end">' + top * q + "</text>");
      });
      for (n = 1; n <= N; n++) {
        ink = GROUPS.filter(function (g) { return n >= g[0] && (n <= g[1] || !g[1]); })[0][2];
        y = FOOT - (FOOT - TOP) * share(n, v.a) / top;
        out.push('<rect x="' + t.f2(px(n) - 3) + '" y="' + t.f2(y) + '" width="6" height="' + t.f2(FOOT - y) + '" fill="' + ink + '"/>');
      }
      [1, 5, 11, 20, 30].forEach(function (q) { out.push('<text class="num" x="' + t.f2(px(q)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + q + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 6) + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "% khối lượng" : "percent of the mass") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "số nguyên tử carbon trong mạch" : "carbon atoms in the chain") + "</text>");
      GROUPS.forEach(function (g, i) {
        var q = group(g, v.a), yy = 58 + 40 * i, to = vi ? " đến C" : " to C";
        var name = i === 0 ? "C1" : g[1] ? "C" + g[0] + to + g[1] : vi ? "trên C20" : "above C20";
        out.push('<text class="lab" x="' + X + '" y="' + yy + '" text-anchor="start">' + name + '</text><text class="num" x="' + (W - 12) + '" y="' + yy + '" text-anchor="end">' + Math.round(q) + " %</text>");
        out.push('<rect x="' + X + '" y="' + (yy + 6) + '" width="' + t.f2((W - 12 - X) * q / 100) + '" height="8" fill="' + g[2] + '"/>');
        out.push('<path class="grid" d="M' + X + " " + (yy + 16) + "H" + (W - 12) + '"/>');
      });
      return out.join("");
    },
  };
})());
