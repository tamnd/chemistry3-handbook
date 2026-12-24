/* P6, chapter 3: a box with a wall that moves in slowly. Levels go as n^2/L^2, twelve molecules stay on their levels (5, 4, 2, 1), and the
   temperature that keeps the shares goes as 1/L^2 from 300 K; see figure.yaml. The colours are those of figs/P6/_p6.py. */
chbFigure("squeeze-a-box", (function () {
  var W = 400, H = 214, LEFT = 60, WIDE = 270, FOOT = 178, UNIT = 5.9, ON = [5, 4, 2, 1], WAY = "#1D4ED8", STORE = "#57606B", ENERGY = "#BE123C";
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = 1 / (v.length * v.length);
      return { levels: k, temperature: 300 * k, say: v.length > 0.995 ? "start" : v.length > 0.89 ? "half" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = WIDE * v.length, out = [], j, i, y;
      function n(x, d) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (j = 1; j < 5; j++) {                                                    // where the levels were at length 1.0
        y = FOOT - UNIT * j * j;
        out.push('<line x1="' + LEFT + '" y1="' + t.f2(y) + '" x2="' + (LEFT + WIDE) + '" y2="' + t.f2(y) + '" stroke="#6B7280" stroke-width="0.8" stroke-dasharray="2 4"/>');
      }
      out.push('<rect x="' + (LEFT - 10) + '" y="24" width="10" height="' + (FOOT - 24) + '" ' + css("fill", STORE, 50) + "/>");
      out.push('<rect x="' + t.f2(LEFT + w) + '" y="24" width="10" height="' + (FOOT - 24) + '" ' + css("fill", STORE, 80) + "/>");
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + t.f2(LEFT + w) + '" y2="' + FOOT + '"/>');
      for (j = 1; j < 5; j++) {
        y = FOOT - UNIT * j * j * m.levels;
        out.push('<line x1="' + LEFT + '" y1="' + t.f2(y) + '" x2="' + t.f2(LEFT + w) + '" y2="' + t.f2(y) + '" stroke="' + ENERGY + '" stroke-width="1.6"/>');
        for (i = 0; i < ON[j - 1]; i++) {
          out.push('<circle cx="' + t.f2(LEFT + w * (i + 1) / (ON[j - 1] + 1)) + '" cy="' + t.f2(y) + '" r="4.5" fill="' + WAY + '"/>');
        }
        out.push(text("num", LEFT - 15, y + 4, n(j * j * m.levels, 1), "end"));
      }
      out.push(text("lab", 8, 14, vi ? "năng lượng của mức" : "energy of the level", "start"));
      out.push(text("lab", W - 8, 14, Math.round(m.temperature) + " K", "end"));
      out.push(text("lab", LEFT + w / 2, FOOT + 20, (vi ? "chiều dài " : "length ") + n(v.length, 2)));
      return out.join("");
    }
  };
})());
