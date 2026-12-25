/* M1, chapter 8: a living end, the monomer around it and the two streams; see figure.yaml.
   The still picture is figs/M1/m1-08-growth-against-reversal.py. */
chbFigure("growth-against-reversal", (function () {
  var W = 400, H = 220, BLUE = "#1D4ED8", BROWN = "#B45309", RED = "#BE123C", R = 8.314462618, HEAT = 70000, LOSS = 104;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function ball(x, y, r, full) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" stroke-width="2" ' + (full ? 'fill="' + BLUE + '"' : 'fill="none" ' + ink("stroke", BLUE)) + "/>"; }
  // an arrow from x to x + len at the height y, h wide; len may be negative
  function stream(x, y, len, h, hex) {
    var d = len > 0 ? 1 : -1, n = x + len - 14 * d, a = h / 2;
    return '<path d="M' + x + " " + (y - a) + "H" + n + "V" + (y - a - 5) + "L" + (x + len) + " " + y + "L" + n + " " + (y + a + 5) + "V" + (y + a) + "H" + x + 'Z" fill="' + hex + '"/>';
  }
  var SPOTS = [[300, 60], [345, 84], [318, 112], [366, 128], [296, 150], [342, 168], [372, 58], [330, 140], [306, 88], [360, 104], [322, 46], [374, 156]];
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = HEAT / (LOSS + R * Math.LN10 * v.p) - 273.15;
      var back = 100 * Math.exp(-HEAT / (R * (v.t + 273.15)) + LOSS / R) * Math.pow(10, v.p);
      return { top: Math.round(top), back: Math.round(back), say: Math.abs(v.t - top) <= 3 ? "holds" : v.t < top ? "grows" : "opens" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, d = "", x, y, n = 12 - 3 * v.p, s = m.back / 100;
      var come = s > 1 ? 24 / s : 24, go = s > 1 ? 24 : 24 * s;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 7; i++) d += (i ? "L" : "M") + (24 + 20 * i) + " " + (i % 2 ? 100 : 110);
      out.push('<path d="' + d + '" fill="none" stroke-width="2" ' + ink("stroke", "#374151") + "/>");
      for (i = 0; i < 6; i++) { x = 24 + 20 * i; y = i % 2 ? 100 : 110; out.push(ball(x, y, 8, true)); }
      out.push('<circle cx="144" cy="110" r="12" fill="none" stroke-width="2" ' + ink("stroke", RED) + '/><circle cx="144" cy="110" r="6" fill="' + RED + '"/>');
      for (i = 0; i < Math.max(3, Math.round(n)); i++) out.push(ball(SPOTS[i][0], SPOTS[i][1], 7, false));
      out.push(stream(272, 80, -106, Math.max(1.5, come), BLUE), stream(166, 140, 106, Math.max(1.5, go), BROWN));
      out.push(text("lab", 219, 54, vi ? "đến" : "come"), text("lab", 219, 178, vi ? "rời đi" : "leave"));
      out.push(text("num", 84, 140, vi ? "đầu còn sống" : "a living end"), text("num", 335, 198, vi ? "monomer" : "monomer"));
      out.push(text("num", 84, 32, v.t + " °C"), text("num", 335, 28, (vi ? "trần " : "ceiling ") + m.top + " °C"));
      return out.join("");
    },
  };
})());
