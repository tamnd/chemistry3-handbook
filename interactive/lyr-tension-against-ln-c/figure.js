/* P8, chapter 4: a straight line through a window of points of the tension of a soap, and the area for each molecule. See figure.yaml. */
chbFigure("lyr-tension-against-ln-c", (function () {
  var DOT = "#0B4F8A", LINE = "#C2410C", GREY = "#6B7280", END = 'text-anchor="end"', MID = 'text-anchor="middle"';
  var T = [[4.91, 48.7], [4.91, 48.8], [5.74, 46.2], [6.37, 44.4], [7.05, 42.9], [7.22, 42.3], [7.42, 41.7], [7.5, 41.5], [7.77, 40.8], [8.08, 40.3], [8.4, 40], [8.63, 40], [9.01, 39.8], [9.85, 39.6], [11.6, 39.3], [12.2, 39.2], [13.3, 39.1], [14.1, 39], [14.8, 39], [16, 39], [18.1, 38.9], [21.8, 38.6], [22.3, 38.6], [22.9, 38.7], [27.3, 38.4], [30.4, 38.2], [36.4, 38], [41, 37.8], [48.1, 37.5], [75.8, 36.8]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function X(c) { return 40 + 82 * Math.log(c); }
  function Y(g) { return 208 - 4 * (g - 32); }
  function minus(x, d, t) { return (x < 0 ? "\u2212" : "") + t.num(Math.abs(x), d); }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var i = Math.min(v.i, 31 - v.n) - 1, q = T.slice(i, i + v.n), mx = 0, my = 0, up = 0, low = 0;
      q.forEach(function (r) { mx += Math.log(r[0]) / q.length; my += r[1] / q.length; });
      q.forEach(function (r) { var d = Math.log(r[0]) - mx; up += d * (r[1] - my); low += d * d; });
      var s = up / low, lo = q[0][0], hi = q[q.length - 1][0], G = -s * 1e-3 / (v.m * 8.314462618 * 298.15);
      return { lo: lo, hi: hi, s: s, a: 1e18 / (6.02214076e23 * G), b: my - s * mx, say: lo > 8.35 ? "flat" : hi > 8.35 ? "mixed" : hi / lo < 1.25 ? "narrow" : "line" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', x0 = Math.max(1, Math.exp((72 - m.b) / m.s)), x1 = Math.min(100, Math.exp((33 - m.b) / m.s));
      out += '<rect x="' + f1(X(m.lo) - 5) + '" y="' + Y(74) + '" width="' + f1(X(m.hi) - X(m.lo) + 10) + '" height="' + (208 - Y(74)) + '" style="fill:color-mix(in srgb, #0B4F8A 14%, var(--paper, #fff))"/>';
      [40, 50, 60, 70].forEach(function (g) { out += '<line class="grid" x1="40" y1="' + Y(g) + '" x2="425" y2="' + Y(g) + '"/>' + text(35, Y(g) + 4, t.num(g, 0), END); });
      [1, 2, 5, 10, 20, 50, 100].forEach(function (g) { out += '<line class="axis" x1="' + f1(X(g)) + '" y1="208" x2="' + f1(X(g)) + '" y2="212"/>' + text(X(g), 225, t.num(g, 0), MID); });
      out += '<line class="axis" x1="40" y1="208" x2="425" y2="208"/><line class="axis" x1="40" y1="208" x2="40" y2="30"/>' +
        '<line x1="40" y1="' + Y(72) + '" x2="425" y2="' + Y(72) + '" stroke-dasharray="5 4" style="' + ink("stroke", GREY) + '"/>' + text(425, Y(72) - 5, vi ? "nước sạch" : "clean water", END, GREY) +
        '<line x1="' + f1(X(x0)) + '" y1="' + f1(Y(m.b + m.s * Math.log(x0))) + '" x2="' + f1(X(x1)) + '" y2="' + f1(Y(m.b + m.s * Math.log(x1))) + '" stroke-width="2.2" style="' + ink("stroke", LINE) + '"/>';
      T.forEach(function (r) { out += '<circle cx="' + f1(X(r[0])) + '" cy="' + f1(Y(r[1])) + '" r="3.2" style="' + ink("fill", DOT) + '"/>'; });
      return out + text(8, 16, vi ? "sức căng bề mặt, mN/m" : "tension, mN/m") + text(425, 244, vi ? "nồng độ, mmol/L" : "concentration, mmol/L", END) +
        text(425, 78, (vi ? "độ dốc " : "slope ") + minus(m.s, 1, t) + " mN/m", END, LINE) + text(425, 95, (vi ? "mỗi phân tử " : "each molecule ") + t.num(m.a, 2) + " nm²", END, LINE);
    }
  };
})());
