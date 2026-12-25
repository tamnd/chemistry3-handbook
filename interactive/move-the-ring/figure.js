/* P6, chapter 11: a tray with 200 beads of 6 mm, a ring of 2 mm around one bead, and the count over chance for 1, 10 or 88 beads;
   see figure.yaml. The places are those of the tray walls-1 of data/P6/counted-liquids: first the 88 beads that are 20 mm or more
   from the walls, the nearest to the middle of them first, then the others. */
chbFigure("move-the-ring", (function () {
  var W = 460, H = 300, K = 2.25, X = 12, Y = 288, INNER = 88, RHO = 200 / 14400, WAY = "#1D4ED8", RED = "#BE123C", RING = "#0F6868";
  var P = [58.92,60.23,57.16,66.03,65.66,52.32,67.71,66.15,48.54,64.85,51.71,51.35,70.82,55.42,56.83,47.38,44.76,56.66,73.83,61.12,65.22,73.96,73.51,
    69.17,62.64,43.48,41.58,61.84,58.06,77.83,69.81,44.91,44.76,73.89,50.39,41.48,80.18,60.9,80.88,54.51,80.48,67.67,35.79,58.5,36.75,67.89,
    68.44,38.44,41.59,43.35,37.57,74.02,79.51,75.2,60.94,87.27,79.69,42.74,51.85,87.34,86.88,64.55,34.8,45.12,46.62,34.44,29.65,61.51,39.82,
    82.63,56.09,30.89,70.54,87.96,86.31,73.04,86.14,46.52,62.77,28.21,44.52,89.31,28.45,47.62,29.2,75.47,71.11,29.06,83.64,37.29,58.04,94.1,50.6,
    27.08,25.88,69.16,92.38,52.98,31.55,81.18,81.97,86.48,23.77,52.88,87.04,82.58,31.53,36.91,93.85,69.53,65.26,95.95,22.55,60.62,95.58,61.6,
    89.92,39.64,35.27,30.03,65.29,22.03,32.44,88.85,58.49,21.02,78.61,26.02,23.24,77.92,50.83,20.97,70.96,99,44.32,22.32,73.73,21.82,96.09,42.45,
    87.14,90.61,40.06,97.23,23.47,37.83,96.87,78.93,77.58,98.43,99.74,72.63,93.45,34.09,29.35,28.58,86.52,26.11,23.61,87.16,95.65,86.15,30.84,
    96.75,25.6,92.9,92.68,93.16,22.62,27.07,94.16,22.61,23.95,20.69,99.49,97.36,13.9,3.9,7.69,20.8,3.03,5.98,37.88,18.49,87.03,5.2,102.92,25.12,
    36.51,9.59,35.14,3.09,29.61,5.59,31.73,19.12,63.66,14.8,8.83,37.4,60.44,4.68,85.62,19.2,86.21,12.66,109.88,21.27,49.65,3.87,16.59,53.74,
    23.31,12.17,29.83,12.94,4.26,32.8,80.26,14.68,65.47,8,4.74,73.08,12.33,44.38,16.07,18.87,16.91,10.29,73.39,8.62,105.39,65.79,110.16,46.51,
    94.82,12.05,70.24,14.05,115.64,82.86,42.48,4.2,114.13,57.24,52.08,10.49,102.49,40.99,110.95,39.79,115.62,104.41,79.02,5.87,19.35,42.28,10.9,
    26.26,4.99,66.27,6.89,14.38,17.06,30.82,115.26,72.22,112.92,33.54,10.33,61.78,16.1,78.15,16.98,62.89,10.63,83.6,3.55,25.61,107.41,82.81,
    49.39,106.99,69.44,108.98,115.99,21.22,93.04,101.2,3.6,95.26,3.24,58.42,9.92,51.67,101.94,17.88,44.19,10.09,116.02,14.06,115.84,66.15,104.61,
    34.78,99.93,8.23,9.02,77.71,4.11,103.92,54.61,103.2,43.18,109.58,75.31,116.39,116.19,49.31,108.57,27.38,107.52,59.94,19.33,48.39,110.16,
    88.86,76.31,105.54,57.19,110.16,59.77,116.36,103.24,109.99,91.36,108.91,106.25,51.99,3.34,88.32,17.04,106.5,10.23,69.85,38.51,115.11,45.95,
    116.49,116.95,110.49,65.97,115.31,115.94,91.31,81.57,116.38,10.58,110.14,34.83,105.23,83.52,106.26,17.2,84.22,109.62,108.72,111.32,95.79,
    60.96,103.92,89.78,116.1,13,116.35,11.88,103.18,25.32,108.41,4.62,82.33,15.49,91.08,106.35,101.99,31.25,115.49,102.63,90.1,104.13,116,4.92,
    47.03,17.21,70.08,27.71,102.23,19.43,113.31];
  var many = [1, 10, 88], X0 = 326, X1 = 446, FOOT = 232, TOP = 66;
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function counted(low, n) {                                     // the middles in the ring around each of the first n beads
    var sum = 0, i, j, d;
    for (i = 0; i < n; i++) for (j = 0; j < P.length / 2; j++) {
      if (j === i) continue;
      d = Math.hypot(P[2 * i] - P[2 * j], P[2 * i + 1] - P[2 * j + 1]);
      if (d >= low && d < low + 2) sum++;
    }
    return sum / n;
  }
  function chance(low) { return RHO * Math.PI * (4 * low + 4); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = many[v.ask - 1], c = counted(v.low, n), e = chance(v.low);
      return { count: c, chance: e, ratio: c / e, say: v.low < 5 ? "empty" : v.low < 8 ? "near" : v.low < 14 ? "valley" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, n = many[v.ask - 1], cx = X + K * P[0], cy = Y - K * P[1], r1 = K * v.low, r2 = r1 + 2 * K;
      out += '<rect x="' + X + '" y="' + (Y - 120 * K) + '" width="' + 120 * K + '" height="' + 120 * K + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>';
      for (i = P.length / 2 - 1; i >= 0; i--) {
        var hex = i === 0 ? RED : WAY, d = Math.hypot(P[0] - P[2 * i], P[1] - P[2 * i + 1]), hit = i > 0 && d >= v.low && d < v.low + 2;
        out += '<circle cx="' + t.f2(X + K * P[2 * i]) + '" cy="' + t.f2(Y - K * P[2 * i + 1]) + '" r="' + 3 * K + '" style="fill:' + (hit ? RING : hex) + ";fill-opacity:" + (i === 0 || hit ? 0.8 : i < n ? 0.45 : 0.15) + ";stroke:" + ink(hit ? RING : hex) + ';stroke-width:0.8"/>';
      }
      out += '<path d="M' + t.f2(cx - r2) + " " + t.f2(cy) + "a" + r2 + " " + r2 + " 0 1 0 " + 2 * r2 + " 0a" + r2 + " " + r2 + " 0 1 0 " + -2 * r2 + ' 0Z' + (r1 > 0 ? "M" + t.f2(cx - r1) + " " + t.f2(cy) + "a" + r1 + " " + r1 + " 0 1 0 " + 2 * r1 + " 0a" + r1 + " " + r1 + " 0 1 0 " + -2 * r1 + " 0Z" : "") + '" style="fill:' + RING + ";fill-opacity:0.3;fill-rule:evenodd;stroke:" + ink(RING) + ';stroke-width:1.2"/>';
      for (i = 0; i < P.length / 2; i++) out += '<circle cx="' + t.f2(X + K * P[2 * i]) + '" cy="' + t.f2(Y - K * P[2 * i + 1]) + '" r="1.2" style="fill:var(--ink, #1a1a1a)"/>';
      function A(x) { return X0 + (X1 - X0) * x / 20; }
      function B(y) { return FOOT - (FOOT - TOP) * y / 2.5; }
      [0, 1, 2].forEach(function (y) { out += '<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(B(y)) + '" y2="' + t.f2(B(y)) + '"/>' + text("num", X0 - 6, B(y) + 4, y, "end"); });
      for (i = 0; i < 10; i++) {
        var g = counted(2 * i, n) / chance(2 * i), on = 2 * i === v.low;
        if (g > 0) out += '<rect x="' + t.f2(A(2 * i)) + '" y="' + t.f2(B(g)) + '" width="' + t.f2(A(2) - A(0)) + '" height="' + t.f2(FOOT - B(g)) + '" style="fill:' + (on ? RING : WAY) + ";fill-opacity:" + (on ? 0.75 : 0.3) + ";stroke:" + ink(on ? RING : WAY) + ';stroke-width:0.8"/>';
      }
      out += '<path d="M' + t.f2(A(v.low + 1)) + " " + (FOOT + 3) + 'l-4 7h8Z" style="fill:' + ink(RING) + '"/>';
      out += '<line x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(B(1)) + '" y2="' + t.f2(B(1)) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1;stroke-dasharray:4 3"/>';
      out += '<path class="axis" d="M' + X0 + " " + TOP + "V" + FOOT + "H" + X1 + '" style="fill:none"/>';
      [0, 6, 12, 18].forEach(function (x) { out += text("num", A(x), FOOT + 22, x); });
      out += text("lab", (X0 + X1) / 2, FOOT + 42, vi ? "khoảng cách, mm" : "distance, mm") + text("lab", X0 - 16, TOP - 24, vi ? "tỉ số" : "ratio", "start") + text("lab", X1, TOP - 24, n + (vi ? " hạt" : n === 1 ? " bead" : " beads"), "end");
      return out;
    }
  };
})());
