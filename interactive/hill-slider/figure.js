/* O1, chapter 7: a hill, a temperature and the half-life on a ladder of powers of ten. See figure.yaml. */
chbFigure("hill-slider", (function () {
  var W = 420, H = 260, HILL = "#0F6868", WARM = "#BE123C", R = 0.00831446261815324, YEAR = 31557600;
  var FOOT = 206, X0 = 14, X1 = 232, AXIS = 330, TOP = 16, LOW = -9, HIGH = 16;
  var MARKS = [[1e-9, "1 ns"], [1e-6, "1 µs"], [1e-3, "1 ms"], [1, "1 s"], [60, "1 min"], [3600, "1 h", "1 giờ"], [86400, "1 day", "1 ngày"],
    [YEAR, "1 year", "1 năm"], [100 * YEAR, "100 years", "100 năm"], [1e6 * YEAR, "1 million years", "1 triệu năm"]];
  var UNITS = [[1e6 * YEAR, "million years", "triệu năm"], [YEAR, "years", "năm"], [86400, "days", "ngày"], [3600, "hours", "giờ"], [60, "minutes", "phút"],
    [1, "s", "s"], [1e-3, "ms", "ms"], [1e-6, "µs", "µs"], [1e-9, "ns", "ns"], [1e-12, "ps", "ps"]];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function Y(log) { return FOOT + 30 - (FOOT + 30 - TOP) * (Math.max(LOW, Math.min(HIGH, log)) - LOW) / (HIGH - LOW); }
  function words(s, t) {
    var i = 0;
    while (i < UNITS.length - 1 && s < UNITS[i][0]) i++;
    var n = s / UNITS[i][0], unit = UNITS[i][t.lang === "vi" ? 2 : 1];
    if (n >= 1e4) return t.lang === "vi" ? "hơn 10 tỉ năm" : "over 10 billion years";
    return t.num(Number(n.toPrecision(2)), n < 9.95 ? 1 : 0) + " " + unit;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = v.c + 273.15, log = (Math.log(Math.LN2 * 6.62607015e-34 / (1.380649e-23 * T)) + v.h / (R * T)) / Math.LN10;
      return { log: log, ten: Math.exp(10 / (R * T)), say: log < 0 ? "gone" : log <= Math.log10(86400) ? "watch" : log <= Math.log10(100 * YEAR) ? "wait" : "stays" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p = [], i, x, y, start = 150, end = 178;
      var top = start - 0.84 * v.h;
      for (i = 0; i <= 120; i++) {
        x = i / 120;
        y = x < 0.12 ? start : x > 0.88 ? end : x < 0.5 ? start + (top - start) * (1 - Math.cos(Math.PI * (x - 0.12) / 0.38)) / 2 : end + (top - end) * (1 + Math.cos(Math.PI * (x - 0.5) / 0.38)) / 2;
        p.push(t.f2(X0 + (X1 - X0) * x) + "," + t.f2(y));
      }
      out.push('<polygon points="' + X0 + "," + FOOT + " " + p.join(" ") + " " + X1 + "," + FOOT + '" style="stroke:none;fill-opacity:0.13;' + ink("fill", HILL) + '"/>');
      out.push('<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2.6;' + ink("stroke", HILL) + '"/>');
      x = (X0 + X1) / 2;
      out.push('<line x1="' + x + '" y1="' + start + '" x2="' + x + '" y2="' + t.f2(top + 3) + '" style="stroke-width:1.6;' + ink("stroke", WARM) + '"/>');
      out.push('<text class="lab" text-anchor="middle" x="' + x + '" y="' + t.f2(top - 8) + '">' + t.num(v.h, 0) + " kJ/mol</text>");
      out.push('<text class="lab" x="' + X0 + '" y="' + (FOOT + 22) + '">' + t.num(v.c, 0).replace("-", "−") + " °C</text>");
      out.push('<rect x="' + (AXIS - 9) + '" y="' + t.f2(Y(Math.log10(86400))) + '" width="18" height="' + t.f2(Y(0) - Y(Math.log10(86400))) + '" style="stroke:none;fill-opacity:0.25;' + ink("fill", HILL) + '"/>');
      out.push('<line x1="' + AXIS + '" y1="' + TOP + '" x2="' + AXIS + '" y2="' + (FOOT + 30) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>');
      MARKS.forEach(function (r) {
        y = Y(Math.log10(r[0]));
        out.push('<line x1="' + (AXIS - 4) + '" y1="' + t.f2(y) + '" x2="' + (AXIS + 4) + '" y2="' + t.f2(y) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1"/>');
        out.push('<text class="num" x="' + (AXIS + 12) + '" y="' + t.f2(y + 3.5) + '">' + (vi && r[2] ? r[2] : r[1]) + "</text>");
      });
      y = Y(m.log);
      out.push('<polygon points="' + (AXIS - 4) + "," + t.f2(y) + " " + (AXIS - 16) + "," + t.f2(y - 6) + " " + (AXIS - 16) + "," + t.f2(y + 6) + '" style="' + ink("fill", WARM) + '"/>');
      out.push('<text class="lab" text-anchor="end" x="' + (AXIS - 20) + '" y="' + t.f2(y + 4) + '">' + words(Math.pow(10, m.log), t) + "</text>");
      return out.join("");
    }
  };
})());
