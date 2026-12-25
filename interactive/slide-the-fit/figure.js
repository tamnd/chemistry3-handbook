/* B1, chapter 8: the 29 samples of the five runs of Michaelis and Menten (1913) and the runs computed from K_M and r_max, with the products in the pocket. The samples
   are data/P2/michaelis-menten-1913/extract/time-courses.csv: sucrose in mmol/L, minutes, share that has reacted. See figure.yaml. */
chbFigure("slide-the-fit", (function () {
  var W = 440, H = 300, X0 = 46, X1 = 428, TOP = 30, FOOT = 256, LONG = 210, A = 1 / 58.8 + 1 / 91;
  var ROWS = [[20.8, 17, 0.331], [20.8, 27, 0.452], [20.8, 38, 0.611], [20.8, 62, 0.736], [20.8, 95, 0.86], [41.6, 10.25, 0.1147], [41.6, 30.75, 0.3722], [41.6, 61.75, 0.615], [41.6, 90.75, 0.747],
    [41.6, 112.7, 0.85], [41.6, 132.7, 0.925], [41.6, 154.7, 0.94], [83, 49.5, 0.352], [83, 90, 0.575], [83, 125, 0.69], [83, 151, 0.766], [83, 208, 0.9], [166.7, 8, 0.035], [166.7, 16, 0.0636],
    [166.7, 28, 0.108], [166.7, 52, 0.198], [166.7, 82, 0.3], [166.7, 103, 0.378], [333, 7, 0.0164], [333, 14, 0.0316], [333, 26, 0.0528], [333, 49, 0.0923], [333, 75, 0.1404], [333, 117, 0.2137]];
  var RUNS = [[20.8, "#E39A72"], [41.6, "#D9605A"], [83, "#B03A72"], [166.7, "#742A78"], [333, "#3B1F63"]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 80%, var(--ink, #1a1a1a))"; }
  function X(m) { return X0 + (X1 - X0) * m / LONG; }
  function Y(s) { return FOOT - (FOOT - TOP) * s; }
  // the share of the sugar s0 that has reacted after m minutes: the formula of the whole run turned over by halving
  function share(m, s0, km, rmax) {
    var low = 0, high = 1 - 1e-12, i, c;
    for (i = 0; i < 50; i++) {
      c = (low + high) / 2;
      if (c * s0 * (1 - km * A) - km * (1 + A * s0) * Math.log(1 - c) < rmax * m) low = c; else high = c;
    }
    return (low + high) / 2;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0;
      ROWS.forEach(function (r) { var d = r[2] - share(r[1], r[0], v.km, v.rmax); sum += d * d; });
      return { sum: sum, miss: Math.sqrt(sum / (ROWS.length - 2)), say: sum < 0.0105 ? "best" : sum < 0.016 ? "valley" : sum < 0.06 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = 0; i <= 4; i++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(i / 4) + '" y2="' + Y(i / 4) + '"/><text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + (Y(i / 4) + 4) + '">' + 25 * i + "</text>");
      for (i = 0; i <= 200; i += 50) out.push('<text class="num" text-anchor="middle" x="' + t.f2(X(i)) + '" y="' + (FOOT + 16) + '">' + i + "</text>");
      out.push('<text class="lab" x="8" y="16">' + (vi ? "đường đã tách, %" : "sugar split, %") + '</text><text class="lab" text-anchor="end" x="' + X1 + '" y="' + (FOOT + 34) + '">' + (vi ? "thời gian, phút" : "time, minutes") + "</text>");
      RUNS.forEach(function (r) {
        var p = [], k, q;
        for (k = 0; k <= 70; k++) { q = LONG * Math.pow(k / 70, 1.3); p.push(X(q).toFixed(1) + "," + Y(share(q, r[0], v.km, v.rmax)).toFixed(1)); }
        out.push('<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:1.8;' + ink("stroke", r[1]) + '"/>');
        // the short lines are the misses, the dots are the samples
        ROWS.forEach(function (s) {
          if (s[0] !== r[0]) return;
          out.push('<line x1="' + t.f2(X(s[1])) + '" x2="' + t.f2(X(s[1])) + '" y1="' + t.f2(Y(s[2])) + '" y2="' + t.f2(Y(share(s[1], s[0], v.km, v.rmax))) + '" style="stroke-width:1.6;stroke:var(--ink, #1a1a1a)"/>');
          out.push('<circle cx="' + t.f2(X(s[1])) + '" cy="' + t.f2(Y(s[2])) + '" r="3.6" style="' + ink("fill", r[1]) + '"/>');
        });
      });
      return out.join("");
    }
  };
})());
