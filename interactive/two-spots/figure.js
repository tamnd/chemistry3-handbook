/* F1, chapter 11: two dyes on a strip of paper on the scale of the front; see figure.yaml. The colours are those of the chapter (figs/F1/_f1_11.py). */
chbFigure("two-spots", (function () {
  var W = 400, H = 214, X0 = 24, WIDE = 352, FOOT = 152, TOP = 26, STRIP = 178, BLUE = "#4C7391", RED = "#B3471B";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function round(x) { return Math.round(x * 1e9) / 1e9; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var steps = round(v.pieces * Math.abs(v.blue - v.red)), sigma = round(Math.sqrt(round(v.pieces * v.blue * (1 - v.blue)))), apart = round(steps / sigma);
      return { steps: steps, sigma: sigma, apart: apart, say: apart < 2 ? "one" : apart <= 5 ? "touch" : "free" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i;
      function X(q) { return X0 + WIDE * q; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [[v.red, RED], [v.blue, BLUE]].forEach(function (d) {
        var p = d[0], s = Math.sqrt(p * (1 - p) / v.pieces), line = [], q, lo = Math.max(0, p - 5 * s), hi = Math.min(1, p + 5 * s);
        for (i = 0; i <= 120; i++) {
          q = lo + (hi - lo) * i / 120;
          line.push(t.f2(X(q)) + "," + t.f2(FOOT - (FOOT - TOP) * Math.exp(-(q - p) * (q - p) / (2 * s * s))));
        }
        out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", d[1]) + ' points="' + line.join(" ") + '"/>');
        for (i = 3; i >= 1; i--) {
          out.push('<ellipse cx="' + t.f2(X(p)) + '" cy="' + (STRIP + 8) + '" rx="' + t.f2(WIDE * s * i * 0.8) + '" ry="' + (2 + 2 * i) + '" fill="' + d[1] + '" fill-opacity="0.25"/>');
        }
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + FOOT + '" x2="' + (X0 + WIDE + 6) + '" y2="' + FOOT + '"/>');
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (q) { out.push(text("num", X(q), FOOT + 14, t.num(q, 1))); });
      out.push('<rect x="' + X0 + '" y="' + (STRIP - 2) + '" width="' + WIDE + '" height="20" class="ref" fill="none"/>');
      out.push(text("lab", X0, 14, vi ? "quãng đường / quãng đường của mép nước" : "way / way of the front", "start"));
      return out.join("");
    }
  };
})());
