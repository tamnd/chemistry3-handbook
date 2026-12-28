/* E4, chapter 2: gold in the rocks of the Earth against the share of the late stones; see figure.yaml. */
chbFigure("too-much-gold", (function () {
  var W = 460, H = 270, ROCK = "#3F7D4E", IRON = "#6D4AA8", GOLD = "#C8960C", STONE = "#8A8478", CORE = 0.325, D = 10000, ALL = 150;
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" style="fill:' + hex + ";fill-opacity:" + full + ";stroke:" + ink(hex) + ';stroke-width:1.5"/>'; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function gold(p) { return ALL / (CORE * D + 1 - CORE) + p / 100 * ALL / (1 - CORE); }
  function disk(x, y, r, hex, full) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" style="fill:' + hex + ";fill-opacity:" + full + ";stroke:" + ink(hex) + ';stroke-width:1.5"/>'; }
  function py(p) { return 226 - 56 * p; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = gold(v.late);
      return { gold: a, part: a / 1.7, say: v.late < 0.025 ? "none" : a < 1.2 ? "little" : a <= 2.2 ? "found" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, n = Math.round(v.late / 0.05), a, r;
      // left: the Earth after its core, and one stone for each 0.05 percent of its mass
      out += disk(110, 136, 62, ROCK, 0.25) + disk(110, 136, 34, IRON, 0.5) + text("lab", 110, 140, vi ? "lõi" : "core") + text("lab", 110, 93, vi ? "đá" : "rocks");
      for (i = 0; i < n; i++) {
        a = i * 2.39996;
        r = 74 + 16 * ((i * 7) % 3) / 2;
        out += disk(110 + r * Math.cos(a), 136 + r * Math.sin(a), 4.5, STONE, 0.8);
      }
      out += text("lab", 110, 24, vi ? "đá rơi sau khi có lõi" : "stones after the core") + text("lab", 110, 258, vi ? "một viên: 0,05 % Trái Đất" : "one stone: 0.05 % of the Earth");
      // right: the column of gold and the band of what is found
      out += box(258, py(2.2), 196, py(1.2) - py(2.2), GOLD, 0.14);
      for (i = 0; i <= 3; i++) out += line(258, py(i), 454, py(i), i ? "var(--rule, #9aa3af)" : "var(--ink, #1a1a1a)", i ? 0.7 : 1.4) + text("num", 252, py(i) + 4, i, "end");
      out += box(284, py(m.gold), 62, 226 - py(m.gold), GOLD, 0.75) + text("num", 315, py(m.gold) - 6, vi ? m.gold.toFixed(2).replace(".", ",") : m.gold.toFixed(2));
      out += line(408, py(2.2), 408, py(1.2), "var(--ink, #1a1a1a)", 2) + '<circle cx="408" cy="' + py(1.7).toFixed(1) + '" r="5" style="fill:var(--ink, #1a1a1a)"/>' + text("num", 418, py(1.7) - 8, vi ? "1,7" : "1.7", "start");
      out += text("lab", 315, 246, vi ? "tính ra" : "computed") + text("lab", 408, 246, vi ? "tìm thấy" : "found");
      return out + text("lab", 454, 24, vi ? "ppb vàng trong đá" : "ppb gold in the rocks", "end");
    }
  };
})());
