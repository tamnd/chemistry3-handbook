/* S15, chapter 10: a cloud of gas in a room; it rises or sinks at first and mixes later. A drawing, not a simulation; see figure.yaml. */
chbFigure("which-gas-rises", (function () {
  var W = 440, H = 260, AIR = 28.97, DOTS = 70, GASES = [
    { en: "helium, He", vi: "helium, He", m: 4.003, c: "#1D4ED8" },
    { en: "methane, CH₄", vi: "methane, CH₄", m: 16.04, c: "#1D4ED8" },
    { en: "air", vi: "không khí", m: 28.97, c: "#6B7280" },
    { en: "oxygen, O₂", vi: "oxygen, O₂", m: 32, c: "#6B7280" },
    { en: "carbon dioxide, CO₂", vi: "carbon dioxide, CO₂", m: 44.01, c: "#B45309" },
  ];
  function part(k, q) { return (k * q) % 1; }
  function kind(d) { return d < 0.9 ? 1 : d > 1.2 ? -1 : 0; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = GASES[v.gas - 1].m / AIR, way = kind(d);
      return { ratio: d, say: v.time >= 8 ? "mixed" : way > 0 ? "up" : way < 0 ? "down" : "level" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = GASES[v.gas - 1], way = kind(m.ratio), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var x0 = 60, x1 = 380, y0 = 22, y1 = 212, i, go = Math.min(1, v.time / 3), far = Math.max(0, (v.time - 3) / 7), a, s, x, y, u, w;
      out += '<rect x="' + x0 + '" y="' + y0 + '" width="' + (x1 - x0) + '" height="' + (y1 - y0) + '" fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2"/>';
      for (i = 1; i <= DOTS; i += 1) {
        a = 2 * Math.PI * part(i, 0.6180339887); s = Math.sqrt((i - 0.5) / DOTS);
        x = 220 + (30 + 55 * go * Math.abs(way)) * s * Math.cos(a);
        y = 117 - way * go * 69 + (28 - 9 * go * Math.abs(way)) * s * Math.sin(a);
        u = x0 + 8 + (x1 - x0 - 16) * part(i, 0.7548776662); w = y0 + 8 + (y1 - y0 - 16) * part(i, 0.5698402910);
        out += '<circle cx="' + (x + (u - x) * far).toFixed(1) + '" cy="' + (y + (w - y) * far).toFixed(1) + '" r="3.4" fill="' + g.c + '" stroke="#ffffff" stroke-width="0.7"/>';
      }
      out += '<text class="lab" x="220" y="246" text-anchor="middle">' + (vi ? g.vi : g.en) + "</text>";
      return out;
    },
  };
})());
