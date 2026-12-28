/* Q2, chapter 7: one low shape against a number of higher ones at 298.15 K; see figure.yaml. */
chbFigure("many-poor-against-one-good", (function () {
  var W = 460, H = 260, Y0 = 212, TEAL = "#0F6868", RED = "#BE123C", GREY = "#6B7280", RT = 8.314462618e-3 * 298.15;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function py(e) { return Y0 - 158 * e / 12; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = Math.exp(-v.energy / RT), z = 1 + v.number * f, high = 100 * v.number * f / z;
      return { low: 100 / z, high: high, need: 1 / f, mixture: -RT * Math.log(z), say: high > 60 ? "crowd" : high >= 40 ? "equal" : high >= 5 ? "part" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, wide = Math.min(12, 190 / v.number), x, bars, h;
      out += line("axis", 40, Y0 + 6, 40, 42) + text("num", 6, 20, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start");
      for (i = 0; i <= 12; i += 3) out += line("tick", 35, py(i), 40, py(i)) + text("num", 31, py(i) + 4, String(i), "end");
      out += text("num", 150, py(0) + 20, vi ? "1 dạng thấp" : "1 low shape", "middle", " " + ink("fill", TEAL));
      for (i = 0; i < v.number; i += 1) {
        x = 150 + (i - (v.number - 1) / 2) * wide;
        out += line("", x - 0.36 * wide, py(v.energy), x + 0.36 * wide, py(v.energy), ' stroke-width="4" ' + ink("stroke", RED));
      }
      out += line("", 138, py(0), 162, py(0), ' stroke-width="4" ' + ink("stroke", TEAL));
      out += text("num", 150, py(v.energy) - 9, vi ? v.number + " dạng cao hơn" : v.number + (v.number === 1 ? " higher shape" : " higher shapes"), "middle", " " + ink("fill", RED));
      out += text("num", 360, 20, vi ? "tỉ phần ở 298 K" : "share at 298 K") + line("axis", 276, Y0, 446, Y0);
      bars = [[m.low, TEAL, 318, vi ? "dạng thấp" : "the low one"], [m.high, RED, 404, vi ? "các dạng cao" : "the high ones"]];
      for (i = 0; i < 2; i += 1) {
        h = 1.5 * bars[i][0];
        out += '<rect x="' + (bars[i][2] - 26) + '" y="' + (Y0 - h).toFixed(1) + '" width="52" height="' + h.toFixed(1) + '" fill-opacity="0.55" ' + ink("fill", bars[i][1]) + "/>";
        out += text("num", bars[i][2], Y0 - h - 6, t.num(bars[i][0], 0) + (vi ? " phần trăm" : " percent")) + text("num", bars[i][2], Y0 + 20, bars[i][3], "middle", " " + ink("fill", bars[i][1]));
      }
      return out;
    },
  };
})());
