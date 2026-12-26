/* I2, chapter 6: the pull on a mole at each temperature, and the same number times the temperature. See figure.yaml. */
chbFigure("times-temperature-is-flat", (function () {
  var W = 480, H = 270, TOP = 46, FOOT = 212, WIDE = 172, LEFT = [46, 290], HUE = ["#1D4ED8", "#BE185D"];
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function across(k, kelvin) { return LEFT[k] + WIDE * kelvin / 300; }
  function up(share) { return FOOT - (FOOT - TOP) * share; }
  function wire(p, style) { return '<polyline points="' + p.map(function (q) { return q[0].toFixed(1) + "," + q[1].toFixed(1); }).join(" ") + '" style="fill:none;' + style + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.n * (v.n + 2) / 8;
      return { chi: Math.round(1e6 * p / v.kelvin), product: p, moment: Math.round(1000 * Math.sqrt(v.n * (v.n + 2))) / 1000, say: v.kelvin > 150 ? "warm" : "cold" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], axis = "stroke:var(--ink, #1a1a1a);stroke-width:1.2", bend = [], k;
      for (k = 50; k <= 300; k += 5) bend.push([across(0, k), up(1e6 * m.product / k / 90000)]);
      [0, 1].forEach(function (g) {
        out.push(wire([[LEFT[g], TOP - 8], [LEFT[g], FOOT], [LEFT[g] + WIDE + 8, FOOT]], axis));
        [0, 100, 200, 300].forEach(function (c) { out.push(wire([[across(g, c), FOOT], [across(g, c), FOOT + 4]], axis), word(across(g, c), FOOT + 19, String(c), "middle")); });
        out.push(word(LEFT[g] + WIDE / 2, FOOT + 42, vi ? "nhiệt độ, K" : "temperature, K", "middle"));
      });
      [0, 30000, 60000, 90000].forEach(function (c) { out.push(wire([[LEFT[0] - 4, up(c / 90000)], [LEFT[0], up(c / 90000)]], axis), word(LEFT[0] - 7, up(c / 90000) + 4, vi ? String(c / 1e6).replace(".", ",") : String(c / 1e6), "end")); });
      [0, 1, 2, 3, 4, 5].forEach(function (c) { out.push(wire([[LEFT[1] - 4, up(c / 5)], [LEFT[1], up(c / 5)]], axis), word(LEFT[1] - 7, up(c / 5) + 4, String(c), "end")); });
      out.push(word(8, 22, vi ? "lực kéo trên một mol, cm³/mol" : "pull on a mole, cm³/mol", "start"), word(LEFT[1] - 18, 22, vi ? "nhân nhiệt độ, cm³ K/mol" : "times temperature", "start"));
      out.push(wire(bend, "stroke:" + HUE[0] + ";stroke-width:2"), wire([[across(1, 50), up(m.product / 5)], [across(1, 300), up(m.product / 5)]], "stroke:" + HUE[1] + ";stroke-width:2"));
      out.push('<circle cx="' + across(0, v.kelvin).toFixed(1) + '" cy="' + up(m.chi / 90000).toFixed(1) + '" r="6" fill="' + HUE[0] + '"/>', '<circle cx="' + across(1, v.kelvin).toFixed(1) + '" cy="' + up(m.product / 5).toFixed(1) + '" r="6" fill="' + HUE[1] + '"/>');
      return out.join("");
    },
  };
})());
