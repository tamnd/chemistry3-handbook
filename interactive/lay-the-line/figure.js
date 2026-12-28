/* I2, chapter 7: a pencil line through a row of heats, and what is left above it. See figure.yaml. */
chbFigure("lay-the-line", (function () {
  var W = 480, H = 400, LEFT = 60, STEP = 38, INK = "var(--ink, #1a1a1a)";
  // metal, number of d electrons, heat given out in kJ/mol, colour
  var ROW = [["Ca", 0, 2468.7, "#64748B"], ["Cr", 4, 2797.0, "#0F766E"], ["Mn", 5, 2739.9, "#BE185D"], ["Fe", 6, 2841.4, "#B45309"], ["Co", 7, 2899.8, "#1D4ED8"], ["Ni", 8, 2984.1, "#15803D"],
    ["Cu", 9, 2989.3, "#0E7490"], ["Zn", 10, 2936.6, "#64748B"]];
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function across(n) { return LEFT + 18 + STEP * n; }
  function up(v) { return 232 - (v - 2400) * 0.31; }                               // 2400 at the foot of the upper graph
  function low(v) { return 336 - v * 0.38; }                                       // zero of the lower graph
  function line(v, n) { return n <= 5 ? v.left + (v.middle - v.left) * n / 5 : v.middle + (v.right - v.middle) * (n - 5) / 5; }
  function near(a, b) { return Math.abs(a - b) <= 3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ends = near(v.left, 2469) && near(v.right, 2937);
      return { nickel: Math.round(2984.1 - line(v, 8)), iron: Math.round(2841.4 - line(v, 6)),
        say: ends && near(v.middle, 2740) ? "three" : ends && near(v.middle, 2703) ? "straight" : "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [2400, 2600, 2800, 3000].forEach(function (y) {
        out.push('<path d="M' + LEFT + " " + up(y).toFixed(1) + "H" + (W - 14) + '" style="stroke:#CBD5E1;stroke-width:0.8"/>', word(LEFT - 6, up(y) + 4, String(y), "end"));
      });
      [0, 100].forEach(function (y) {
        out.push('<path d="M' + LEFT + " " + low(y).toFixed(1) + "H" + (W - 14) + '" style="stroke:' + (y ? "#CBD5E1" : INK) + ';stroke-width:0.8"/>', word(LEFT - 6, low(y) + 4, String(y), "end"));
      });
      out.push(word(8, 18, vi ? "nhiệt toả ra trong nước, kJ/mol" : "heat given out in water, kJ/mol", "start"), word(8, 262, vi ? "cao hơn đường kẻ, kJ/mol" : "above the line, kJ/mol", "start"));
      out.push('<polyline points="' + [0, 5, 10].map(function (n) { return across(n) + "," + up(line(v, n)).toFixed(1); }).join(" ") + '" style="fill:none;stroke:' + INK + ';stroke-width:2"/>');
      ROW.forEach(function (r) {
        var x = across(r[1]), over = r[2] - line(v, r[1]), y = low(Math.max(over, 0)), size = Math.abs(low(over) - low(0));
        out.push('<path d="M' + x + " " + up(r[2]).toFixed(1) + "V" + up(line(v, r[1])).toFixed(1) + '" style="stroke:' + r[3] + ';stroke-width:1.4;stroke-dasharray:3 3"/>');
        out.push('<circle cx="' + x + '" cy="' + up(r[2]).toFixed(1) + '" r="5" fill="' + r[3] + '"/>');
        out.push('<rect x="' + (x - 9) + '" y="' + y.toFixed(1) + '" width="18" height="' + size.toFixed(1) + '" style="fill:' + r[3] + ';fill-opacity:0.6;stroke:' + r[3] + '"/>');
        out.push(word(x, over < -0.5 ? low(over) + 14 : y - 5, String(Math.round(over)).replace("-", "−"), "middle", "font-weight:700;" + lit(r[3])), word(x, 390, r[0], "middle"));
      });
      return out.join("");
    },
  };
})());
