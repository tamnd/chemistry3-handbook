/* P8, chapter 2: the relative pressure that a drop and a hollow of water need, against the radius. See figure.yaml. */
chbFigure("crv-kelvin-curve", (function () {
  var DROP = "#1D4ED8", HOLLOW = "#C2410C", GREY = "#6B7280", END = 'text-anchor="end"', MID = 'text-anchor="middle"';
  var c = 25, x25 = 1 - 298.15 / 647.096, G = 0.2358 * Math.pow(x25, 1.256) * (1 - 0.625 * x25);
  var RHO = (999.83952 + 16.945176 * c - 7.9870401e-3 * Math.pow(c, 2) - 46.170461e-6 * Math.pow(c, 3) + 105.56302e-9 * Math.pow(c, 4) - 280.54253e-12 * Math.pow(c, 5)) / (1 + 16.879850e-3 * c);
  var L = 2e9 * G * 0.01801528 / RHO / (1.380649e-23 * 6.02214076e23 * 298.15);
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function dot(x, y, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="4.5" style="' + ink("fill", hex) + '"/>'; }
  function X(e) { return 44 + 132 * e; }
  function Y(x) { return 208 - 58 * x; }
  return {
    view: "0 0 476 250",
    model: function (v) { var r = Math.pow(10, v.e), d = Math.exp(L / r); return { r: r, d: d, u: Math.exp(-L / r), say: r < 1.99 ? "tiny" : r < 104 ? "matters" : "flat" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', a = [], b = [], k, r;
      [0, 1, 2, 3].forEach(function (g) { out += '<line class="grid" x1="44" y1="' + Y(g) + '" x2="440" y2="' + Y(g) + '"/>' + text(39, Y(g) + 4, t.num(g, 0), END); });
      [[0, "1 nm"], [1, "10 nm"], [2, "100 nm"], [3, "1 µm"]].forEach(function (g) { out += '<line class="axis" x1="' + X(g[0]) + '" y1="208" x2="' + X(g[0]) + '" y2="212"/>' + text(X(g[0]), 224, g[1], MID); });
      for (k = 0; k <= 150; k++) { r = Math.pow(10, k / 50); a.push([X(k / 50), Y(Math.exp(L / r))]); b.push([X(k / 50), Y(Math.exp(-L / r))]); }
      out += '<line class="axis" x1="44" y1="208" x2="440" y2="208"/><line class="axis" x1="44" y1="208" x2="44" y2="28"/>' + path([[44, Y(1)], [440, Y(1)]], GREY, 1.1, 'stroke-dasharray="5 4"') + text(52, Y(1) - 5, vi ? "mặt phẳng" : "flat face") +
        path(a, DROP, 2.4) + path(b, HOLLOW, 2.4) + dot(X(v.e), Y(m.d), DROP) + dot(X(v.e), Y(m.u), HOLLOW) +
        text(440, 48, (vi ? "bán kính " : "radius ") + t.num(m.r, m.r < 10 ? 1 : 0) + " nm", END) + text(440, 64, (vi ? "giọt nước cần " : "the drop needs ") + t.num(m.d, 3), END, DROP) + text(440, 80, (vi ? "mặt lõm cần " : "the hollow needs ") + t.num(m.u, 3), END, HOLLOW);
      return out + text(8, 15, vi ? "áp suất tương đối của hơi nước, 25 °C" : "relative pressure of the vapour, 25 °C") + text(440, 243, vi ? "bán kính của bề mặt" : "radius of the face", END);
    }
  };
})());
