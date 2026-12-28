/* P8, chapter 2: the extra pressure in a drop of water and in a soap bubble against the radius. See figure.yaml. */
chbFigure("crv-pressure-against-radius", (function () {
  var WATER = "#1D4ED8", SOAP = "#C2410C", GREY = "#6B7280", TC = 647.096, x25 = 1 - 298.15 / TC, G = 0.2358 * Math.pow(x25, 1.256) * (1 - 0.625 * x25), FILM = 0.025, END = 'text-anchor="end"', MID = 'text-anchor="middle"';
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function dot(x, y, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="4.5" style="' + ink("fill", hex) + '"/>'; }
  function X(e) { return 62 + 54 * (e + 8); }
  function Y(q) { return 208 - 22 * q; }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function size(e, t) { var m = Math.pow(10, e); return e < -6.001 ? t.num(m * 1e9, 0) + " nm" : e < -3.001 ? t.num(m * 1e6, e < -4 ? 1 : 0) + " µm" : t.num(m * 1e3, 1) + " mm"; }
  function press(p, t) { return p >= 1e6 ? t.num(p / 1e5, 0) + " bar" : p >= 1e4 ? t.num(p / 1e5, 2) + " bar" : p >= 1e3 ? t.num(p / 1e3, 1) + " kPa" : t.num(p, p < 10 ? 1 : 0) + " Pa"; }
  return {
    view: "0 0 476 250",
    model: function (v) { var p = 2 * G / Math.pow(10, v.e); return { p: p, h: p / (997.05 * 9.80665), say: p >= 1e6 ? "sea" : p >= 1e4 ? "air" : "small" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', s = 4 * FILM / Math.pow(10, v.e), k = lg(2 * G), q = lg(4 * FILM), air = Y(lg(101325));
      [[0, "1 Pa"], [2, "100 Pa"], [3, "1 kPa"], [4, "10 kPa"], [5, "1 bar"], [6, "10 bar"], [8, t.num(1000, 0) + " bar"]].forEach(function (g) { out += '<line class="grid" x1="62" y1="' + Y(g[0]) + '" x2="440" y2="' + Y(g[0]) + '"/>' + text(57, Y(g[0]) + 4, g[1], END); });
      [[-8, "10 nm"], [-7, "100 nm"], [-6, "1 µm"], [-5, "10 µm"], [-4, t.num(0.1, 1) + " mm"], [-3, "1 mm"], [-2, "1 cm"], [-1, "10 cm"]].forEach(function (c) { out += '<line class="axis" x1="' + X(c[0]) + '" y1="208" x2="' + X(c[0]) + '" y2="212"/>' + text(X(c[0]), 224, c[1], MID); });
      out += '<line class="axis" x1="62" y1="208" x2="440" y2="208"/><line class="axis" x1="62" y1="208" x2="62" y2="28"/>' + path([[62, air], [440, air]], GREY, 1.1, 'stroke-dasharray="5 4"') + text(440, air - 5, vi ? "áp suất không khí" : "pressure of the air", END) +
        path([[X(-8), Y(k + 8)], [X(-1), Y(k + 1)]], WATER, 2.4) + path([[X(-6), Y(q + 6)], [X(-1), Y(q + 1)]], SOAP, 2.4) + dot(X(v.e), Y(k - v.e), WATER) + (v.e > -6.001 ? dot(X(v.e), Y(q - v.e), SOAP) : "") +
        text(440, 40, (vi ? "bán kính " : "radius ") + size(v.e, t), END) + text(440, 56, (vi ? "giọt nước: " : "drop of water: ") + press(m.p, t), END, WATER) + (v.e > -6.001 ? text(440, 72, (vi ? "bong bóng xà phòng: " : "soap bubble: ") + press(s, t), END, SOAP) : "");
      return out + text(8, 15, vi ? "áp suất thêm bên trong" : "extra pressure inside") + text(440, 243, vi ? "bán kính" : "radius", END);
    }
  };
})());
