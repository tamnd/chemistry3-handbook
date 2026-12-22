/* F1, chapter 11: one hundred molecules on a ladder of equal steps, by the law of Boltzmann; see figure.yaml.
   The dots are the nearest whole numbers with the sum 100, as in figs/F1/f1-11-boltzmann-levels.py. */
chbFigure("boltzmann-levels", (function () {
  var W = 400, H = 214, FOOT = 186, TALL = 4.1, X0 = 36, LIGHT = "#4C7391", HEAVY = "#B3471B", R = 8.31446262e-3;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function dots(x) {
    var p = [], n = [], order = [], sum = 0, j;
    for (j = 0; j < 60; j++) { p.push(100 * (1 - x) * Math.pow(x, j)); n.push(Math.floor(p[j])); sum += n[j]; order.push(j); }
    order.sort(function (a, b) { return (n[a] - p[a]) - (n[b] - p[b]) || a - b; });
    for (j = 0; j < 100 - sum; j++) n[order[j]] += 1;
    return n;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = Math.exp(-v.gap / (R * v.warm));
      return { ratio: x, lowest: 100 * (1 - x), mean: x / (1 - x), say: x < 0.05 ? "closed" : x < 0.5 ? "some" : "open" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = dots(m.ratio), out = [], j, k, y, rt = R * v.warm;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + (FOOT + 4) + '" x2="' + X0 + '" y2="16"/>');
      for (j = 0; j <= 40; j += 10) out.push(text("num", X0 - 6, FOOT - j * TALL + 3.5, j, "end"));
      out.push(text("lab", X0 + 6, 13, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start"));
      for (j = 0; j * v.gap <= 40; j++) {
        y = FOOT - j * v.gap * TALL;
        out.push('<line class="ref" x1="' + (X0 + 4) + '" x2="' + (X0 + 330) + '" y1="' + t.f2(y) + '" y2="' + t.f2(y) + '"/>');
        for (k = 0; k < n[j]; k++) {
          out.push('<circle cx="' + t.f2(X0 + 8 + 3.25 * k) + '" cy="' + t.f2(y - 2.3) + '" r="1.5" ' + ink("fill", LIGHT) + "/>");
        }
      }
      out.push('<line ' + ink("stroke", HEAVY) + ' stroke-width="3" x1="' + (W - 24) + '" x2="' + (W - 24) + '" y1="' + FOOT + '" y2="' + t.f2(FOOT - rt * TALL) + '"/>');
      out.push(text("lab", W - 24, FOOT - rt * TALL - 6, "RT"));
      out.push(text("num", X0 + 167, FOOT + 20, vi ? "100 phân tử, mỗi chấm là một phân tử" : "100 molecules, one dot for each"));
      return out.join("");
    }
  };
})());
