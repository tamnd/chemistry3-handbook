/* P4, chapter 8: the half-life of a step of one molecule against the height of its pass, at three temperatures; see figure.yaml. */
chbFigure("height-time-slider", (function () {
  var W = 460, H = 262, C = Math.log10(Math.LN2 * 6.62607015e-34 / 1.380649e-23), R = 8.314462618, YEAR = 365.25 * 86400;
  var WARM = [[0, "#1D4ED8"], [25, "#334155"], [100, "#BE123C"]];
  var TICKS = [[1e-3, "1 ms", "1 ms"], [1, "1 s", "1 s"], [60, "1 min", "1 phút"], [3600, "1 h", "1 giờ"], [86400, "1 day", "1 ngày"], [YEAR, "1 year", "1 năm"], [100 * YEAR, "100 years", "100 năm"]];
  var UNITS = [[100 * YEAR * 10, "years", "năm", YEAR], [YEAR, "years", "năm", YEAR], [86400, "days", "ngày", 86400], [3600, "hours", "giờ", 3600], [60, "minutes", "phút", 60], [1, "seconds", "giây", 1],
    [1e-3, "milliseconds", "mili giây", 1e-3], [0, "microseconds", "micro giây", 1e-6]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  // the logarithm of the half-life in seconds: ln 2 / (kT/h exp(-G/RT))
  function half(g, c) { var T = c + 273.15; return C - Math.log10(T) + g * 1000 / (R * T) / Math.LN10; }
  function X(g) { return 74 + (g - 60) * 3.4; }
  function Y(l) { return 218 - (l + 3.6) * 13.6; }
  function words(l, t) {
    var s = Math.pow(10, l), u = UNITS.filter(function (r) { return s >= r[0]; })[0], n = s / u[3], d = n >= 9.95 ? 0 : 1, big = n >= 1000;
    return (big ? t.num(Number(n.toPrecision(2)), 0) : t.num(n, d)) + " " + (t.lang === "vi" ? u[2] : u[1]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = half(v.g, 25);
      return { cold: half(v.g, 0), room: l, hot: half(v.g, 100), say: l < 0 ? "blink" : l < Math.log10(86400) ? "clock" : "calendar" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", at = [m.cold, m.room, m.hot];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      TICKS.forEach(function (k) { var y = Y(Math.log10(k[0])); out.push(line("grid", 74, y, 278, y), text("num", 69, y + 4, k[vi ? 2 : 1], "end")); });
      [60, 80, 100, 120].forEach(function (g) { out.push(line("grid", X(g), 30, X(g), 218), text("num", X(g), 233, String(g))); });
      out.push(line("axis", 74, 218, 286, 218), line("axis", 74, 218, 74, 24));
      out.push(text("lab", 278, 252, "Δ" + '<tspan class="it">G</tspan><tspan dy="-5" font-size="9">‡</tspan><tspan dy="5"> (kJ/mol)</tspan>', "end"), text("lab", 74, 16, vi ? "thời gian giảm một nửa" : "half-life", "start"));
      WARM.forEach(function (w, i) {
        var g0 = 60, g1 = 120;
        while (half(g0, w[0]) < -3.6) g0 += 0.25;
        while (half(g1, w[0]) > 10.1) g1 -= 0.25;
        out.push(line("", X(g0), Y(half(g0, w[0])), X(g1), Y(half(g1, w[0])), ' stroke-width="2" ' + ink("stroke", w[1])));
        if (at[i] > -3.7 && at[i] < 10.2) out.push(dot(X(v.g), Y(at[i]), 4.2, w[1]));
        out.push(text("num", 306, 62 + 56 * i, w[0] + " °C", "start", ' fill="' + w[1] + '"'), text("lab", 306, 80 + 56 * i, words(at[i], t), "start"));
      });
      out.push(line("", X(v.g), 30, X(v.g), 218, ' stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", "#86198F")));
      return out.join("");
    },
  };
})());
