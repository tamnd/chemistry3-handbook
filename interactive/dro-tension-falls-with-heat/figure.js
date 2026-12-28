/* P8, chapter 1: the surface tension of water from 0 °C to the critical point. See figure.yaml. */
chbFigure("dro-tension-falls-with-heat", (function () {
  var CURVE = "#1D4ED8", SLOPE = "#C2410C", GREY = "#6B7280", INK = "#111827", TC = 647.096;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function tension(t) { var x = 1 - (t + 273.15) / TC; return 235.8 * Math.pow(x, 1.256) * (1 - 0.625 * x); }
  function loss(t) { var x = 1 - (t + 273.15) / TC; return 235.8 / TC * (1.256 * Math.pow(x, 0.256) * (1 - 0.625 * x) - 0.625 * Math.pow(x, 1.256)); }
  function X(t) { return 44 + t; }
  function Y(g) { return 208 - 2.25 * g; }
  return {
    view: "0 0 476 250",
    model: function (v) { return { g: tension(v.t), s: loss(v.t), say: v.t <= 100 ? "kitchen" : v.t < 330 ? "steam" : "end" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', pts = [], k, a = Math.max(0, v.t - 70), b = Math.min(400, v.t + 70, v.t + m.g / m.s);
      out += '<rect x="44" y="28" width="100" height="180" fill="' + GREY + '" fill-opacity="0.1"/>' + text(94, 201, vi ? "trong bếp" : "kitchen", 'text-anchor="middle"');
      [0, 20, 40, 60, 80].forEach(function (g) { out += '<line class="grid" x1="44" y1="' + Y(g) + '" x2="444" y2="' + Y(g) + '"/>' + text(39, Y(g) + 4, t.num(g, 0), 'text-anchor="end"'); });
      [0, 100, 200, 300, 400].forEach(function (c) { out += '<line class="axis" x1="' + X(c) + '" y1="208" x2="' + X(c) + '" y2="212"/>' + text(X(c), 224, t.num(c, 0), 'text-anchor="middle"'); });
      for (k = 0; k <= 370; k += 2) pts.push([X(k), Y(tension(k))]);
      for (k = 371; k < 373.9; k += 0.5) pts.push([X(k), Y(tension(k))]);
      pts.push([X(TC - 273.15), Y(0)]);
      out += '<line class="axis" x1="44" y1="208" x2="444" y2="208"/><line class="axis" x1="44" y1="208" x2="44" y2="28"/>' + path(pts, CURVE, 2.6) +
        path([[X(a), Y(m.g + m.s * (v.t - a))], [X(b), Y(m.g - m.s * (b - v.t))]], SLOPE, 1.6, 'stroke-dasharray="5 4"') +
        '<circle cx="' + f1(X(v.t)) + '" cy="' + f1(Y(m.g)) + '" r="4.5" style="' + ink("fill", INK) + '"/>' +
        text(444, 60, vi ? "đường đứt: độ dốc tại điểm này" : "dashed: the slope at the point", 'text-anchor="end"', SLOPE);
      return out + text(8, 15, vi ? "sức căng bề mặt của nước, mN/m" : "surface tension of water, mN/m") + text(444, 243, vi ? "nhiệt độ, °C" : "temperature, °C", 'text-anchor="end"');
    }
  };
})());
