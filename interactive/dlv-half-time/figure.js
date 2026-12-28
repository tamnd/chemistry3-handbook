/* P8, chapter 11: the number of pieces against the time, for equal grains in water at 25 °C. See figure.yaml. */
chbFigure("dlv-half-time", (function () {
  var RED = "#B91C1C", GREY = "#6B7280", INK = "#111827", K = 1.2333797733333336e-17;                             // K is 8kT/(3 eta) in m³/s
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function X(s) { return 58 + 31 * (Math.log(s) / Math.LN10 + 1); }
  function Y(q) { return 236 - 190 * q; }
  function curve(half) { var pts = [], k, s; for (k = 0; k <= 240; k++) { s = Math.pow(10, -1 + k / 20); pts.push([X(s), Y(1 / (1 + s / half))]); } return pts; }
  return {
    view: "0 0 460 282",
    model: function (v) {
      var s = 2 * Math.pow(10, v.w) / (K * Math.pow(10, v.n));
      return { ratio: Math.pow(10, v.w), h: s / 3600, say: s < 3600 ? "soon" : s < 2592000 ? "days" : "long" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = 3600 * m.h, x = X(s), left = x > 330, out = '<rect class="bg" x="0" y="0" width="460" height="282"/>', u;
      var units = [[60, 1, vi ? "giây" : "s"], [3600, 60, vi ? "phút" : "min"], [86400, 3600, vi ? "giờ" : "h"], [31557600, 86400, vi ? "ngày" : "days"], [1 / 0, 31557600, vi ? "năm" : "years"]];
      [0, 0.5, 1].forEach(function (a) { out += '<line class="grid" x1="58" y1="' + f1(Y(a)) + '" x2="430" y2="' + f1(Y(a)) + '"/>' + text(52, Y(a) + 4, 100 * a + "%", 'text-anchor="end"'); });
      [[1, vi ? "1 giây" : "1 s"], [60, vi ? "1 phút" : "1 min"], [3600, vi ? "1 giờ" : "1 h"], [86400, vi ? "1 ngày" : "1 day"], [31557600, vi ? "1 năm" : "1 year"], [3155760000, vi ? "100 năm" : "100 years"]].forEach(function (a) {
        out += '<line class="grid" x1="' + f1(X(a[0])) + '" y1="46" x2="' + f1(X(a[0])) + '" y2="240"/>' + text(X(a[0]), 254, a[1], 'text-anchor="middle"');
      });
      out += '<line class="axis" x1="58" y1="236" x2="430" y2="236"/><line class="axis" x1="58" y1="236" x2="58" y2="46"/>' + path(curve(s / m.ratio), GREY, 1.5, 'stroke-dasharray="6 4"') + path(curve(s), RED, 2.4);
      u = units.filter(function (a) { return s < a[0]; })[0];
      out += '<circle cx="' + f1(x) + '" cy="' + f1(Y(0.5)) + '" r="5" style="' + ink("fill", INK) + '"/>' + text(x + (left ? -9 : 9), Y(0.5) - (left ? -16 : 10), t.num(s / u[1], s / u[1] < 10 ? 1 : 0) + " " + u[2], left ? 'text-anchor="end"' : "", INK);
      return out + text(8, 20, vi ? "số mảnh còn lại (nét đứt: mỗi lần chạm đều dính)" : "pieces that are left (dashed: every touch holds)") + text(430, 274, vi ? "thời gian" : "time", 'text-anchor="end"');
    }
  };
})());
