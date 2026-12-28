/* E4, chapter 1: the iron of the core from the balance of the whole Earth, against the size of the core; see figure.yaml. */
chbFigure("core-from-the-rest", (function () {
  var W = 460, H = 270, ROCK = "#3F7D4E", IRON = "#6D4AA8", BAD = "#BE123C", ALL = 32.68, MANTLE = 6.30;
  function left(s) { return ALL - MANTLE * (1 - s / 100); }
  function iron(s) { return 100 * left(s) / s; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" style="fill:' + hex + ";fill-opacity:" + full + ";stroke:" + ink(hex) + ';stroke-width:1.5"/>'; }
  function line(a, b, c, d, hex, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (dash ? 1.5 : 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function px(s) { return 250 + (s - 20) * 6.6; }
  function py(p) { return 222 - (p - 40) * 1.8; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = iron(v.share);
      return { iron: w, left: left(v.share), say: w > 100 ? "impossible" : v.share < 32 ? "small" : v.share <= 33 ? "earth" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s, p, d = "";
      var foot = 232, unit = 2, core = unit * v.share, fill = unit * m.left, bad = m.iron > 100, hex = bad ? BAD : IRON;
      // left: 100 kg of the Earth as a column of 200 units, with the core at the foot; beside it the iron that is left for the core
      out += box(24, foot - 200, 74, 200 - core, ROCK, 0.18) + box(24, foot - core, 74, core, IRON, 0.18);
      out += text("lab", 61, foot - 200 + 24, vi ? "lớp phủ" : "mantle") + text("lab", 61, foot - core / 2 + 4, vi ? "lõi" : "core");
      out += line(98, foot - core, 196, foot - core, ink(IRON), true) + box(118, foot - fill, 60, fill, hex, 0.62);
      out += text("lab", 148, foot - Math.max(fill, core) - 24, vi ? "sắt còn lại" : "iron left") + text("lab", 148, foot - Math.max(fill, core) - 8, vi ? "cho lõi" : "for the core");
      out += text("axis", 61, 250, vi ? "100 kg Trái Đất" : "100 kg of Earth");
      for (s = 20; s <= 50; s += 10) out += line(px(s), py(40), px(s), py(140), "var(--rule, #9aa3af)") + text("num", px(s), 238, s);
      for (p = 40; p <= 140; p += 20) out += line(px(20), py(p), px(50), py(p), "var(--rule, #9aa3af)") + text("num", px(20) - 5, py(p) + 4, p, "end");
      out += line(px(20), py(100), px(50), py(100), ink(BAD), true) + text("lab", px(50), py(100) - 8, vi ? "không thể" : "impossible", "end");
      for (s = 20; s <= 50; s += 0.5) d += (s > 20 ? "L" : "M") + t.f2(px(s)) + " " + t.f2(py(iron(s)));
      out += '<path d="' + d + '" style="fill:none;stroke:' + ink(IRON) + ';stroke-width:2.2"/>';
      out += text("axis", px(20) - 26, 24, vi ? "% sắt trong lõi" : "% iron in the core", "start") + text("axis", px(35), 258, vi ? "% khối lượng trong lõi" : "% of the mass in the core");
      return out + '<rect x="' + (px(v.share) - 5).toFixed(1) + '" y="' + (py(m.iron) - 5).toFixed(1) + '" width="10" height="10" style="fill:' + ink(hex) + '"/>';
    }
  };
})());
