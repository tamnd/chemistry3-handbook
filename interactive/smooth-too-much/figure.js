/* F5, chapter 7: the mean of more and more neighbours; see figure.yaml. */
chbFigure("smooth-too-much", (function () {
  var W = 460, H = 256, X0 = 44, X1 = 446, Y0 = 212, Y1 = 24, WIDE = 4;
  // the 101 readings of the still picture, rounded: a bell with noise of the size 0.1
  var READ = [0, 0.1, 0.07, 0.07, 0.16, -0.12, -0.06, -0.13, -0.01, 0.1, 0, 0.05, -0.19, 0.01, -0.09, 0.18, 0.09, 0.09, -0.01, 0.06, 0.07, -0.03, -0.05, -0.01, -0.06,
    -0.06, -0.03, -0.07, 0.08, -0.16, 0.08, -0.06, -0.05, -0.13, -0.01, -0.02, 0.02, -0.05, 0.02, 0.2, 0.08, 0.02, 0.23, 0.2, 0.38, 0.52, 0.57, 0.56, 0.85, 1.02,
    0.96, 1.01, 0.98, 0.7, 0.73, 0.62, 0.43, 0.33, 0.25, 0.31, 0.06, 0.02, 0.07, -0.09, -0.15, -0.09, 0.04, 0.05, -0.15, -0.19, -0.03, -0.02, 0, 0.07, 0.12,
    0.02, 0.06, -0.11, -0.12, 0.02, 0.07, 0.07, 0.06, 0.08, 0.08, -0.18, -0.07, 0.05, 0.06, -0.15, 0.12, -0.04, -0.02, 0.03, 0.07, -0.14, 0.1, 0.01, -0.08, -0.03,
    -0.22];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  function curve(hex, wide, d, extra) { return '<path fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>'; }
  function bell(x) { return Math.exp(-x * x / (2 * WIDE * WIDE)); }
  function mean(m, x) { var s = 0, k; for (k = -m; k <= m; k++) s += bell(x + k); return s / (2 * m + 1); }
  function half(m) {                                                                                                // where the smoothed bell has half its height
    var low = 0, high = 60, top = mean(m, 0), c, k;
    for (k = 0; k < 80; k++) { c = (low + high) / 2; if (mean(m, c) > top / 2) low = c; else high = c; }
    return low;
  }
  function px(x) { return X0 + (X1 - X0) * (x + 50) / 100; }
  function py(y) { return Y0 - (Y0 - Y1) * (y + 0.3) / 1.45; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = mean(v.side, 0);
      return { points: 2 * v.side + 1, noise: 1 / Math.sqrt(2 * v.side + 1), height: h, width: half(v.side) / half(0), say: v.side === 0 ? "raw" : h >= 0.9 ? "good" : h < 0.5 ? "flat" : "lower" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", k, n, s;
      for (k = 0; k <= 1; k += 0.5) out += line("grid", X0, py(k), X1, py(k)) + text("num", X0 - 6, py(k) + 4, t.num(k, 1), "end");
      for (n = 0; n <= 100; n++) out += dot(px(n - 50), py(READ[n]), 2, "#6B7280");
      for (k = -50; k <= 50; k += 0.5) d += (d ? "L" : "M") + t.f2(px(k)) + " " + t.f2(py(bell(k)));
      out += curve("#1F2328", 1.1, d, ' stroke-dasharray="4 3"');
      for (d = "", n = v.side; n <= 100 - v.side; n++) {
        for (s = 0, k = -v.side; k <= v.side; k++) s += READ[n + k];
        d += (d ? "L" : "M") + t.f2(px(n - 50)) + " " + t.f2(py(s / m.points));
      }
      out += curve("#1D4ED8", 2, d) + line("axis", X0, Y0, X1, Y0);
      for (k = -40; k <= 40; k += 20) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 18, t.num(k, 0));
      out += text("num", (X0 + X1) / 2, 250, vi ? "vị trí" : "place") + text("num", X1, 34, vi ? "đỉnh thật, nét đứt" : "the true peak, dashed", "end");
      return out + text("num", X1, 52, vi ? "sau khi làm trơn" : "smoothed", "end", " " + ink("fill", "#1D4ED8"));
    },
  };
})());
