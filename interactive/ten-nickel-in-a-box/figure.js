/* I2, chapter 10: ten nickel ions that hold ten to fifty ammonia molecules together. A model, the water is left out. See figure.yaml. */
chbFigure("ten-nickel-in-a-box", (function () {
  var W = 460, H = 270;
  var INK = ["#64748B", "#0E7490", "#15803D", "#A16207", "#C2410C", "#BE123C", "#7C3AED"];
  // for 1 to 5 ammonia in the mean: whole ions with 0 to 6 ammonia, the free ammonia in mol/L, the share in percent that holds exactly the mean
  var SET = [[[3, 4, 3, 0, 0, 0, 0], 0.00266, 46.9], [[0, 3, 4, 3, 0, 0, 0], 0.01023, 43.6], [[0, 1, 2, 4, 2, 1, 0], 0.03413, 43.9],
    [[0, 0, 0, 3, 4, 3, 0], 0.11213, 42.0], [[0, 0, 0, 0, 2, 6, 2], 0.46369, 51.7]];
  var ORDER = [3, 0, 7, 4, 1, 8, 5, 9, 2, 6];

  function lit(c) { return "color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = SET[v.mean - 1];
      return { held: 10 * v.mean, free: q[1], exact: q[2], whole: q[0][v.mean], say: v.mean === 3 ? "three" : v.mean === 5 ? "top" : "spread" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = SET[v.mean - 1][0], row = [], i, k, j, x, y, a;
      n.forEach(function (c, q) { for (i = 0; i < c; i++) row.push(q); });
      out.push('<rect x="10" y="34" width="326" height="222" rx="10" fill="#94A3B8" fill-opacity="0.12" stroke="#94A3B8" stroke-width="1.2"/>');
      out.push(word(14, 22, vi ? "10 ion nickel, " + 10 * v.mean + " phân tử ammonia" : "10 nickel ions, " + 10 * v.mean + " ammonia molecules", "start"));
      for (i = 0; i < 10; i++) {
        k = row[ORDER[i]]; x = 44 + 64 * (i % 5); y = 92 + 106 * Math.floor(i / 5);
        out.push('<circle cx="' + x + '" cy="' + y + '" r="13" fill="#94A3B8" fill-opacity="0.35" stroke="#64748B" stroke-width="1.4"/>', word(x, y + 5, String(k), "middle", "font-weight:bold"));
        for (j = 0; j < 6; j++) {
          a = Math.PI * j / 3;
          out.push('<circle cx="' + (x + 24 * Math.sin(a)).toFixed(1) + '" cy="' + (y - 24 * Math.cos(a)).toFixed(1) + '" r="6" ' + (j < k ? 'fill="' + INK[k] + '" stroke="' + INK[k] + '"' : 'fill="none" stroke="#94A3B8"') + ' stroke-width="1.4"/>');
        }
      }
      out.push(word(350, 22, vi ? "số ion" : "ions", "start", "fill:#6B7280"));
      for (k = 0; k < 7; k++) {
        out.push(word(352, 54 + 32 * k, k + ":", "start", "font-weight:bold;fill:" + lit(INK[k])));
        for (j = 0; j < n[k]; j++) out.push('<circle cx="' + (378 + 13 * j) + '" cy="' + (49 + 32 * k) + '" r="5" fill="' + INK[k] + '"/>');
      }
      return out.join("");
    },
  };
})());
