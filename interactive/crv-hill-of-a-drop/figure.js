/* P8, chapter 2: the Gibbs energy of a drop of water against its radius, for a chosen relative pressure. See figure.yaml. */
chbFigure("crv-hill-of-a-drop", (function () {
  var EDGE = "#1D4ED8", INSIDE = "#C2410C", SUM = "#0F766E", GREY = "#6B7280", INK = "#111827", END = 'text-anchor="end"', MID = 'text-anchor="middle"';
  var c = 20, x20 = 1 - 293.15 / 647.096, G = 0.2358 * Math.pow(x20, 1.256) * (1 - 0.625 * x20), KT = 1.380649e-23 * 293.15;
  var RHO = (999.83952 + 16.945176 * c - 7.9870401e-3 * Math.pow(c, 2) - 46.170461e-6 * Math.pow(c, 3) + 105.56302e-9 * Math.pow(c, 4) - 280.54253e-12 * Math.pow(c, 5)) / (1 + 16.879850e-3 * c);
  var V = 0.01801528 / RHO / 6.02214076e23, A = 4 * Math.PI * 1e-18 * G / KT, B = 4 / 3 * Math.PI * 1e-27 / V;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function path(pts, hex, width, more) { return '<polyline points="' + pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function dot(x, y, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="4.5" style="' + ink("fill", hex) + '"/>'; }
  function X(r) { return 44 + 165 * r; }
  function Y(g) { return 140 - 0.45 * g; }
  function run(f, hex, width) { var pts = [], k, g; for (k = 0; k <= 240; k++) { g = f(k / 100); if (g > 250 || g < -150) break; pts.push([X(k / 100), Y(g)]); } return path(pts, hex, width); }
  return {
    view: "0 0 476 250",
    model: function (v) { var l = Math.log(v.x), r = 2 * A / (3 * B * l); return { r: r, g: A * r * r / 3, n: B * r * r * r, say: v.x < 3.25 ? "wait" : v.x < 3.85 ? "border" : "fog" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", l = Math.log(v.x), out = '<rect class="bg" x="0" y="0" width="476" height="250"/>';
      [-100, 0, 100, 200].forEach(function (g) { out += '<line class="grid" x1="44" y1="' + Y(g) + '" x2="440" y2="' + Y(g) + '"/>' + text(39, Y(g) + 4, t.num(g, 0), END); });
      [0, 0.5, 1, 1.5, 2].forEach(function (r) { out += '<line class="axis" x1="' + f1(X(r)) + '" y1="208" x2="' + f1(X(r)) + '" y2="212"/>' + text(X(r), 222, t.num(r, 1), MID); });
      out += '<line class="axis" x1="44" y1="208" x2="440" y2="208"/><line class="axis" x1="44" y1="208" x2="44" y2="28"/>' + run(function (r) { return A * r * r; }, EDGE, 1.6) + run(function (r) { return -B * l * r * r * r; }, INSIDE, 1.6) + run(function (r) { return A * r * r - B * l * r * r * r; }, SUM, 3.2) +
        path([[X(m.r), Y(m.g)], [X(m.r), 208]], GREY, 1.1, 'stroke-dasharray="4 3"') + dot(X(m.r), Y(m.g), INK) +
        text(440, 40, (vi ? "đỉnh đồi: " : "top: ") + t.num(m.r, 2) + " nm, " + t.num(m.g, 0) + " kT, " + t.num(m.n, 0) + (vi ? " phân tử" : " molecules"), END) +
        text(44, 243, vi ? "giá của bề mặt" : "price of the edge", "", EDGE) + text(160, 243, vi ? "phần được bên trong" : "gain of the inside", "", INSIDE) + text(290, 243, vi ? "tổng" : "the sum", "", SUM);
      return out + text(8, 15, vi ? "năng lượng Gibbs của giọt nước, kT, 20 °C" : "Gibbs energy of the drop, kT, 20 °C") + text(440, 243, vi ? "bán kính, nm" : "radius, nm", END);
    }
  };
})());
