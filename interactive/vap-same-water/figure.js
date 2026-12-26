/* T1, chapter 6: 1.90 kPa of water vapour and the frame that changes with the temperature; see figure.yaml. */
chbFigure("vap-same-water", (function () {
  var W = 460, H = 280, BLUE = "#1F6FB8", RED = "#B91C1C", BASE = 226, PER = 24, X = 190, WIDE = 96, WATER = 0.6 * star(25), DEW = 16.69;
  /* The vapour pressure of water in kPa, by equation 30 of IAPWS-IF97. */
  function star(celsius) {
    var t = celsius + 273.15, v = t - 0.23855557567849 / (t - 650.17534844798);
    var a = v * v + 1167.0521452767 * v - 724213.16703206, b = -17.073846940092 * v * v + 12020.82470247 * v - 3232555.0322333, c = 14.91510861353 * v * v - 4823.2657361591 * v + 405113.40542057;
    return 1000 * Math.pow(2 * c / (-b + Math.sqrt(b * b - 4 * a * c)), 4);
  }
  function text(x, y, s, side, colour, size) { return '<text class="num" x="' + x + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:' + (size || 12) + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var full = star(v.t), there = Math.min(WATER, full);
      return { possible: full, there: there, percent: 100 * there / full, say: full < WATER ? "drops" : v.t <= 18 ? "edge" : v.t < 25 ? "cooler" : v.t > 25 ? "warmer" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', top = BASE - PER * m.possible, fill = BASE - PER * m.there, y = 200 - 3.6 * v.t;
      out += '<rect class="axis" x="54" y="40" width="12" height="170" rx="6"/><line x1="60" y1="212" x2="60" y2="' + y.toFixed(1) + '" stroke="' + RED + '" stroke-width="6"/><circle cx="60" cy="214" r="11" fill="' + RED + '"/>' + text(74, y + 4, v.t + " °C", "start", RED);
      out += '<rect x="' + X + '" y="' + fill.toFixed(1) + '" width="' + WIDE + '" height="' + (BASE - fill).toFixed(1) + '" fill="' + BLUE + '" fill-opacity="0.45"/><rect class="axis" x="' + X + '" y="' + top.toFixed(1) + '" width="' + WIDE + '" height="' + (BASE - top).toFixed(1) + '" style="stroke-dasharray:5 3"/>';
      out += text(X + WIDE + 10, Math.min(top + 4, BASE - 60), (vi ? "có thể có: " : "possible: ") + t.num(m.possible, 2) + " kPa", "start") + text(X + WIDE + 10, BASE - 8, (vi ? "đang có: " : "there: ") + t.num(m.there, 2) + " kPa", "start", BLUE);
      out += text(X + WIDE / 2, 258, t.num(m.percent, 0) + " %", "middle", "", 17);
      if (m.say === "drops") {
        var n = Math.max(1, Math.round((WATER - m.there) * 5));
        for (var k = 0; k < n; k++) out += '<path d="M' + (X + WIDE + 26 + 15 * k) + " " + (BASE + 14) + 'q-6 9 0 13q6 -4 0 -13z" fill="' + BLUE + '" fill-opacity="0.6" stroke="' + BLUE + '"/>';
        out += text(X + WIDE + 20, BASE + 46, vi ? "nước rời khỏi không khí" : "water leaves the air", "start", BLUE);
      }
      return out;
    },
  };
})());
