/* P8, chapter 10: the time in which a grain falls through 10 cm of still water at 25 °C. See figure.yaml. */
chbFigure("stl-time-to-fall", (function () {
  var RED = "#B91C1C", GREY = "#6B7280", GOLD = "#A16207", INK = "#111827", ETA = 0.00089, WATER = 997.05, G = 9.80665, KT = 4.1164049935e-21;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function time(p, rho) { var d = Math.pow(10, p - 9); return 0.1 * 18 * ETA / ((1000 * rho - WATER) * G * d * d); }
  function X(p) { return 74 + 88 * (p - 1); }
  function Y(s) { return 238 - 17.5 * (Math.log(s) / Math.LN10 - 0); }
  function line(rho) { return [1, 5].map(function (p) { return [X(p), Y(time(p, rho))]; }); }
  return {
    view: "0 0 460 280",
    model: function (v) {
      var d = Math.pow(10, v.p - 9), len = KT / ((1000 * v.rho - WATER) * G * Math.PI * d * d * d / 6);
      return { d: d * 1e6, h: time(v.p, v.rho) / 3600, l: len * 1000, say: len > 0.1 ? "cloud" : len > 0.001 ? "layer" : "floor" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = m.h * 3600, out = '<rect class="bg" x="0" y="0" width="460" height="280"/>', x = X(v.p), y = Y(s), u, right = v.p < 3.2;
      var units = [[60, 1, vi ? "giây" : "s"], [3600, 60, vi ? "phút" : "min"], [86400, 3600, vi ? "giờ" : "h"], [31557600, 86400, vi ? "ngày" : "days"], [1 / 0, 31557600, vi ? "năm" : "years"]];
      [[1, vi ? "1 giây" : "1 s"], [60, vi ? "1 phút" : "1 min"], [3600, vi ? "1 giờ" : "1 h"], [86400, vi ? "1 ngày" : "1 day"], [31557600, vi ? "1 năm" : "1 year"], [3155760000, vi ? "100 năm" : "100 years"]].forEach(function (a) {
        out += '<line class="grid" x1="74" y1="' + f1(Y(a[0])) + '" x2="426" y2="' + f1(Y(a[0])) + '"/>' + text(69, Y(a[0]) + 4, a[1], 'text-anchor="end"');
      });
      ["10 nm", "100 nm", "1 µm", "10 µm", "100 µm"].forEach(function (n, k) { out += '<line class="axis" x1="' + X(k + 1) + '" y1="238" x2="' + X(k + 1) + '" y2="242"/>' + text(X(k + 1), 255, n, 'text-anchor="middle"'); });
      out += '<line class="axis" x1="74" y1="238" x2="426" y2="238"/><line class="axis" x1="74" y1="238" x2="74" y2="36"/>' + path(line(2.65), GREY, 1.5, 'stroke-dasharray="6 4"') + path(line(19.3), GOLD, 1.5, 'stroke-dasharray="2 4"') + path(line(v.rho), RED, 2.4);
      u = units.filter(function (a) { return s < a[0]; })[0];
      out += '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="5" style="' + ink("fill", INK) + '"/>' + text(right ? x + 12 : v.p > 4.3 ? Math.min(x + 34, 454) : x + 8, y - 10, t.num(s / u[1], s / u[1] < 10 ? 1 : 0) + " " + u[2], v.p > 4.3 ? 'text-anchor="end"' : "", INK);
      out += text(420, 50, vi ? "nét đứt: thạch anh" : "dashed: quartz", 'text-anchor="end"', GREY) + text(420, 66, vi ? "nét chấm: vàng" : "dotted: gold", 'text-anchor="end"', GOLD);
      return out + text(8, 18, vi ? "thời gian để rơi 10 cm trong nước yên" : "time for 10 cm of still water") + text(426, 273, vi ? "đường kính" : "diameter", 'text-anchor="end"');
    }
  };
})());
